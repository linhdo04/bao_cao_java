package vn.olongtra.controller;

import org.springframework.data.domain.Page;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.entity.DonHang;
import vn.olongtra.entity.GioiTinh;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.service.DonHangService;
import vn.olongtra.service.LuuTruTepService;
import vn.olongtra.service.NguoiDungService;

import java.time.LocalDate;
import java.util.List;

/**
 * Khu vực tài khoản của khách: hồ sơ, sổ địa chỉ, lịch sử đơn.
 */
@Controller
@RequestMapping("/tai-khoan")
public class TaiKhoanController {

    private static final int DON_MOI_TRANG = 8;

    private final NguoiDungService nguoiDungService;
    private final DonHangService donHangService;
    private final LuuTruTepService luuTruTepService;

    public TaiKhoanController(NguoiDungService nguoiDungService,
                              DonHangService donHangService,
                              LuuTruTepService luuTruTepService) {
        this.nguoiDungService = nguoiDungService;
        this.donHangService = donHangService;
        this.luuTruTepService = luuTruTepService;
    }

    @GetMapping
    public String tongQuan(Authentication auth, Model model) {
        NguoiDung nd = nguoiDungCua(auth);
        model.addAttribute("maTrang", "tai-khoan");
        model.addAttribute("nd", nd);
        model.addAttribute("dsDiaChi", nguoiDungService.soDiaChi(nd.getId()));
        model.addAttribute("soDon", donHangService.lichSuDonHang(nd.getId()).size());
        model.addAttribute("donMoiNhat", donHangService.lichSuDonHang(nd.getId(), 0, 3).getContent());
        return "tai-khoan/ho-so";
    }

