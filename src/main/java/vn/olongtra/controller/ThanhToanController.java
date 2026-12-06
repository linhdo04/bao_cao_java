package vn.olongtra.controller;

import jakarta.servlet.http.HttpSession;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.config.GlobalModelAdvice;
import vn.olongtra.dto.DongGioHang;
import vn.olongtra.entity.GioHang;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.PhuongThucThanhToan;
import vn.olongtra.entity.MaGiamGia;
import vn.olongtra.entity.MaGiamGiaTinhToan;
import vn.olongtra.repository.MaGiamGiaRepository;
import vn.olongtra.service.DonHangService;
import vn.olongtra.service.GioHangService;
import vn.olongtra.service.NguoiDungService;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;

/**
 * Đặt hàng: xem lại giỏ, chọn địa chỉ nhận, áp mã giảm giá và tạo đơn.
 */
@Controller
public class ThanhToanController {

    private final GioHangService gioHangService;
    private final DonHangService donHangService;
    private final NguoiDungService nguoiDungService;
    private final MaGiamGiaRepository maGiamGiaRepository;

    public ThanhToanController(GioHangService gioHangService,
                               DonHangService donHangService,
                               NguoiDungService nguoiDungService,
                               MaGiamGiaRepository maGiamGiaRepository) {
        this.gioHangService = gioHangService;
        this.donHangService = donHangService;
        this.nguoiDungService = nguoiDungService;
        this.maGiamGiaRepository = maGiamGiaRepository;
    }

    @GetMapping("/thanh-toan")
    public String hienThi(Model model, Authentication auth, HttpSession session,
                          @RequestParam(value = "ma", required = false) String maNhap) {
        GioHang gio = gioCuaToi(auth, session);
        List<DongGioHang> dong = gio == null ? List.of() : gioHangService.noiDungGio(gio.getId());
        if (dong.isEmpty()) {
            return "redirect:/gio-hang";
        }
        BigDecimal tamTinh = gioHangService.tongTienHang(dong);

        MaGiamGia ma = null;
        BigDecimal tienGiam = BigDecimal.ZERO;
        if (maNhap != null && !maNhap.isBlank()) {
            ma = maGiamGiaRepository.timMaConHieuLuc(maNhap.trim().toUpperCase(), LocalDateTime.now())
                    .orElse(null);
            if (ma != null && tamTinh.compareTo(ma.getDonHangToiThieu()) >= 0) {
                tienGiam = MaGiamGiaTinhToan.tinhGiamGia(ma, tamTinh);
            } else {
                ma = null;
            }
        }
        BigDecimal phiShip = tamTinh.compareTo(DonHangService.NGUONG_MIEN_PHI) >= 0
                ? BigDecimal.ZERO : DonHangService.PHI_CO_DINH;

        model.addAttribute("maTrang", "thanh-toan");
        model.addAttribute("dsDong", dong);
        model.addAttribute("tamTinh", tamTinh);
        model.addAttribute("phiVanChuyen", phiShip);
        model.addAttribute("maGiamGia", ma);
        model.addAttribute("tienGiam", tienGiam);
        model.addAttribute("tongThanhToan", tamTinh.subtract(tienGiam).add(phiShip));
        model.addAttribute("dsDiaChi", auth == null ? List.of()
                : nguoiDungService.soDiaChi(nguoiDungCua(auth).getId()));
        model.addAttribute("dsPhuongThuc", PhuongThucThanhToan.values());
        return "thanh-toan";
    }

    @PostMapping("/thanh-toan")
    public String datHang(@RequestParam("tenNguoiNhan") String tenNguoiNhan,
                          @RequestParam("soDienThoaiNhan") String soDienThoaiNhan,
                          @RequestParam("diaChiGiao") String diaChiGiao,
                          @RequestParam(value = "maGiamGia", required = false) String maGiamGia,
                          @RequestParam("phuongThuc") PhuongThucThanhToan phuongThuc,
                          @RequestParam(value = "ghiChu", required = false) String ghiChu,
                          Authentication auth, HttpSession session,
                          RedirectAttributes redirect) {
        GioHang gio = gioCuaToi(auth, session);
        if (gio == null) {
            redirect.addFlashAttribute("loi", "Giỏ hàng đang trống");
            return "redirect:/gio-hang";
        }
        try {
            NguoiDung nd = nguoiDungCua(auth);
            var don = donHangService.taoDonHang(gio.getId(), nd.getId(), tenNguoiNhan,
                    soDienThoaiNhan, diaChiGiao, maGiamGia, phuongThuc, ghiChu);
            redirect.addFlashAttribute("thongBao",
                    "Đặt hàng thành công. Mã đơn của bạn là " + don.getMaDonHang());
            return "redirect:/tra-cuu-don?ma=" + don.getMaDonHang();
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
            return "redirect:/thanh-toan";
        }
    }

    // ------------------------------------------------------------------
    private GioHang gioCuaToi(Authentication auth, HttpSession session) {
        if (auth != null && auth.isAuthenticated()
                && !(auth instanceof org.springframework.security.authentication.AnonymousAuthenticationToken)) {
            return gioHangService.theoNguoiDung(nguoiDungCua(auth).getId()).stream().findFirst().orElse(null);
        }
        String ma = (String) session.getAttribute(GlobalModelAdvice.SESSION_GIO);
        return ma == null ? null : gioHangService.theoPhien(ma).orElse(null);
    }

    private NguoiDung nguoiDungCua(Authentication auth) {
        return nguoiDungService.theoEmail(auth.getName())
                .orElseThrow(() -> new IllegalStateException("Không tìm thấy tài khoản"));
    }
}
