package vn.olongtra.controller;

import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.AnhGiaoDien;
import vn.olongtra.entity.HinhAnhSanPham;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.ThuongHieu;
import vn.olongtra.repository.BaiVietRepository;
import vn.olongtra.repository.HinhAnhSanPhamRepository;
import vn.olongtra.repository.NguoiDungRepository;
import vn.olongtra.repository.SanPhamRepository;
import vn.olongtra.repository.ThuongHieuRepository;
import vn.olongtra.service.AnhGiaoDienService;
import vn.olongtra.service.LuuTruTepService;

import java.util.List;
import java.util.Locale;

/**
 * Khu vực quản trị ảnh: ảnh sản phẩm, ảnh đại diện bài viết, logo thương hiệu
 * và ảnh người dùng.
 *
 * <p>Mọi thao tác ghi ảnh đi qua {@link LuuTruTepService} để dùng chung một chỗ
 * kiểm tra định dạng; controller chỉ lo phần gắn đường dẫn vào bản ghi.</p>
 */
@Controller
@RequestMapping("/quan-tri/hinh-anh")
public class QuanTriAnhController {

    /** Số bản ghi mỗi nhóm hiển thị trên một trang quản lý ảnh. */
    private static final int SO_DONG = 12;

    private final LuuTruTepService luuTruTepService;
    private final AnhGiaoDienService anhGiaoDienService;
    private final SanPhamRepository sanPhamRepository;
    private final HinhAnhSanPhamRepository hinhAnhSanPhamRepository;
    private final BaiVietRepository baiVietRepository;
    private final ThuongHieuRepository thuongHieuRepository;
    private final NguoiDungRepository nguoiDungRepository;

    public QuanTriAnhController(LuuTruTepService luuTruTepService,
                                AnhGiaoDienService anhGiaoDienService,
                                SanPhamRepository sanPhamRepository,
                                HinhAnhSanPhamRepository hinhAnhSanPhamRepository,
                                BaiVietRepository baiVietRepository,
                                ThuongHieuRepository thuongHieuRepository,
                                NguoiDungRepository nguoiDungRepository) {
        this.luuTruTepService = luuTruTepService;
        this.anhGiaoDienService = anhGiaoDienService;
        this.sanPhamRepository = sanPhamRepository;
        this.hinhAnhSanPhamRepository = hinhAnhSanPhamRepository;
        this.baiVietRepository = baiVietRepository;
        this.thuongHieuRepository = thuongHieuRepository;
        this.nguoiDungRepository = nguoiDungRepository;
    }

    // ------------------------------------------------------ TRANG QUẢN LÝ ẢNH

    @GetMapping
    public String hinhAnh(@RequestParam(value = "q", required = false) String tuKhoa,
                          @RequestParam(value = "nhom", required = false, defaultValue = "san-pham") String nhom,
                          Model model) {
        String khoa = tuKhoa == null ? "" : tuKhoa.trim().toLowerCase(Locale.ROOT);
        var moiTrang = PageRequest.of(0, SO_DONG, Sort.by("id").descending());

        List<SanPham> dsSanPham = sanPhamRepository.findAll(moiTrang).getContent().stream()
                .filter(sp -> khoa.isEmpty()
                        || (sp.getTenSanPham() != null && sp.getTenSanPham().toLowerCase(Locale.ROOT).contains(khoa))
                        || (sp.getMaSanPham() != null && sp.getMaSanPham().toLowerCase(Locale.ROOT).contains(khoa)))
                .toList();
        List<BaiViet> dsBaiViet = baiVietRepository
                .findAll(PageRequest.of(0, SO_DONG, Sort.by("id").descending())).getContent().stream()
                .filter(bv -> khoa.isEmpty()
                        || (bv.getTieuDe() != null && bv.getTieuDe().toLowerCase(Locale.ROOT).contains(khoa)))
                .toList();
        List<ThuongHieu> dsThuongHieu = thuongHieuRepository.findAll().stream()
                .filter(th -> khoa.isEmpty()
                        || (th.getTenThuongHieu() != null
                            && th.getTenThuongHieu().toLowerCase(Locale.ROOT).contains(khoa)))
                .toList();
        List<NguoiDung> dsNguoiDung = nguoiDungRepository
                .findAll(PageRequest.of(0, SO_DONG, Sort.by("id").ascending())).getContent().stream()
                .filter(nd -> khoa.isEmpty()
                        || (nd.getHoTen() != null && nd.getHoTen().toLowerCase(Locale.ROOT).contains(khoa)))
                .toList();

        model.addAttribute("maQT", "hinh-anh");
        model.addAttribute("nhomChon", nhom);
        model.addAttribute("tuKhoa", tuKhoa);
        model.addAttribute("dsSanPham", dsSanPham);
        model.addAttribute("dsBaiViet", dsBaiViet);
        model.addAttribute("dsThuongHieu", dsThuongHieu);
        model.addAttribute("dsNguoiDung", dsNguoiDung);
        model.addAttribute("soThuongHieu", dsThuongHieu.size());
        model.addAttribute("soSanPhamAnh", dsSanPham.stream()
                .mapToInt(sp -> sp.getHinhAnhList() == null ? 0 : sp.getHinhAnhList().size()).sum());
        model.addAttribute("dsAnhGiaoDien", locAnhGiaoDien(khoa));
        return "quan-tri/hinh-anh";
    }

