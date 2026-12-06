package vn.olongtra.controller;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.TrangThaiDanhGia;
import vn.olongtra.entity.TrangThaiSanPham;
import vn.olongtra.repository.DanhGiaRepository;
import vn.olongtra.repository.SanPhamRepository;
import vn.olongtra.service.BaiVietService;
import vn.olongtra.service.DanhMucService;
import vn.olongtra.service.SanPhamService;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.ArrayList;
import java.util.List;

/**
 * Trang chủ: khối sản phẩm nổi bật, sản phẩm xem nhiều, thương hiệu và bài
 * viết mới.
 */
@Controller
public class TrangChuController {

    private final SanPhamService sanPhamService;
    private final BaiVietService baiVietService;
    private final DanhMucService danhMucService;
    private final DanhGiaRepository danhGiaRepository;
    private final SanPhamRepository sanPhamRepository;

    public TrangChuController(SanPhamService sanPhamService,
                              BaiVietService baiVietService,
                              DanhMucService danhMucService,
                              DanhGiaRepository danhGiaRepository,
                              SanPhamRepository sanPhamRepository) {
        this.sanPhamService = sanPhamService;
        this.baiVietService = baiVietService;
        this.danhMucService = danhMucService;
        this.danhGiaRepository = danhGiaRepository;
        this.sanPhamRepository = sanPhamRepository;
    }

    @GetMapping({"/", "/trang-chu"})
    public String trangChu(Model model) {
        model.addAttribute("maTrang", "trang-chu");
        // lưới 4 cột: cắt còn đúng 4 để không còn thẻ lẻ ở hàng cuối
        model.addAttribute("dsNoiBat", catBot(sanPhamService.sanPhamNoiBat(), 4));
        model.addAttribute("dsXemNhieu", catBot(sanPhamService.sanPhamXemNhieu(), 4));
        model.addAttribute("dsThuongHieuTrang", danhMucService.thuongHieuDangBan());
        List<BaiViet> baiViet = baiVietService.baiVietMoiNhat();
        model.addAttribute("dsBaiViet", baiViet);

        // Số liệu dưới khối hero lấy từ dữ liệu thật, không viết cứng trong template
        model.addAttribute("tongSanPham", sanPhamRepository.countByTrangThai(TrangThaiSanPham.DANG_BAN));
        model.addAttribute("soDongTra", danhMucService.thuongHieuDangBan().size());
        model.addAttribute("soDanhGia", danhGiaRepository.demTheoTrangThai(TrangThaiDanhGia.DA_DUYET));
        BigDecimal diemTb = danhGiaRepository.diemTrungBinhToanHeThong(TrangThaiDanhGia.DA_DUYET);
        model.addAttribute("diemTrungBinh",
                diemTb == null ? null : diemTb.setScale(1, RoundingMode.HALF_UP));
        return "trang-chu";
    }

    /** Giữ lại tối đa {@code soLuong} phần tử đầu để lưới không bị thẻ lẻ. */
    private static <T> List<T> catBot(List<T> ds, int soLuong) {
        if (ds == null || ds.size() <= soLuong) {
            return ds == null ? List.of() : ds;
        }
        return new ArrayList<>(ds.subList(0, soLuong));
    }

    @GetMapping("/gioi-thieu")
    public String gioiThieu(Model model) {
        model.addAttribute("maTrang", "gioi-thieu");
        model.addAttribute("dsThuongHieuTrang", danhMucService.thuongHieuDangBan());
        return "gioi-thieu";
    }
}
