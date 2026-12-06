package vn.olongtra.controller;

import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.service.DanhGiaService;
import vn.olongtra.service.NguoiDungService;
import vn.olongtra.service.SanPhamService;

/**
 * Tiếp nhận đánh giá sản phẩm do khách hàng gửi.
 */
@Controller
@RequestMapping("/danh-gia")
public class DanhGiaController {

    private final DanhGiaService danhGiaService;
    private final SanPhamService sanPhamService;
    private final NguoiDungService nguoiDungService;

    public DanhGiaController(DanhGiaService danhGiaService,
                             SanPhamService sanPhamService,
                             NguoiDungService nguoiDungService) {
        this.danhGiaService = danhGiaService;
        this.sanPhamService = sanPhamService;
        this.nguoiDungService = nguoiDungService;
    }

    @PostMapping
    public String gui(Authentication auth,
                      @RequestParam("sanPhamId") Long sanPhamId,
                      @RequestParam("diem") int diem,
                      @RequestParam(value = "tieuDe", required = false) String tieuDe,
                      @RequestParam("noiDung") String noiDung,
                      RedirectAttributes redirect) {
        SanPham sp = sanPhamService.theoId(sanPhamId).orElse(null);
        if (sp == null) {
            return "redirect:/san-pham";
        }
        try {
            NguoiDung nd = nguoiDungService.theoEmail(auth.getName())
                    .orElseThrow(() -> new IllegalStateException("Không xác định được tài khoản"));
            danhGiaService.guiDanhGia(sanPhamId, nd.getId(), diem, tieuDe, noiDung);
            redirect.addFlashAttribute("thongBao", "Cảm ơn bạn! Đánh giá sẽ hiển thị sau khi được duyệt.");
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/san-pham/" + sp.getSlug() + "#danh-gia";
    }
}