    /** Ảnh giao diện lọc theo mã hoặc nhãn, đã bỏ dấu để gõ "gioi thieu" vẫn khớp. */
    private List<AnhGiaoDienService.AnhHienThi> locAnhGiaoDien(String khoa) {
        List<AnhGiaoDienService.AnhHienThi> ds = anhGiaoDienService.tatCa();
        if (khoa.isEmpty()) {
            return ds;
        }
        String khongDau = java.text.Normalizer.normalize(khoa, java.text.Normalizer.Form.NFD)
                .replaceAll("\\p{InCombiningDiacriticalMarks}+", "")
                .replace('-', ' ')
                .replaceAll("\\s+", " ");
        return ds.stream().filter(a -> a.getKhoaTim().contains(khongDau)).toList();
    }

    // ------------------------------------------------------ ẢNH SẢN PHẨM

    @PostMapping("/san-pham/{id}")
    public String taiAnhSanPham(@PathVariable("id") Long id,
                                @RequestParam("tep") MultipartFile[] dsTep,
                                @RequestParam(value = "altText", required = false) String altText,
                                @RequestParam(value = "datLamAnhChinh", required = false) String datLamAnhChinh,
                                RedirectAttributes redirect) {
        SanPham sp = sanPhamRepository.findById(id).orElse(null);
        if (sp == null) {
            redirect.addFlashAttribute("loi", "Không tìm thấy sản phẩm");
            return "redirect:/quan-tri/hinh-anh";
        }
        int soAnh = 0;
        try {
            for (MultipartFile tep : dsTep) {
                if (tep == null || tep.isEmpty()) {
                    continue;
                }
                String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.SAN_PHAM);
                HinhAnhSanPham ha = new HinhAnhSanPham();
                ha.setSanPham(sp);
                ha.setDuongDan(duongDan);
                ha.setAltText(altText == null || altText.isBlank() ? sp.getTenSanPham() : altText.trim());
                ha.setThuTu(hinhAnhSanPhamRepository
                        .findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(id).size() + 1);
                boolean chuaCoAnhChinh = hinhAnhSanPhamRepository
                        .findFirstBySanPhamIdAndLaAnhChinhTrue(id).isEmpty();
                ha.setLaAnhChinh(chuaCoAnhChinh || "true".equals(datLamAnhChinh));
                if (ha.getLaAnhChinh()) {
                    boAnhChinh(id);
                }
                hinhAnhSanPhamRepository.save(ha);
                soAnh++;
            }
            if (soAnh == 0) {
                redirect.addFlashAttribute("loi", "Chưa chọn tệp ảnh nào");
            } else {
                redirect.addFlashAttribute("thongBao",
                        "Đã tải lên " + soAnh + " ảnh cho " + sp.getTenSanPham());
            }
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=san-pham";
    }

