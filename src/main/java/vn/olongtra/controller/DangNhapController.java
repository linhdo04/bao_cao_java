package vn.olongtra.controller;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpSession;
import org.springframework.security.authentication.AnonymousAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.config.GlobalModelAdvice;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.service.GioHangService;
import vn.olongtra.service.NguoiDungService;

/**
 * Đăng nhập và đăng ký.
 *
 * <p>Đăng nhập do Spring Security xử lý (POST /dang-nhap); controller này chỉ
 * hiển thị biểu mẫu, bắt sự kiện đăng nhập thành công để gộp giỏ hàng theo
 * phiên vào giỏ của tài khoản và ghi nhận mốc đăng nhập.</p>
 */
@Controller
public class DangNhapController {

    private final NguoiDungService nguoiDungService;
    private final GioHangService gioHangService;

    public DangNhapController(NguoiDungService nguoiDungService, GioHangService gioHangService) {
        this.nguoiDungService = nguoiDungService;
        this.gioHangService = gioHangService;
    }

    @GetMapping("/dang-nhap")
    public String hienThi(@RequestParam(value = "loi", required = false) String loi,
                          @RequestParam(value = "dang-xuat", required = false) String dangXuat,
                          Model model) {
        if (Boolean.TRUE.toString().equals(loi)) {
            model.addAttribute("loi", "Email hoặc mật khẩu không đúng, hoặc tài khoản đang bị khoá");
        }
        if (Boolean.TRUE.toString().equals(dangXuat)) {
            model.addAttribute("thongBao", "Bạn đã đăng xuất khỏi hệ thống");
        }
        model.addAttribute("maTrang", "dang-nhap");
        return "dang-nhap";
    }

    /** Spring Security gọi đường dẫn này ngay sau khi xác thực thành công. */
    @GetMapping("/dang-nhap-thanh-cong")
    public String sauKhiDangNhap(Authentication auth, HttpSession session,
                                 HttpServletRequest request) {
        NguoiDung nd = nguoiDungService.theoEmail(auth.getName()).orElse(null);
        if (nd != null) {
            nguoiDungService.ghiNhanDangNhap(nd.getId());
            Object maPhien = session.getAttribute(GlobalModelAdvice.SESSION_GIO);
            if (maPhien instanceof String ma && !ma.isBlank()) {
                gioHangService.ganGioChoNguoiDung(ma, nd);
                session.removeAttribute(GlobalModelAdvice.SESSION_GIO);
            }
        }
        String truoc = (String) session.getAttribute("trangTruocDangNhap");
        if (truoc != null && truoc.startsWith("/")) {
            session.removeAttribute("trangTruocDangNhap");
            return "redirect:" + truoc;
        }
        return auth != null && auth.getAuthorities().stream()
                .anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN") || a.getAuthority().equals("ROLE_NHANVIEN"))
                ? "redirect:/quan-tri"
                : "redirect:/";
    }

    @GetMapping("/dang-ky")
    public String formDangKy(Model model) {
        model.addAttribute("maTrang", "dang-ky");
        return "dang-ky";
    }

    @PostMapping("/dang-ky")
    public String dangKy(@RequestParam("hoTen") String hoTen,
                         @RequestParam("email") String email,
                         @RequestParam(value = "soDienThoai", required = false) String soDienThoai,
                         @RequestParam("matKhau") String matKhau,
                         @RequestParam("xacNhanMatKhau") String xacNhanMatKhau,
                         Model model, RedirectAttributes redirect) {
        try {
            nguoiDungService.dangKy(hoTen, email, soDienThoai, matKhau, xacNhanMatKhau);
            redirect.addFlashAttribute("thongBao", "Đăng ký thành công, mời bạn đăng nhập");
            return "redirect:/dang-nhap";
        } catch (IllegalArgumentException e) {
            model.addAttribute("loi", e.getMessage());
            model.addAttribute("maTrang", "dang-ky");
            model.addAttribute("hoTen", hoTen);
            model.addAttribute("email", email);
            model.addAttribute("soDienThoai", soDienThoai);
            return "dang-ky";
        }
    }

    @ModelAttribute("daDangNhap")
    public boolean daDangNhap(Authentication auth) {
        return auth != null && auth.isAuthenticated()
                && !(auth instanceof AnonymousAuthenticationToken);
    }
}
