package vn.olongtra.controller;

import org.springframework.data.domain.Page;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.DanhMucBaiViet;
import vn.olongtra.service.BaiVietService;
import vn.olongtra.service.DanhMucService;

import java.util.List;
import java.util.Optional;

/**
 * Chuyên mục bài viết: danh sách theo danh mục và trang chi tiết.
 */
@Controller
@RequestMapping("/bai-viet")
public class BaiVietController {

    private static final int MOI_TRANG = 6;

    private final BaiVietService baiVietService;
    private final DanhMucService danhMucService;

    public BaiVietController(BaiVietService baiVietService, DanhMucService danhMucService) {
        this.baiVietService = baiVietService;
        this.danhMucService = danhMucService;
    }

    @GetMapping
    public String danhSach(@RequestParam(value = "danh-muc", required = false) String slug,
                           @RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                           Model model) {
        int chiSo = Math.max(trang - 1, 0);
        Page<BaiViet> ketQua;
        String tieuDe = "Bài viết";
        DanhMucBaiViet dm = null;

        if (slug != null && !slug.isBlank()) {
            dm = danhMucService.danhMucBaiViet().stream()
                    .filter(d -> d.getSlug().equals(slug)).findFirst().orElse(null);
            if (dm != null) {
                ketQua = baiVietService.theoDanhMuc(dm.getId(), chiSo, MOI_TRANG);
                tieuDe = dm.getTen();
            } else {
                ketQua = Page.empty();
            }
        } else {
            ketQua = baiVietService.danhSach(chiSo, MOI_TRANG);
        }

        model.addAttribute("maTrang", "bai-viet");
        model.addAttribute("dsBaiViet", ketQua);
        model.addAttribute("tieuDe", tieuDe);
        model.addAttribute("danhMucChon", dm);
        model.addAttribute("dsDanhMuc", danhMucService.danhMucBaiViet());
        model.addAttribute("trangHienTai", chiSo + 1);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("urlPhanTrang", slug == null ? "/bai-viet?"
                : "/bai-viet?danh-muc=" + slug + "&");
        return "bai-viet/danh-sach";
    }

    @GetMapping("/{slug}")
    public String chiTiet(@PathVariable("slug") String slug, Model model) {
        Optional<BaiViet> tim = baiVietService.theoSlug(slug);
        if (tim.isEmpty()) {
            return "redirect:/bai-viet";
        }
        BaiViet bv = tim.get();
        baiVietService.tangLuotXem(bv.getId());

        List<BaiViet> lienQuan = baiVietService.lienQuan(bv.getId());
        model.addAttribute("maTrang", "bai-viet");
        model.addAttribute("bv", bv);
        model.addAttribute("dsLienQuan", lienQuan);
        model.addAttribute("dsDanhMuc", danhMucService.danhMucBaiViet());
        return "bai-viet/chi-tiet";
    }
}