    @PostMapping("/san-pham/{sanPhamId}/xoa/{anhId}")
    public String xoaAnhSanPham(@PathVariable("sanPhamId") Long sanPhamId,
                                @PathVariable("anhId") Long anhId,
                                RedirectAttributes redirect) {
        hinhAnhSanPhamRepository.findById(anhId).ifPresent(ha -> {
            boolean laChinh = Boolean.TRUE.equals(ha.getLaAnhChinh());
            String duongDan = ha.getDuongDan();
            hinhAnhSanPhamRepository.delete(ha);
            luuTruTepService.xoa(duongDan);
            // Nếu vừa xoá ảnh chính thì đôn ảnh kế tiếp lên thay thế.
            if (laChinh) {
                hinhAnhSanPhamRepository.findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(sanPhamId)
                        .stream().findFirst().ifPresent(ke -> {
                            ke.setLaAnhChinh(true);
                            hinhAnhSanPhamRepository.save(ke);
                        });
            }
            redirect.addFlashAttribute("thongBao", "Đã xoá ảnh");
        });
        return "redirect:/quan-tri/hinh-anh?nhom=san-pham";
    }

    @PostMapping("/san-pham/{sanPhamId}/anh-chinh/{anhId}")
    public String datAnhChinh(@PathVariable("sanPhamId") Long sanPhamId,
                              @PathVariable("anhId") Long anhId,
                              RedirectAttributes redirect) {
        hinhAnhSanPhamRepository.findById(anhId).ifPresent(ha -> {
            boAnhChinh(sanPhamId);
            ha.setLaAnhChinh(true);
            hinhAnhSanPhamRepository.save(ha);
            redirect.addFlashAttribute("thongBao", "Đã đặt làm ảnh chính");
        });
        return "redirect:/quan-tri/hinh-anh?nhom=san-pham";
    }

    private void boAnhChinh(Long sanPhamId) {
        for (HinhAnhSanPham cu : hinhAnhSanPhamRepository
                .findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(sanPhamId)) {
            if (Boolean.TRUE.equals(cu.getLaAnhChinh())) {
                cu.setLaAnhChinh(false);
                hinhAnhSanPhamRepository.save(cu);
            }
        }
    }


    // ------------------------------------------------------ ẢNH ĐẠI DIỆN BÀI VIẾT

    @PostMapping("/bai-viet/{id}")
    public String taiAnhBaiViet(@PathVariable("id") Long id,
                                @RequestParam("tep") MultipartFile tep,
                                RedirectAttributes redirect) {
        BaiViet bv = baiVietRepository.findById(id).orElse(null);
        if (bv == null) {
            redirect.addFlashAttribute("loi", "Không tìm thấy bài viết");
            return "redirect:/quan-tri/hinh-anh?nhom=bai-viet";
        }
        try {
            String cu = bv.getAnhDaiDien();
            String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.BAI_VIET);
            bv.setAnhDaiDien(duongDan);
            baiVietRepository.save(bv);
            luuTruTepService.xoa(cu);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật ảnh đại diện bài viết");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=bai-viet";
    }

    @PostMapping("/bai-viet/{id}/go-anh")
    public String goAnhBaiViet(@PathVariable("id") Long id, RedirectAttributes redirect) {
        baiVietRepository.findById(id).ifPresent(bv -> {
            luuTruTepService.xoa(bv.getAnhDaiDien());
            bv.setAnhDaiDien(null);
            baiVietRepository.save(bv);
            redirect.addFlashAttribute("thongBao", "Đã gỡ ảnh đại diện bài viết");
        });
        return "redirect:/quan-tri/hinh-anh?nhom=bai-viet";
    }

    // ------------------------------------------------------ LOGO THƯƠNG HIỆU

    @PostMapping("/thuong-hieu/{id}")
    public String taiLogoThuongHieu(@PathVariable("id") Integer id,
                                    @RequestParam("tep") MultipartFile tep,
                                    RedirectAttributes redirect) {
        ThuongHieu th = thuongHieuRepository.findById(id).orElse(null);
        if (th == null) {
            redirect.addFlashAttribute("loi", "Không tìm thấy thương hiệu");
            return "redirect:/quan-tri/hinh-anh?nhom=thuong-hieu";
        }
        try {
            String cu = th.getLogoUrl();
            String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.THUONG_HIEU);
            th.setLogoUrl(duongDan);
            thuongHieuRepository.save(th);
            luuTruTepService.xoa(cu);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật logo " + th.getTenThuongHieu());
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=thuong-hieu";
    }

