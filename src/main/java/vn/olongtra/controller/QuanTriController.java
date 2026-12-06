package vn.olongtra.controller;

import org.springframework.data.domain.Page;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.DanhGia;
import vn.olongtra.entity.DanhMuc;
import vn.olongtra.entity.DonHang;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiBaiViet;
import vn.olongtra.entity.TrangThaiDanhGia;
import vn.olongtra.entity.TrangThaiDonHang;
import vn.olongtra.entity.TrangThaiLienHe;
import vn.olongtra.entity.TrangThaiSanPham;
import vn.olongtra.repository.BaiVietRepository;
import vn.olongtra.repository.DanhGiaRepository;
import vn.olongtra.repository.DanhMucRepository;
import vn.olongtra.repository.LienHeRepository;
import vn.olongtra.repository.NguoiDungRepository;
import vn.olongtra.repository.SanPhamRepository;
import vn.olongtra.repository.ThuongHieuRepository;
import vn.olongtra.repository.VaiTroRepository;
import vn.olongtra.service.QuanTriNoiDungService;
import vn.olongtra.service.DonHangService;
import vn.olongtra.service.NguoiDungService;
import vn.olongtra.service.SanPhamService;
import vn.olongtra.service.ThongKeService;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

/**
 * Khu vực quản trị: bảng điều khiển, đơn hàng, sản phẩm, bài viết, đánh giá,
 * liên hệ và người dùng.
 */
@Controller
@RequestMapping("/quan-tri")
public class QuanTriController {

    private static final int DONG_MOI_TRANG = 15;

    private final ThongKeService thongKeService;
    private final DonHangService donHangService;
    private final SanPhamService sanPhamService;
    private final NguoiDungService nguoiDungService;
    private final SanPhamRepository sanPhamRepository;
    private final DanhMucRepository danhMucRepository;
    private final BaiVietRepository baiVietRepository;
    private final DanhGiaRepository danhGiaRepository;
    private final LienHeRepository lienHeRepository;
    private final ThuongHieuRepository thuongHieuRepository;
    private final QuanTriNoiDungService noiDungService;
    private final VaiTroRepository vaiTroRepository;

    public QuanTriController(ThongKeService thongKeService,
                             DonHangService donHangService,
                             SanPhamService sanPhamService,
                             NguoiDungService nguoiDungService,
                             SanPhamRepository sanPhamRepository,
                             DanhMucRepository danhMucRepository,
                             BaiVietRepository baiVietRepository,
                             DanhGiaRepository danhGiaRepository,
                             LienHeRepository lienHeRepository,
                             ThuongHieuRepository thuongHieuRepository,
                             QuanTriNoiDungService noiDungService,
                             VaiTroRepository vaiTroRepository) {
        this.thongKeService = thongKeService;
        this.donHangService = donHangService;
        this.sanPhamService = sanPhamService;
        this.nguoiDungService = nguoiDungService;
        this.sanPhamRepository = sanPhamRepository;
        this.danhMucRepository = danhMucRepository;
        this.baiVietRepository = baiVietRepository;
        this.danhGiaRepository = danhGiaRepository;
        this.lienHeRepository = lienHeRepository;
        this.thuongHieuRepository = thuongHieuRepository;
        this.noiDungService = noiDungService;
        this.vaiTroRepository = vaiTroRepository;
    }

    // ------------------------------------------------------ BẢNG ĐIỀU KHIỂN
    @GetMapping
    public String tongQuan(Model model) {
        model.addAttribute("maQT", "tong-quan");
        model.addAttribute("tk", thongKeService.tongQuan());
        model.addAttribute("doanhThuThang", thongKeService.doanhThuTheoThang());
        model.addAttribute("caoCot", chieuCaoCot(thongKeService.doanhThuTheoThang()));
        model.addAttribute("banChay", thongKeService.sanPhamBanChay());
        model.addAttribute("theoDanhMuc", thongKeService.doanhThuTheoDanhMuc());
        model.addAttribute("donMoi", thongKeService.donMoiNhat(6));
        model.addAttribute("sapHet", thongKeService.canhBaoTonKho());
        model.addAttribute("dgChoDuyet", thongKeService.danhGiaChoDuyet());
        model.addAttribute("soTheoTrangThai", thongKeService.soDonTheoTrangThai());
        model.addAttribute("tongDaBan", thongKeService.tongSoLuongDaBan());
        return "quan-tri/tong-quan";
    }

