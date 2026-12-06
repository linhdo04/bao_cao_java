package vn.olongtra.controller;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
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

import java.math.BigDecimal;

import vn.olongtra.dto.BaiVietForm;
import vn.olongtra.dto.SanPhamForm;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.HinhAnhSanPham;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiBaiViet;
import vn.olongtra.entity.TrangThaiNguoiDung;
import vn.olongtra.entity.TrangThaiSanPham;
import vn.olongtra.entity.VaiTro;
import vn.olongtra.repository.BaiVietRepository;
import vn.olongtra.repository.HinhAnhSanPhamRepository;
import vn.olongtra.repository.NguoiDungRepository;
import vn.olongtra.repository.VaiTroRepository;
import vn.olongtra.service.LuuTruTepService;
import vn.olongtra.service.NguoiDungService;
import vn.olongtra.service.QuanTriNoiDungService;
import vn.olongtra.service.SanPhamService;

/**
 * Phần ghi của khu quản trị: tạo mới, sửa và xoá sản phẩm, bài viết, người dùng.
 *
 * <p>Tách khỏi {@link QuanTriController} để phần danh sách giữ được gọn. Mọi
 * thao tác ghi đều kết thúc bằng chuyển hướng kèm thông báo, tránh việc tải
 * lại trang gửi lặp biểu mẫu.</p>
 */
@Controller
@RequestMapping("/quan-tri")
public class QuanTriTaoController {

    private static final int DONG_MOI_TRANG = 15;

    private final QuanTriNoiDungService noiDungService;
    private final SanPhamService sanPhamService;
    private final NguoiDungService nguoiDungService;
    private final LuuTruTepService luuTruTepService;
    private final BaiVietRepository baiVietRepository;
    private final NguoiDungRepository nguoiDungRepository;
    private final VaiTroRepository vaiTroRepository;
    private final HinhAnhSanPhamRepository hinhAnhRepository;

    public QuanTriTaoController(QuanTriNoiDungService noiDungService,
                                SanPhamService sanPhamService,
                                NguoiDungService nguoiDungService,
                                LuuTruTepService luuTruTepService,
                                BaiVietRepository baiVietRepository,
                                NguoiDungRepository nguoiDungRepository,
                                VaiTroRepository vaiTroRepository,
                                HinhAnhSanPhamRepository hinhAnhRepository) {
        this.noiDungService = noiDungService;
        this.sanPhamService = sanPhamService;
        this.nguoiDungService = nguoiDungService;
        this.luuTruTepService = luuTruTepService;
        this.baiVietRepository = baiVietRepository;
        this.nguoiDungRepository = nguoiDungRepository;
        this.vaiTroRepository = vaiTroRepository;
        this.hinhAnhRepository = hinhAnhRepository;
    }

    // ------------------------------------------------- SẢN PHẨM: TẠO MỚI

    @GetMapping("/san-pham/tao-moi")
    public String formTaoSanPham(Model model) {
        SanPhamForm form = new SanPhamForm();
        form.setMaSanPham(noiDungService.maSanPhamKeTiep());
        model.addAttribute("maQT", "san-pham");
        model.addAttribute("form", form);
        napDuLieuFormSanPham(model);
        model.addAttribute("dangTao", Boolean.TRUE);
        return "quan-tri/sua-san-pham";
    }

    @PostMapping("/san-pham/tao-moi")
    public String taoSanPham(SanPhamForm form,
                             @RequestParam(value = "dsTep", required = false) MultipartFile[] dsTep,
                             @RequestParam(value = "tenBienThe", required = false) String tenBienThe,
                             @RequestParam(value = "quyCach", required = false) String quyCach,
                             @RequestParam(value = "giaBan", required = false) BigDecimal giaBan,
                             @RequestParam(value = "soLuongTon", required = false) Integer soLuongTon,
                             RedirectAttributes redirect) {
        try {
            SanPham sp = noiDungService.taoSanPham(form);

            // Biến thể đầu tiên: bắt buộc phải có thì sản phẩm mới bán được.
            noiDungService.taoBienThe(sp.getId(), tenBienThe, quyCach, null,
                    giaBan == null ? form.getGiaNiemYet() : giaBan, null, soLuongTon, 5);

            int soAnh = luuAnhSanPham(sp, dsTep, null);
            StringBuilder tb = new StringBuilder("Đã thêm sản phẩm ")
                    .append(sp.getMaSanPham()).append(" - ").append(sp.getTenSanPham());
            if (soAnh > 0) {
                tb.append(" kèm ").append(soAnh).append(" ảnh");
            }
            redirect.addFlashAttribute("thongBao", tb.toString());
            return "redirect:/quan-tri/san-pham/" + sp.getId();
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
            redirect.addFlashAttribute("formCu", form);
            return "redirect:/quan-tri/san-pham/tao-moi";
        }
    }