    @PostMapping("/ho-so")
    public String capNhat(Authentication auth,
                          @RequestParam("hoTen") String hoTen,
                          @RequestParam(value = "soDienThoai", required = false) String soDienThoai,
                          @RequestParam(value = "ngaySinh", required = false) String ngaySinh,
                          @RequestParam(value = "gioiTinh", required = false) GioiTinh gioiTinh,
                          RedirectAttributes redirect) {
        try {
            LocalDate ns = (ngaySinh == null || ngaySinh.isBlank()) ? null : LocalDate.parse(ngaySinh);
            nguoiDungService.capNhatHoSo(nguoiDungCua(auth).getId(), hoTen, soDienThoai, null, ns, gioiTinh);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật hồ sơ");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/tai-khoan";
    }

    /**
     * Khách tự đổi ảnh đại diện. Không dùng chung đường dẫn với khu quản trị vì
     * ở đây danh tính lấy từ phiên đăng nhập, không từ tham số trên URL — nhờ
     * vậy không ai đổi được ảnh của người khác bằng cách sửa id.
     */
    @PostMapping("/anh-dai-dien")
    public String doiAnhDaiDien(Authentication auth,
                                @RequestParam("tep") MultipartFile tep,
                                RedirectAttributes redirect) {
        NguoiDung nd = nguoiDungCua(auth);
        try {
            String cu = nd.getAnhDaiDien();
            String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.NGUOI_DUNG);
            nguoiDungService.capNhatAnhDaiDien(nd.getId(), duongDan);
            luuTruTepService.xoa(cu);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật ảnh đại diện");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/tai-khoan";
    }

    @PostMapping("/anh-dai-dien/go")
    public String goAnhDaiDien(Authentication auth, RedirectAttributes redirect) {
        NguoiDung nd = nguoiDungCua(auth);
        luuTruTepService.xoa(nd.getAnhDaiDien());
        nguoiDungService.capNhatAnhDaiDien(nd.getId(), null);
        redirect.addFlashAttribute("thongBao", "Đã gỡ ảnh đại diện");
        return "redirect:/tai-khoan";
    }

    @PostMapping("/doi-mat-khau")
    public String doiMatKhau(Authentication auth,
                             @RequestParam("matKhauCu") String cu,
                             @RequestParam("matKhauMoi") String moi,
                             @RequestParam("xacNhanMatKhau") String xacNhan,
                             RedirectAttributes redirect) {
        try {
            nguoiDungService.doiMatKhau(nguoiDungCua(auth).getId(), cu, moi, xacNhan);
            redirect.addFlashAttribute("thongBao", "Đã đổi mật khẩu");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/tai-khoan";
    }

    @PostMapping("/dia-chi")
    public String themDiaChi(Authentication auth,
                             @RequestParam("tenNguoiNhan") String tenNguoiNhan,
                             @RequestParam("soDienThoai") String soDienThoai,
                             @RequestParam("tinhThanh") String tinhThanh,
                             @RequestParam("quanHuyen") String quanHuyen,
                             @RequestParam("phuongXa") String phuongXa,
                             @RequestParam("diaChiChiTiet") String diaChiChiTiet,
                             @RequestParam(value = "laMacDinh", required = false) String laMacDinh,
                             RedirectAttributes redirect) {
        try {
            nguoiDungService.themDiaChi(nguoiDungCua(auth).getId(), tenNguoiNhan, soDienThoai,
                    tinhThanh, quanHuyen, phuongXa, diaChiChiTiet, laMacDinh != null);
            redirect.addFlashAttribute("thongBao", "Đã thêm địa chỉ nhận hàng");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/tai-khoan";
    }

    @PostMapping("/dia-chi/xoa")
    public String xoaDiaChi(Authentication auth, @RequestParam("diaChiId") Long diaChiId,
                            RedirectAttributes redirect) {
        nguoiDungService.xoaDiaChi(diaChiId, nguoiDungCua(auth).getId());
        redirect.addFlashAttribute("thongBao", "Đã xoá địa chỉ");
        return "redirect:/tai-khoan";
    }

    @GetMapping("/don-hang")
    public String donHang(Authentication auth,
                          @RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                          Model model) {
        NguoiDung nd = nguoiDungCua(auth);
        Page<DonHang> ketQua = donHangService.lichSuDonHang(nd.getId(), Math.max(trang - 1, 0), DON_MOI_TRANG);
        model.addAttribute("maTrang", "tai-khoan");
        model.addAttribute("nd", nd);
        model.addAttribute("dsDon", ketQua);
        model.addAttribute("trangHienTai", trang);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("urlPhanTrang", "/tai-khoan/don-hang?");
        return "tai-khoan/don-hang";
    }

    @GetMapping("/don-hang/{id}")
    public String chiTietDon(Authentication auth, @PathVariable("id") Long id,
                             Model model, RedirectAttributes redirect) {
        NguoiDung nd = nguoiDungCua(auth);
        var don = donHangService.theoId(id).orElse(null);
        if (don == null || don.getNguoiDung() == null || !don.getNguoiDung().getId().equals(nd.getId())) {
            redirect.addFlashAttribute("loi", "Không tìm thấy đơn hàng");
            return "redirect:/tai-khoan/don-hang";
        }
        model.addAttribute("maTrang", "tai-khoan");
        model.addAttribute("nd", nd);
        model.addAttribute("don", don);
        model.addAttribute("dsDong", donHangService.dongCuaDon(id));
        model.addAttribute("dsLichSu", donHangService.lichSuTrangThai(id));
        model.addAttribute("coTheHuy", vn.olongtra.entity.DonHangNghiepVu.coTheHuy(don));
        return "tai-khoan/chi-tiet-don";
    }

    @PostMapping("/don-hang/{id}/huy")
    public String huyDon(Authentication auth, @PathVariable("id") Long id, RedirectAttributes redirect) {
        try {
            NguoiDung nd = nguoiDungCua(auth);
            var don = donHangService.theoId(id).orElseThrow(() -> new IllegalStateException("Không tìm thấy đơn"));
            if (don.getNguoiDung() == null || !don.getNguoiDung().getId().equals(nd.getId())) {
                throw new IllegalStateException("Đơn hàng không thuộc tài khoản của bạn");
            }
            if (!vn.olongtra.entity.DonHangNghiepVu.coTheHuy(don)) {
                throw new IllegalStateException("Đơn đã được xử lý nên không huỷ được");
            }
            donHangService.chuyenTrangThai(id, vn.olongtra.entity.TrangThaiDonHang.DA_HUY,
                    nd.getId(), "Khách hàng yêu cầu huỷ");
            redirect.addFlashAttribute("thongBao", "Đã huỷ đơn hàng");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/tai-khoan/don-hang/" + id;
    }

    private NguoiDung nguoiDungCua(Authentication auth) {
        return nguoiDungService.theoEmail(auth.getName())
                .orElseThrow(() -> new IllegalStateException("Không tìm thấy tài khoản"));
    }
}
