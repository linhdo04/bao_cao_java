package vn.olongtra.controller;

import org.springframework.data.domain.Page;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.dto.TheSanPham;
import vn.olongtra.entity.BienTheSanPham;
import vn.olongtra.entity.DanhMuc;
import vn.olongtra.entity.HinhAnhSanPham;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.ThuongHieu;
import vn.olongtra.service.DanhMucService;
import vn.olongtra.service.DanhGiaService;
import vn.olongtra.service.SanPhamService;

import java.math.BigDecimal;
import java.util.List;
import java.util.Optional;

/**
 * Danh sách và chi tiết sản phẩm.
 *
 * <p>Một trang duy nhất phục vụ cả duyệt toàn bộ, lọc theo danh mục, lọc theo
 * thương hiệu, lọc theo khoảng giá và tìm kiếm — các bộ lọc kết hợp được với
 * nhau qua tham số truy vấn thay vì mỗi tổ hợp một đường dẫn riêng.</p>
 */
@Controller
public class SanPhamController {

    private static final int SO_SP_MOI_TRANG = 12;

    private final SanPhamService sanPhamService;
    private final DanhMucService danhMucService;
    private final DanhGiaService danhGiaService;

    public SanPhamController(SanPhamService sanPhamService,
                             DanhMucService danhMucService,
                             DanhGiaService danhGiaService) {
        this.sanPhamService = sanPhamService;
        this.danhMucService = danhMucService;
        this.danhGiaService = danhGiaService;
    }

