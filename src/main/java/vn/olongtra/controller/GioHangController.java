package vn.olongtra.controller;

import jakarta.servlet.http.HttpSession;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.config.GlobalModelAdvice;
import vn.olongtra.dto.DongGioHang;
import vn.olongtra.dto.TheSanPham;
import vn.olongtra.entity.GioHang;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.service.DonHangService;
import vn.olongtra.service.GioHangService;
import vn.olongtra.service.NguoiDungService;
import vn.olongtra.service.SanPhamService;

import java.math.BigDecimal;
import java.util.List;
import java.util.stream.Collectors;

/**
 * Giỏ hàng: thêm, sửa số lượng, xoá.
 *
 * <p>Khách chưa đăng nhập vẫn có giỏ riêng nhờ mã phiên lưu trong session; khi
 * đăng nhập, giỏ phiên được gộp vào giỏ của tài khoản (xem
 * {@code DangNhapController}).</p>
 */
@Controller
@RequestMapping("/gio-hang")
public class GioHangController {

    private final GioHangService gioHangService;
    private final NguoiDungService nguoiDungService;
    private final DonHangService donHangService;

    private final SanPhamService sanPhamService;

    public GioHangController(GioHangService gioHangService,
                             NguoiDungService nguoiDungService,
                             DonHangService donHangService,
                             SanPhamService sanPhamService) {
        this.gioHangService = gioHangService;
        this.nguoiDungService = nguoiDungService;
        this.donHangService = donHangService;
        this.sanPhamService = sanPhamService;
    }

    @GetMapping
    public String xem(Model model, Authentication auth, HttpSession session) {
        GioHang gio = gioHienTai(auth, session);
        List<DongGioHang> dong = gio == null ? List.of() : gioHangService.noiDungGio(gio.getId());
        BigDecimal tong = gioHangService.tongTienHang(dong);

        model.addAttribute("maTrang", "gio-hang");
        model.addAttribute("dsDong", dong);
        model.addAttribute("tongTienHang", tong);
        model.addAttribute("phiVanChuyen", phiVanChuyen(tong));
        model.addAttribute("tongThanhToan", tong.add(phiVanChuyen(tong)));
        model.addAttribute("mienPhi", tong.compareTo(DonHangService.NGUONG_MIEN_PHI) >= 0);
        model.addAttribute("nguongMienPhi", DonHangService.NGUONG_MIEN_PHI);
        // Giỏ trống: gợi ý hàng nổi bật. Giỏ có hàng: gợi ý hàng xem nhiều,
        // nhưng loại bỏ những biến thể đã nằm trong giỏ để không lặp lại.
        List<TheSanPham> goiY = dong.isEmpty()
                ? sanPhamService.sanPhamNoiBat()
                : sanPhamService.sanPhamXemNhieu();
        if (!dong.isEmpty()) {
            var daCo = dong.stream().map(DongGioHang::slugSanPham).collect(Collectors.toSet());
            goiY = goiY.stream().filter(g -> !daCo.contains(g.slug())).collect(Collectors.toList());
        }
        model.addAttribute("dsGoiY", goiY.size() > 4 ? goiY.subList(0, 4) : goiY);
        return "gio-hang";
    }

    @PostMapping("/them")
    public String them(@RequestParam("bienTheId") Long bienTheId,
                       @RequestParam(value = "soLuong", defaultValue = "1") int soLuong,
                       Authentication auth, HttpSession session,
                       RedirectAttributes redirect) {
        try {
            GioHang gio = auth != null && auth.isAuthenticated()
                    ? gioHangService.layHoacTao(nguoiDungCua(auth))
                    : gioHangService.layHoacTaoTheoPhien(maPhien(session));
            gioHangService.themVaoGio(gio, bienTheId, Math.max(soLuong, 1));
            redirect.addFlashAttribute("thongBao", "Đã thêm sản phẩm vào giỏ hàng");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/gio-hang";
    }

    @PostMapping("/cap-nhat")
    public String capNhat(@RequestParam("chiTietId") Long chiTietId,
                          @RequestParam("soLuong") int soLuong,
                          RedirectAttributes redirect) {
        try {
            gioHangService.capNhatSoLuong(chiTietId, soLuong);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật số lượng");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/gio-hang";
    }

    @PostMapping("/xoa")
    public String xoa(@RequestParam("chiTietId") Long chiTietId, RedirectAttributes redirect) {
        gioHangService.xoaDong(chiTietId);
        redirect.addFlashAttribute("thongBao", "Đã xoá sản phẩm khỏi giỏ");
        return "redirect:/gio-hang";
    }

    @PostMapping("/xoa-het")
    public String xoaHet(Authentication auth, HttpSession session, RedirectAttributes redirect) {
        GioHang gio = gioHienTai(auth, session);
        if (gio != null) {
            gioHangService.xoaSach(gio.getId());
        }
        redirect.addFlashAttribute("thongBao", "Đã xoá toàn bộ giỏ hàng");
        return "redirect:/gio-hang";
    }

    // ------------------------------------------------------------------
    private GioHang gioHienTai(Authentication auth, HttpSession session) {
        if (auth != null && auth.isAuthenticated()
                && !(auth instanceof org.springframework.security.authentication.AnonymousAuthenticationToken)) {
            NguoiDung nd = nguoiDungCua(auth);
            return gioHangService.theoNguoiDung(nd.getId()).stream().findFirst().orElse(null);
        }
        return gioHangService.theoPhien(maPhien(session)).orElse(null);
    }

    private NguoiDung nguoiDungCua(Authentication auth) {
        return nguoiDungService.theoEmail(auth.getName())
                .orElseThrow(() -> new IllegalStateException("Không tìm thấy tài khoản"));
    }

    private String maPhien(HttpSession session) {
        Object co = session.getAttribute(GlobalModelAdvice.SESSION_GIO);
        if (co instanceof String s) {
            return s;
        }
        String moi = java.util.UUID.randomUUID().toString();
        session.setAttribute(GlobalModelAdvice.SESSION_GIO, moi);
        return moi;
    }

    private BigDecimal phiVanChuyen(BigDecimal tong) {
        if (tong == null || tong.signum() == 0) {
            return BigDecimal.ZERO;
        }
        return tong.compareTo(DonHangService.NGUONG_MIEN_PHI) >= 0
                ? BigDecimal.ZERO
                : DonHangService.PHI_CO_DINH;
    }
}