    // ------------------------------------------------------ ẢNH NGƯỜI DÙNG

    @PostMapping("/nguoi-dung/{id}")
    public String taiAnhNguoiDung(@PathVariable("id") Long id,
                                  @RequestParam("tep") MultipartFile tep,
                                  RedirectAttributes redirect) {
        NguoiDung nd = nguoiDungRepository.findById(id).orElse(null);
        if (nd == null) {
            redirect.addFlashAttribute("loi", "Không tìm thấy người dùng");
            return "redirect:/quan-tri/hinh-anh?nhom=nguoi-dung";
        }
        try {
            String cu = nd.getAnhDaiDien();
            String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.NGUOI_DUNG);
            nd.setAnhDaiDien(duongDan);
            nguoiDungRepository.save(nd);
            luuTruTepService.xoa(cu);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật ảnh cho " + nd.getHoTen());
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=nguoi-dung";
    }

    // ------------------------------------------------------ ẢNH GIAO DIỆN

    @PostMapping("/giao-dien/{maViTri}")
    public String taiAnhGiaoDien(@PathVariable("maViTri") String maViTri,
                                 @RequestParam("tep") MultipartFile tep,
                                 @RequestParam(value = "altText", required = false) String altText,
                                 RedirectAttributes redirect) {
        if (anhGiaoDienService.macDinhCua(maViTri) == null) {
            redirect.addFlashAttribute("loi", "Không tìm thấy vị trí ảnh");
            return "redirect:/quan-tri/hinh-anh?nhom=giao-dien";
        }
        try {
            AnhGiaoDien ban = anhGiaoDienService.layHoacTao(maViTri);
            String cu = ban.getDuongDan();
            String duongDan = luuTruTepService.luu(tep, LuuTruTepService.LoaiAnh.GIAO_DIEN);
            ban.setDuongDan(duongDan);
            if (altText != null && !altText.isBlank()) {
                String moTa = altText.trim();
                ban.setAltText(moTa.length() > 200 ? moTa.substring(0, 200) : moTa);
            }
            anhGiaoDienService.luu(ban);
            luuTruTepService.xoa(cu);
            redirect.addFlashAttribute("thongBao", "Đã cập nhật " + ban.getTenViTri());
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=giao-dien";
    }

    @PostMapping("/giao-dien/{maViTri}/go-anh")
    public String goAnhGiaoDien(@PathVariable("maViTri") String maViTri,
                                RedirectAttributes redirect) {
        try {
            AnhGiaoDien ban = anhGiaoDienService.layHoacTao(maViTri);
            String cu = ban.getDuongDan();
            ban.setDuongDan(null);
            anhGiaoDienService.luu(ban);
            luuTruTepService.xoa(cu);
            redirect.addFlashAttribute("thongBao",
                    "Đã gỡ ảnh, vị trí này trở về ảnh mặc định");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=giao-dien";
    }

    @PostMapping("/giao-dien/{maViTri}/mo-ta")
    public String suaMoTaGiaoDien(@PathVariable("maViTri") String maViTri,
                                  @RequestParam(value = "altText", required = false) String altText,
                                  RedirectAttributes redirect) {
        try {
            AnhGiaoDien ban = anhGiaoDienService.layHoacTao(maViTri);
            String moTa = altText == null ? "" : altText.trim();
            if (moTa.length() > 200) {
                moTa = moTa.substring(0, 200);
            }
            ban.setAltText(moTa.isEmpty() ? null : moTa);
            anhGiaoDienService.luu(ban);
            redirect.addFlashAttribute("thongBao", "Đã lưu mô tả ảnh");
        } catch (IllegalArgumentException | IllegalStateException e) {
            redirect.addFlashAttribute("loi", e.getMessage());
        }
        return "redirect:/quan-tri/hinh-anh?nhom=giao-dien";
    }
}
