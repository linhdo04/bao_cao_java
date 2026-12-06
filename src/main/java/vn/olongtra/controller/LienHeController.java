package vn.olongtra.controller;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.service.LienHeService;

/**
 * Trang liên hệ và tiếp nhận yêu cầu của khách.
 */
@Controller
public class LienHeController {

    private final LienHeService lienHeService;

    public LienHeController(LienHeService lienHeService) {
        this.lienHeService = lienHeService;
    }

    @GetMapping("/lien-he")
    public String hienThi(Model model) {
        model.addAttribute("maTrang", "lien-he");
        return "lien-he";
    }

    @PostMapping("/lien-he")
    public String gui(@RequestParam("hoTen") String hoTen,
                      @RequestParam("email") String email,
                      @RequestParam(value = "soDienThoai", required = false) String soDienThoai,
                      @RequestParam("chuDe") String chuDe,
                      @RequestParam("noiDung") String noiDung,
                      RedirectAttributes redirect) {
        try {
            lienHeService.tiepNhan(hoTen, email, soDienThoai, chuDe, noiDung);
            redirect.addFlashAttribute("thongBao",
                    "Cảm ơn bạn đã gửi yêu cầu. Chúng tôi phản hồi trong vòng 24 giờ làm việc.");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/lien-he";
    }
}