    /** Quy đổi doanh thu từng tháng thành chiều cao cột (px) cho biểu đồ CSS. */
    private static java.util.List<Integer> chieuCaoCot(List<Map<String, Object>> doanhThu) {
        double lonNhat = 0;
        for (Map<String, Object> d : doanhThu) {
            Object gt = d.get("doanhThu");
            if (gt instanceof BigDecimal tien) {
                lonNhat = Math.max(lonNhat, tien.doubleValue());
            }
        }
        java.util.List<Integer> ds = new java.util.ArrayList<>();
        for (Map<String, Object> d : doanhThu) {
            Object gt = d.get("doanhThu");
            double tien = gt instanceof BigDecimal b ? b.doubleValue() : 0;
            ds.add(lonNhat <= 0 ? 8 : (int) Math.max(8, Math.round(tien / lonNhat * 170)));
        }
        return ds;
    }

    // ------------------------------------------------------ ĐƠN HÀNG
    @GetMapping("/don-hang")
    public String donHang(@RequestParam(value = "trang-thai", required = false) TrangThaiDonHang trangThai,
                          @RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                          Model model) {
        Page<DonHang> ketQua = trangThai == null
                ? donHangService.tatCaDon(Math.max(trang - 1, 0), DONG_MOI_TRANG)
                : donHangService.donTheoTrangThai(trangThai, Math.max(trang - 1, 0), DONG_MOI_TRANG);
        model.addAttribute("maQT", "don-hang");
        model.addAttribute("dsDon", ketQua);
        model.addAttribute("trangThaiChon", trangThai);
        model.addAttribute("dsTrangThai", TrangThaiDonHang.values());
        model.addAttribute("trangHienTai", trang);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("urlPhanTrang", trangThai == null ? "/quan-tri/don-hang?"
                : "/quan-tri/don-hang?trang-thai=" + trangThai.name() + "&");
        model.addAttribute("soTheoTrangThai", thongKeService.soDonTheoTrangThai());
        return "quan-tri/don-hang";
    }

    @GetMapping("/don-hang/{id}")
    public String chiTietDon(@PathVariable("id") Long id, Model model) {
        DonHang dh = donHangService.chiTietDayDu(id).orElse(null);
        if (dh == null) {
            return "redirect:/quan-tri/don-hang";
        }
        model.addAttribute("maQT", "don-hang");
        model.addAttribute("don", dh);
        model.addAttribute("dsDong", donHangService.dongCuaDon(id));
        model.addAttribute("dsLichSu", donHangService.lichSuTrangThai(id));
        model.addAttribute("keTiep", donHangService.trangThaiKeTiep(dh.getTrangThai()));
        return "quan-tri/chi-tiet-don";
    }