    /** Lưu ảnh tải lên cho sản phẩm; trả về số ảnh đã lưu. */
    private int luuAnhSanPham(SanPham sp, MultipartFile[] dsTep, String altText) {
        if (dsTep == null || dsTep.length == 0) {
            return 0;
        }
        int soAnh = 0;
        boolean daCoAnhChinh = hinhAnhRepository
                .findFirstBySanPhamIdAndLaAnhChinhTrue(sp.getId()).isPresent();
        int thuTu = hinhAnhRepository.findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(sp.getId()).size();
        for (MultipartFile tep : dsTep) {
            if (tep == null || tep.isEmpty()) {
                continue;
            }
            String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.SAN_PHAM);
            HinhAnhSanPham anh = new HinhAnhSanPham();
            anh.setSanPham(sp);
            anh.setDuongDan(duongDan);
            anh.setAltText(altText == null || altText.isBlank() ? sp.getTenSanPham() : altText.trim());
            anh.setLaAnhChinh(!daCoAnhChinh && soAnh == 0);
            anh.setThuTu(thuTu++);
            hinhAnhRepository.save(anh);
            soAnh++;
        }
        return soAnh;
    }

    private void napDuLieuFormSanPham(Model model) {
        model.addAttribute("dsDanhMuc", noiDungService.dsDanhMuc());
        model.addAttribute("dsThuongHieu", noiDungService.dsThuongHieu());
        model.addAttribute("dsTrangThai", TrangThaiSanPham.values());
    }

    // ------------------------------------------------- SẢN PHẨM: XOÁ, BIẾN THỂ

    @PostMapping("/san-pham/{id}/xoa")
    public String xoaSanPham(@PathVariable("id") Long id, RedirectAttributes redirect) {
        try {
            noiDungService.xoaSanPham(id);
            redirect.addFlashAttribute("thongBao", "Đã xoá sản phẩm");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
            return "redirect:/quan-tri/san-pham/" + id;
        }
        return "redirect:/quan-tri/san-pham";
    }

    @PostMapping("/san-pham/{id}/bien-the")
    public String themBienThe(@PathVariable("id") Long id,
                              @RequestParam(value = "tenBienThe", required = false) String tenBienThe,
                              @RequestParam(value = "quyCach", required = false) String quyCach,
                              @RequestParam(value = "khoiLuongGram", required = false) Integer khoiLuongGram,
                              @RequestParam("giaBan") BigDecimal giaBan,
                              @RequestParam(value = "giaKhuyenMai", required = false) BigDecimal giaKhuyenMai,
                              @RequestParam(value = "soLuongTon", required = false) Integer soLuongTon,
                              @RequestParam(value = "soLuongToiThieu", required = false) Integer soLuongToiThieu,
                              RedirectAttributes redirect) {
        try {
            noiDungService.taoBienThe(id, tenBienThe, quyCach, khoiLuongGram,
                    giaBan, giaKhuyenMai, soLuongTon, soLuongToiThieu);
            redirect.addFlashAttribute("thongBao", "Đã thêm biến thể");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/san-pham/" + id;
    }

    @PostMapping("/bien-the/{id}/xoa")
    public String xoaBienThe(@PathVariable("id") Long id,
                             @RequestParam("sanPhamId") Long sanPhamId,
                             RedirectAttributes redirect) {
        try {
            noiDungService.xoaBienThe(id);
            redirect.addFlashAttribute("thongBao", "Đã xoá biến thể");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/san-pham/" + sanPhamId;
    }

    // ------------------------------------------------------------- BÀI VIẾT

    @GetMapping("/bai-viet/tao-moi")
    public String formTaoBaiViet(Model model) {
        model.addAttribute("maQT", "bai-viet");
        model.addAttribute("form", new BaiVietForm());
        model.addAttribute("dsDanhMucBaiViet", noiDungService.dsDanhMucBaiViet());
        model.addAttribute("dsTrangThai", TrangThaiBaiViet.values());
        model.addAttribute("dangTao", Boolean.TRUE);
        return "quan-tri/tao-bai-viet";
    }

    @PostMapping("/bai-viet/tao-moi")
    public String taoBaiViet(BaiVietForm form,
                             @RequestParam(value = "trangThai", required = false) TrangThaiBaiViet trangThai,
                             @RequestParam(value = "anh", required = false) MultipartFile anh,
                             Authentication auth,
                             RedirectAttributes redirect) {
        try {
            if (anh != null && !anh.isEmpty()) {
                form.setAnhDaiDien(luuTruTepService.luu(anh, LuuTruTepService.LoaiAnh.BAI_VIET));
            }
            NguoiDung tacGia = nguoiDungHienTai(auth);
            BaiViet bv = noiDungService.taoBaiViet(form, tacGia, trangThai);
            redirect.addFlashAttribute("thongBao", "Đã thêm bài viết \"" + bv.getTieuDe() + "\"");
            return "redirect:/quan-tri/bai-viet/" + bv.getId() + "/sua";
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
            redirect.addFlashAttribute("formCu", form);
            return "redirect:/quan-tri/bai-viet/tao-moi";
        }
    }

    @GetMapping("/bai-viet/{id}/sua")
    public String formSuaBaiViet(@PathVariable("id") Long id, Model model, RedirectAttributes redirect) {
        BaiViet bv = baiVietRepository.findById(id).orElse(null);
        if (bv == null) {
            redirect.addFlashAttribute("loi", "Không tìm thấy bài viết");
            return "redirect:/quan-tri/bai-viet";
        }
        model.addAttribute("maQT", "bai-viet");
        model.addAttribute("bv", bv);
        model.addAttribute("form", BaiVietForm.tu(bv));
        model.addAttribute("dsDanhMucBaiViet", noiDungService.dsDanhMucBaiViet());
        model.addAttribute("dsTrangThai", TrangThaiBaiViet.values());
        return "quan-tri/tao-bai-viet";
    }

    @PostMapping("/bai-viet/{id}/sua")
    public String suaBaiViet(@PathVariable("id") Long id,
                             BaiVietForm form,
                             @RequestParam(value = "trangThai", required = false) TrangThaiBaiViet trangThai,
                             @RequestParam(value = "anh", required = false) MultipartFile anh,
                             RedirectAttributes redirect) {
        try {
            if (anh != null && !anh.isEmpty()) {
                BaiViet cu = baiVietRepository.findById(id).orElse(null);
                String anhMoi = luuTruTepService.luu(anh, LuuTruTepService.LoaiAnh.BAI_VIET);
                form.setAnhDaiDien(anhMoi);
                if (cu != null && cu.getAnhDaiDien() != null) {
                    luuTruTepService.xoa(cu.getAnhDaiDien());
                }
            }
            noiDungService.suaBaiViet(id, form, trangThai);
            redirect.addFlashAttribute("thongBao", "Đã lưu bài viết");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/bai-viet/" + id + "/sua";
    }

    @PostMapping("/bai-viet/{id}/xoa")
    public String xoaBaiViet(@PathVariable("id") Long id, RedirectAttributes redirect) {
        try {
            BaiViet bv = baiVietRepository.findById(id).orElse(null);
            String anh = bv == null ? null : bv.getAnhDaiDien();
            noiDungService.xoaBaiViet(id);
            luuTruTepService.xoa(anh);
            redirect.addFlashAttribute("thongBao", "Đã xoá bài viết");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/bai-viet";
    }

    // ----------------------------------------------------------- NGƯỜI DÙNG

    @GetMapping("/nguoi-dung/tao-moi")
    public String formTaoNguoiDung(Model model) {
        model.addAttribute("maQT", "nguoi-dung");
        model.addAttribute("dsVaiTro", vaiTroRepository.findAll(Sort.by("id").ascending()));
        model.addAttribute("dsTrangThai", TrangThaiNguoiDung.values());
        model.addAttribute("dangTao", Boolean.TRUE);
        return "quan-tri/tao-nguoi-dung";
    }

    @PostMapping("/nguoi-dung/tao-moi")
    public String taoNguoiDung(@RequestParam("hoTen") String hoTen,
                               @RequestParam("email") String email,
                               @RequestParam(value = "soDienThoai", required = false) String soDienThoai,
                               @RequestParam("matKhau") String matKhau,
                               @RequestParam(value = "maVaiTro", required = false) String maVaiTro,
                               @RequestParam(value = "trangThai", required = false) TrangThaiNguoiDung trangThai,
                               RedirectAttributes redirect) {
        try {
            NguoiDung nd = nguoiDungService.taoNguoiDung(hoTen, email, soDienThoai,
                    matKhau, maVaiTro, trangThai);
            redirect.addFlashAttribute("thongBao",
                    "Đã thêm tài khoản " + nd.getEmail() + " với vai trò "
                            + (nd.getVaiTro() == null ? "" : nd.getVaiTro().getTenVaiTro()));
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/nguoi-dung";
    }

    @PostMapping("/nguoi-dung/{id}/vai-tro")
    public String doiVaiTro(@PathVariable("id") Long id,
                            @RequestParam(value = "maVaiTro", required = false) String maVaiTro,
                            @RequestParam(value = "trangThai", required = false) TrangThaiNguoiDung trangThai,
                            RedirectAttributes redirect) {
        try {
            nguoiDungService.capNhatVaiTroVaTrangThai(id, maVaiTro, trangThai);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật quyền tài khoản");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/nguoi-dung";
    }

    @PostMapping("/nguoi-dung/{id}/mat-khau")
    public String datLaiMatKhau(@PathVariable("id") Long id,
                                @RequestParam("matKhauMoi") String matKhauMoi,
                                RedirectAttributes redirect) {
        try {
            nguoiDungService.datLaiMatKhau(id, matKhauMoi);
            redirect.addFlashAttribute("thongBao", "Đã đặt lại mật khẩu");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/nguoi-dung";
    }

    // -------------------------------------------------------------- tiện ích

    private NguoiDung nguoiDungHienTai(Authentication auth) {
        if (auth == null || auth.getName() == null) {
            return null;
        }
        return nguoiDungRepository.findByEmail(auth.getName()).orElse(null);
    }

    /** Danh sách bài viết có phân trang, dùng chung cho trang danh sách. */
    static PageRequest trangMacDinh(int trang) {
        return PageRequest.of(Math.max(trang - 1, 0), DONG_MOI_TRANG,
                Sort.by("ngayTao").descending());
    }
}