    @GetMapping("/san-pham")
    public String danhSach(@RequestParam(value = "q", required = false) String tuKhoa,
                           @RequestParam(value = "danh-muc", required = false) String slugDanhMuc,
                           @RequestParam(value = "thuong-hieu", required = false) String slugThuongHieu,
                           @RequestParam(value = "gia-tu", required = false) BigDecimal giaTu,
                           @RequestParam(value = "gia-den", required = false) BigDecimal giaDen,
                           @RequestParam(value = "sap-xep", required = false, defaultValue = "moi") String sapXep,
                           @RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                           Model model) {

        int chiSo = Math.max(trang - 1, 0);
        Page<TheSanPham> ketQua;
        String tieuDe = "Tất cả sản phẩm";
        DanhMuc danhMucChon = null;
        ThuongHieu thuongHieuChon = null;

        if (tuKhoa != null && !tuKhoa.isBlank()) {
            ketQua = sanPhamService.timKiem(tuKhoa.trim(), chiSo, SO_SP_MOI_TRANG);
            tieuDe = "Kết quả cho “" + tuKhoa.trim() + "”";
        } else if (slugDanhMuc != null && !slugDanhMuc.isBlank()) {
            Optional<DanhMuc> dm = danhMucService.danhMucTheoSlug(slugDanhMuc);
            if (dm.isPresent()) {
                danhMucChon = dm.get();
                ketQua = sanPhamService.theoDanhMuc(dm.get().getId(), chiSo, SO_SP_MOI_TRANG, sapXep);
                tieuDe = dm.get().getTenDanhMuc();
            } else {
                ketQua = Page.empty();
            }
        } else if (slugThuongHieu != null && !slugThuongHieu.isBlank()) {
            Optional<ThuongHieu> th = danhMucService.thuongHieuTheoSlug(slugThuongHieu);
            if (th.isPresent()) {
                thuongHieuChon = th.get();
                ketQua = sanPhamService.theoThuongHieu(thuongHieuChon.getId(), chiSo,
                                                        SO_SP_MOI_TRANG, sapXep);
                tieuDe = "Dòng trà " + thuongHieuChon.getTenThuongHieu();
            } else {
                ketQua = Page.empty();
                tieuDe = "Không tìm thấy thương hiệu";
            }
        } else if (giaTu != null || giaDen != null) {
            ketQua = sanPhamService.theoKhoangGia(giaTu, giaDen, chiSo, SO_SP_MOI_TRANG);
            tieuDe = "Lọc theo giá";
        } else {
            ketQua = sanPhamService.danhSachDangBan(chiSo, SO_SP_MOI_TRANG, sapXep);
        }

        // Đang lọc theo thương hiệu thì tô sáng mục "Thương hiệu", không phải "Sản phẩm".
        model.addAttribute("maTrang", thuongHieuChon != null ? "thuong-hieu" : "san-pham");
        model.addAttribute("thuongHieuChon", thuongHieuChon);
        model.addAttribute("dsSanPham", ketQua);
        model.addAttribute("tieuDe", tieuDe);
        model.addAttribute("tuKhoa", tuKhoa);
        model.addAttribute("slugDanhMuc", slugDanhMuc);
        model.addAttribute("slugThuongHieu", slugThuongHieu);
        model.addAttribute("giaTu", giaTu);
        model.addAttribute("giaDen", giaDen);
        model.addAttribute("sapXep", sapXep);
        model.addAttribute("trangHienTai", chiSo + 1);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("danhMucChon", danhMucChon);
        model.addAttribute("dsDanhMucLoc", danhMucService.cayDanhMuc());
        model.addAttribute("dsThuongHieuLoc", danhMucService.thuongHieuDangBan());

        // Đường dẫn phân trang: giữ nguyên các bộ lọc đang chọn, chỉ thay số trang.
        StringBuilder url = new StringBuilder("/san-pham?");
        if (tuKhoa != null && !tuKhoa.isBlank()) {
            url.append("q=").append(java.net.URLEncoder.encode(tuKhoa.trim(), java.nio.charset.StandardCharsets.UTF_8)).append('&');
        }
        if (slugDanhMuc != null && !slugDanhMuc.isBlank()) {
            url.append("danh-muc=").append(slugDanhMuc).append('&');
        }
        if (slugThuongHieu != null && !slugThuongHieu.isBlank()) {
            url.append("thuong-hieu=").append(slugThuongHieu).append('&');
        }
        if (giaTu != null) {
            url.append("gia-tu=").append(giaTu.toPlainString()).append('&');
        }
        if (giaDen != null) {
            url.append("gia-den=").append(giaDen.toPlainString()).append('&');
        }
        if (sapXep != null && !sapXep.isBlank()) {
            url.append("sap-xep=").append(sapXep).append('&');
        }
        model.addAttribute("urlPhanTrang", url.toString());
        return "san-pham/danh-sach";
    }

    @GetMapping("/san-pham/{slug}")
    public String chiTiet(@PathVariable("slug") String slug, Model model,
                          RedirectAttributes redirect) {
        Optional<SanPham> tim = sanPhamService.theoSlug(slug);
        if (tim.isEmpty()) {
            redirect.addFlashAttribute("loi", "Không tìm thấy sản phẩm bạn cần xem");
            return "redirect:/san-pham";
        }
        SanPham sp = tim.get();
        sanPhamService.tangLuotXem(sp.getId());

        List<BienTheSanPham> bienThe = sanPhamService.bienTheCuaSanPham(sp.getId());
        List<HinhAnhSanPham> hinhAnh = sanPhamService.hinhAnhCuaSanPham(sp.getId());

        model.addAttribute("maTrang", "san-pham");
        model.addAttribute("sp", sp);
        model.addAttribute("dsBienThe", bienThe);
        model.addAttribute("dsHinhAnh", hinhAnh);
        model.addAttribute("anhChinh", hinhAnh.isEmpty()
                ? sp.getHinhAnhList().stream().findFirst().map(HinhAnhSanPham::getDuongDan).orElse(null)
                : hinhAnh.get(0).getDuongDan());
        model.addAttribute("dsDanhGia", sanPhamService.danhGiaDaDuyet(sp.getId()));
        model.addAttribute("dsLienQuan", sanPhamService.sanPhamLienQuan(sp, 4));
        return "san-pham/chi-tiet";
    }
}