    @PostMapping("/don-hang/{id}/trang-thai")
    public String doiTrangThai(@PathVariable("id") Long id,
                               @RequestParam("trangThai") TrangThaiDonHang trangThai,
                               @RequestParam(value = "ghiChu", required = false) String ghiChu,
                               Authentication auth, RedirectAttributes redirect) {
        try {
            Long nguoiDungId = nguoiDungService.theoEmail(auth.getName()).map(NguoiDung::getId).orElse(null);
            donHangService.chuyenTrangThai(id, trangThai, nguoiDungId, ghiChu);
            redirect.addFlashAttribute("thongBao", "Đã chuyển đơn sang " + trangThai.getMoTa());
        } catch (RuntimeException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/don-hang/" + id;
    }

    @PostMapping("/don-hang/{id}/da-thanh-toan")
    public String danhDauDaThanhToan(@PathVariable("id") Long id, Authentication auth,
                                     RedirectAttributes redirect) {
        Long nguoiDungId = nguoiDungService.theoEmail(auth.getName()).map(NguoiDung::getId).orElse(null);
        donHangService.danhDauDaThanhToan(id, nguoiDungId);
        redirect.addFlashAttribute("thongBao", "Đã ghi nhận thanh toán");
        return "redirect:/quan-tri/don-hang/" + id;
    }

    // ------------------------------------------------------ SẢN PHẨM
    @GetMapping("/san-pham")
    public String sanPham(@RequestParam(value = "q", required = false) String tuKhoa,
                          @RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                          Model model) {
        Page<SanPham> ketQua = (tuKhoa == null || tuKhoa.isBlank())
                ? sanPhamRepository.findAll(org.springframework.data.domain.PageRequest.of(
                        Math.max(trang - 1, 0), DONG_MOI_TRANG,
                        org.springframework.data.domain.Sort.by("id").descending()))
                : sanPhamRepository.findByTenSanPhamContainingIgnoreCaseAndTrangThai(
                        tuKhoa.trim(), TrangThaiSanPham.DANG_BAN,
                        org.springframework.data.domain.PageRequest.of(Math.max(trang - 1, 0), DONG_MOI_TRANG));
        model.addAttribute("maQT", "san-pham");
        model.addAttribute("dsSp", ketQua);
        model.addAttribute("tuKhoa", tuKhoa);
        model.addAttribute("trangHienTai", trang);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("urlPhanTrang", "/quan-tri/san-pham?" + (tuKhoa == null ? "" : "q=" + tuKhoa + "&"));
        return "quan-tri/san-pham";
    }

    @GetMapping("/san-pham/{id}")
    public String suaSanPham(@PathVariable("id") Long id, Model model) {
        SanPham sp = sanPhamService.theoId(id).orElse(null);
        if (sp == null) {
            return "redirect:/quan-tri/san-pham";
        }
        model.addAttribute("maQT", "san-pham");
        model.addAttribute("sp", sp);
        model.addAttribute("form", vn.olongtra.dto.SanPhamForm.tu(sp));
        model.addAttribute("dangTao", Boolean.FALSE);
        model.addAttribute("dsBienThe", sanPhamService.bienTheCuaSanPham(id));
        model.addAttribute("dsDanhMuc", danhMucRepository.findAllByOrderByThuTuAsc());
        model.addAttribute("dsThuongHieu", thuongHieuRepository.findByTrangThaiTrueOrderByIdAsc());
        model.addAttribute("dsTrangThai", TrangThaiSanPham.values());
        return "quan-tri/sua-san-pham";
    }

    @PostMapping("/san-pham/{id}")
    public String luuSanPham(@PathVariable("id") Long id,
                             @ModelAttribute("form") vn.olongtra.dto.SanPhamForm form,
                             RedirectAttributes redirect) {
        try {
            SanPham sp = noiDungService.suaSanPham(id, form);
            redirect.addFlashAttribute("thongBao", "Đã lưu sản phẩm " + sp.getTenSanPham());
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/san-pham/" + id;
    }

    // ------------------------------------------------------ BÀI VIẾT
    @GetMapping("/bai-viet")
    public String baiViet(@RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                          Model model) {
        Page<BaiViet> ketQua = baiVietRepository.findAll(org.springframework.data.domain.PageRequest.of(
                Math.max(trang - 1, 0), DONG_MOI_TRANG,
                org.springframework.data.domain.Sort.by("ngayTao").descending()));
        model.addAttribute("maQT", "bai-viet");
        model.addAttribute("dsBv", ketQua);
        model.addAttribute("trangHienTai", trang);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("urlPhanTrang", "/quan-tri/bai-viet?");
        return "quan-tri/bai-viet";
    }

    @PostMapping("/bai-viet/{id}/trang-thai")
    public String doiTrangThaiBaiViet(@PathVariable("id") Long id,
                                      @RequestParam("trangThai") TrangThaiBaiViet trangThai,
                                      RedirectAttributes redirect) {
        baiVietRepository.findById(id).ifPresent(bv -> {
            bv.setTrangThai(trangThai);
            if (trangThai == TrangThaiBaiViet.DA_DANG && bv.getNgayDang() == null) {
                bv.setNgayDang(LocalDateTime.now());
            }
            baiVietRepository.save(bv);
        });
        redirect.addFlashAttribute("thongBao", "Đã cập nhật trạng thái bài viết");
        return "redirect:/quan-tri/bai-viet";
    }

    // ------------------------------------------------------ ĐÁNH GIÁ
    @GetMapping("/danh-gia")
    public String danhGia(@RequestParam(value = "trang-thai", required = false) TrangThaiDanhGia trangThai,
                          Model model) {
        List<DanhGia> ds = trangThai == null
                ? danhGiaRepository.findAll()
                : danhGiaRepository.findByTrangThaiOrderByNgayTaoDesc(trangThai).stream().toList();
        model.addAttribute("maQT", "danh-gia");
        model.addAttribute("dsDg", ds);
        model.addAttribute("trangThaiChon", trangThai);
        model.addAttribute("dsTrangThai", TrangThaiDanhGia.values());
        return "quan-tri/danh-gia";
    }

    @PostMapping("/danh-gia/{id}")
    public String duyetDanhGia(@PathVariable("id") Long id,
                               @RequestParam("trangThai") TrangThaiDanhGia trangThai,
                               RedirectAttributes redirect) {
        danhGiaRepository.findById(id).ifPresent(dg -> {
            dg.setTrangThai(trangThai);
            danhGiaRepository.save(dg);
            if (dg.getSanPham() != null) {
                sanPhamService.capNhatDiemDanhGia(dg.getSanPham().getId());
            }
        });
        redirect.addFlashAttribute("thongBao", "Đã cập nhật đánh giá");
        return "redirect:/quan-tri/danh-gia";
    }

    // ------------------------------------------------------ LIÊN HỆ
    @GetMapping("/lien-he")
    public String lienHe(@RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                         Model model) {
        Page<vn.olongtra.entity.LienHe> ketQua = lienHeRepository.findAll(
                org.springframework.data.domain.PageRequest.of(Math.max(trang - 1, 0), DONG_MOI_TRANG,
                        org.springframework.data.domain.Sort.by("ngayGui").descending()));
        model.addAttribute("maQT", "lien-he");
        model.addAttribute("dsLh", ketQua);
        model.addAttribute("trangHienTai", trang);
        model.addAttribute("tongTrang", ketQua.getTotalPages());
        model.addAttribute("urlPhanTrang", "/quan-tri/lien-he?");
        return "quan-tri/lien-he";
    }

    @PostMapping("/lien-he/{id}")
    public String xuLyLienHe(@PathVariable("id") Long id,
                             @RequestParam("trangThai") TrangThaiLienHe trangThai,
                             RedirectAttributes redirect) {
        lienHeRepository.findById(id).ifPresent(lh -> {
            lh.setTrangThai(trangThai);
            lienHeRepository.save(lh);
        });
        redirect.addFlashAttribute("thongBao", "Đã cập nhật trạng thái liên hệ");
        return "redirect:/quan-tri/lien-he";
    }

    // ------------------------------------------------------ NGƯỜI DÙNG
    @GetMapping("/nguoi-dung")
    public String nguoiDung(@RequestParam(value = "q", required = false) String tuKhoa,
                            @RequestParam(value = "trang", required = false, defaultValue = "1") int trang,
                            Model model) {
        model.addAttribute("maQT", "nguoi-dung");
        model.addAttribute("dsNd", thongKeService.danhSachNguoiDung(tuKhoa, Math.max(trang - 1, 0)));
        model.addAttribute("tuKhoa", tuKhoa);
        model.addAttribute("trangHienTai", trang);
        model.addAttribute("tongTrang", thongKeService.danhSachNguoiDung(tuKhoa, Math.max(trang - 1, 0)).getTotalPages());
        model.addAttribute("urlPhanTrang", "/quan-tri/nguoi-dung?" + (tuKhoa == null ? "" : "q=" + tuKhoa + "&"));
        model.addAttribute("dsVaiTro", vaiTroRepository.findAll(
                org.springframework.data.domain.Sort.by("id").ascending()));
        return "quan-tri/nguoi-dung";
    }
}
