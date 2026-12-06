package vn.olongtra.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Locale;
import java.util.Optional;

import vn.olongtra.dto.BaiVietForm;
import vn.olongtra.dto.SanPhamForm;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.BienTheSanPham;
import vn.olongtra.entity.DanhMuc;
import vn.olongtra.entity.DanhMucBaiViet;
import vn.olongtra.entity.HinhAnhSanPham;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.ThuongHieu;
import vn.olongtra.entity.TrangThaiBaiViet;
import vn.olongtra.entity.TrangThaiSanPham;
import vn.olongtra.repository.BaiVietRepository;
import vn.olongtra.repository.BienTheSanPhamRepository;
import vn.olongtra.repository.ChiTietDonHangRepository;
import vn.olongtra.repository.ChiTietPhieuNhapRepository;
import vn.olongtra.repository.DanhMucBaiVietRepository;
import vn.olongtra.repository.DanhMucRepository;
import vn.olongtra.repository.HinhAnhSanPhamRepository;
import vn.olongtra.repository.SanPhamRepository;
import vn.olongtra.repository.ThuongHieuRepository;
import vn.olongtra.util.SlugHelper;

/**
 * Nghiệp vụ thêm, sửa, xoá sản phẩm và bài viết trong khu quản trị.
 *
 * <p>Tách khỏi {@link SanPhamService} vì phần đọc phục vụ khách hàng và phần
 * ghi phục vụ quản trị có ràng buộc khác nhau. Mọi kiểm tra dữ liệu đầu vào
 * đều ném {@link IllegalArgumentException} với thông điệp tiếng Việt để
 * controller chuyển thẳng ra thông báo cho người dùng.</p>
 */
@Service
public class QuanTriNoiDungService {

    private static final String TIEN_TO_SAN_PHAM = "OL-";

    private final SanPhamRepository sanPhamRepository;
    private final BaiVietRepository baiVietRepository;
    private final BienTheSanPhamRepository bienTheRepository;
    private final HinhAnhSanPhamRepository hinhAnhRepository;
    private final DanhMucRepository danhMucRepository;
    private final ThuongHieuRepository thuongHieuRepository;
    private final DanhMucBaiVietRepository danhMucBaiVietRepository;
    private final ChiTietDonHangRepository chiTietDonHangRepository;
    private final ChiTietPhieuNhapRepository chiTietPhieuNhapRepository;
    private final LuuTruTepService luuTruTepService;

    public QuanTriNoiDungService(SanPhamRepository sanPhamRepository,
                                 BaiVietRepository baiVietRepository,
                                 BienTheSanPhamRepository bienTheRepository,
                                 HinhAnhSanPhamRepository hinhAnhRepository,
                                 DanhMucRepository danhMucRepository,
                                 ThuongHieuRepository thuongHieuRepository,
                                 DanhMucBaiVietRepository danhMucBaiVietRepository,
                                 ChiTietDonHangRepository chiTietDonHangRepository,
                                 ChiTietPhieuNhapRepository chiTietPhieuNhapRepository,
                                 LuuTruTepService luuTruTepService) {
        this.sanPhamRepository = sanPhamRepository;
        this.baiVietRepository = baiVietRepository;
        this.bienTheRepository = bienTheRepository;
        this.hinhAnhRepository = hinhAnhRepository;
        this.danhMucRepository = danhMucRepository;
        this.thuongHieuRepository = thuongHieuRepository;
        this.danhMucBaiVietRepository = danhMucBaiVietRepository;
        this.chiTietDonHangRepository = chiTietDonHangRepository;
        this.chiTietPhieuNhapRepository = chiTietPhieuNhapRepository;
        this.luuTruTepService = luuTruTepService;
    }

    // ------------------------------------------------------------ SẢN PHẨM

    /**
     * Sinh mã sản phẩm kế tiếp theo tiền tố {@code OL-}.
     *
     * <p>Đọc mã lớn nhất đang có rồi cộng một, dựa trên phần số sau tiền tố.
     * Nếu một mã bất kỳ không đúng định dạng thì bỏ qua để không vỡ.</p>
     */
    @Transactional(readOnly = true)
    public String maSanPhamKeTiep() {
        String lonNhat = sanPhamRepository.maLonNhatTheoTienTo(TIEN_TO_SAN_PHAM);
        int so = 0;
        if (lonNhat != null && lonNhat.length() > TIEN_TO_SAN_PHAM.length()) {
            try {
                so = Integer.parseInt(lonNhat.substring(TIEN_TO_SAN_PHAM.length()));
            } catch (NumberFormatException e) {
                so = 0;
            }
        }
        String ma;
        int thu = so + 1;
        do {
            ma = TIEN_TO_SAN_PHAM + String.format("%03d", thu);
            thu++;
        } while (sanPhamRepository.existsByMaSanPham(ma));
        return ma;
    }

    /**
     * Tạo sản phẩm mới từ biểu mẫu quản trị.
     *
     * @return bản ghi vừa tạo (đã có id) để controller chuyển sang trang sửa
     */
    @Transactional
    public SanPham taoSanPham(SanPhamForm form) {
        kiemTraSanPham(form, null);

        SanPham sp = new SanPham();
        apDungSanPham(sp, form, true);
        sp.setDiemDanhGia(BigDecimal.ZERO);
        sp.setLuotXem(0);
        sp.setNgayTao(LocalDateTime.now());
        sp.setNgayCapNhat(LocalDateTime.now());
        return sanPhamRepository.save(sp);
    }

    @Transactional
    public SanPham suaSanPham(Long id, SanPhamForm form) {
        SanPham sp = sanPhamRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy sản phẩm"));
        kiemTraSanPham(form, id);
        apDungSanPham(sp, form, false);
        sp.setNgayCapNhat(LocalDateTime.now());
        return sanPhamRepository.save(sp);
    }

    /** Kiểm tra dữ liệu đầu vào; {@code idHienTai} là null khi thêm mới. */
    private void kiemTraSanPham(SanPhamForm form, Long idHienTai) {
        if (form.getTenSanPham() == null || form.getTenSanPham().isBlank()) {
            throw new IllegalArgumentException("Chưa nhập tên sản phẩm");
        }
        String ten = form.getTenSanPham().trim();
        if (ten.length() > 200) {
            throw new IllegalArgumentException("Tên sản phẩm tối đa 200 ký tự");
        }
        if (form.getGiaNiemYet() == null) {
            throw new IllegalArgumentException("Chưa nhập giá niêm yết");
        }
        if (form.getGiaNiemYet().compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Giá niêm yết không được âm");
        }
        if (form.getDanhMucId() == null) {
            throw new IllegalArgumentException("Chưa chọn danh mục");
        }
        if (danhMucRepository.findById(form.getDanhMucId()).isEmpty()) {
            throw new IllegalArgumentException("Danh mục không tồn tại");
        }
        if (form.getThuongHieuId() == null) {
            throw new IllegalArgumentException("Chưa chọn thương hiệu");
        }
        if (thuongHieuRepository.findById(form.getThuongHieuId()).isEmpty()) {
            throw new IllegalArgumentException("Thương hiệu không tồn tại");
        }
        if (form.getMoTaNgan() != null && form.getMoTaNgan().length() > 500) {
            throw new IllegalArgumentException("Mô tả ngắn tối đa 500 ký tự");
        }
        if (form.getThanhPhan() != null && form.getThanhPhan().length() > 1000) {
            throw new IllegalArgumentException("Thành phần tối đa 1000 ký tự");
        }
        if (form.getHuongDanBaoQuan() != null && form.getHuongDanBaoQuan().length() > 500) {
            throw new IllegalArgumentException("Hướng dẫn bảo quản tối đa 500 ký tự");
        }
        String ma = form.getMaSanPham() == null ? "" : form.getMaSanPham().trim();
        if (!ma.isEmpty()) {
            if (ma.length() > 20) {
                throw new IllegalArgumentException("Mã sản phẩm tối đa 20 ký tự");
            }
            boolean trung = idHienTai == null
                    ? sanPhamRepository.existsByMaSanPham(ma)
                    : sanPhamRepository.existsByMaSanPhamAndIdNot(ma, idHienTai);
            if (trung) {
                throw new IllegalArgumentException("Mã sản phẩm " + ma + " đã được dùng");
            }
        }
    }

    /** Chép dữ liệu biểu mẫu vào entity; khi thêm mới thì tự sinh mã và slug. */
    private void apDungSanPham(SanPham sp, SanPhamForm form, boolean taoMoi) {
        String ma = form.getMaSanPham() == null ? "" : form.getMaSanPham().trim();
        if (ma.isEmpty()) {
            sp.setMaSanPham(taoMoi ? maSanPhamKeTiep() : sp.getMaSanPham());
        } else {
            sp.setMaSanPham(ma);
        }

        sp.setTenSanPham(cat(form.getTenSanPham(), 200));

        String slugNhap = form.getSlug() == null ? "" : form.getSlug().trim();
        if (!slugNhap.isEmpty()) {
            String slug = SlugHelper.taoSlug(slugNhap);
            if (!slug.equals(sp.getSlug()) && sanPhamRepository.existsBySlug(slug)) {
                slug = SlugHelper.taoSlugDuyNhat(slugNhap, sanPhamRepository::existsBySlug);
            }
            sp.setSlug(slug);
        } else if (taoMoi || sp.getSlug() == null) {
            sp.setSlug(SlugHelper.taoSlugDuyNhat(form.getTenSanPham(), sanPhamRepository::existsBySlug));
        }

        DanhMuc dm = danhMucRepository.findById(form.getDanhMucId())
                .orElseThrow(() -> new IllegalArgumentException("Danh mục không tồn tại"));
        ThuongHieu th = thuongHieuRepository.findById(form.getThuongHieuId())
                .orElseThrow(() -> new IllegalArgumentException("Thương hiệu không tồn tại"));
        sp.setDanhMuc(dm);
        sp.setThuongHieu(th);

        sp.setMoTaNgan(cat(form.getMoTaNgan(), 500));
        sp.setMoTaChiTiet(form.getMoTaChiTiet());
        sp.setThanhPhan(cat(form.getThanhPhan(), 1000));
        sp.setHuongVi(cat(form.getHuongVi(), 255));
        sp.setXuatXu(cat(form.getXuatXu(), 100));
        sp.setQuyCachDongGoi(cat(form.getQuyCachDongGoi(), 100));
        sp.setHuongDanBaoQuan(cat(form.getHuongDanBaoQuan(), 500));
        sp.setNhietDoPha(cat(form.getNhietDoPha(), 100));
        sp.setGiaNiemYet(form.getGiaNiemYet());
        sp.setNoiBat(form.isNoiBat());
        sp.setTrangThai(form.getTrangThai() == null ? TrangThaiSanPham.DANG_BAN : form.getTrangThai());
    }

    /**
     * Thêm một biến thể (SKU) cho sản phẩm.
     *
     * <p>Sản phẩm chưa có biến thể sẽ không bán được vì trang chi tiết khoá nút
     * "Thêm vào giỏ", nên luồng tạo sản phẩm tạo kèm biến thể đầu tiên.</p>
     */
    @Transactional
    public BienTheSanPham taoBienThe(Long sanPhamId, String tenBienThe, String quyCach,
                                     Integer khoiLuongGram, BigDecimal giaBan, BigDecimal giaKhuyenMai,
                                     Integer soLuongTon, Integer soLuongToiThieu) {
        SanPham sp = sanPhamRepository.findById(sanPhamId)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy sản phẩm"));

        if (giaBan == null) {
            throw new IllegalArgumentException("Chưa nhập giá bán của biến thể");
        }
        if (giaBan.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Giá bán phải lớn hơn 0");
        }
        if (giaKhuyenMai != null) {
            if (giaKhuyenMai.compareTo(BigDecimal.ZERO) <= 0) {
                throw new IllegalArgumentException("Giá khuyến mại phải lớn hơn 0");
            }
            if (giaKhuyenMai.compareTo(giaBan) >= 0) {
                throw new IllegalArgumentException("Giá khuyến mại phải nhỏ hơn giá bán");
            }
        }
        if (soLuongTon != null && soLuongTon < 0) {
            throw new IllegalArgumentException("Số lượng tồn không được âm");
        }

        BienTheSanPham bt = new BienTheSanPham();
        bt.setSanPham(sp);
        bt.setMaSku(maSkuKeTiep(sp));
        bt.setTenBienThe(tenBienThe == null || tenBienThe.isBlank()
                ? sp.getTenSanPham() : cat(tenBienThe, 150));
        bt.setQuyCach(cat(quyCach, 100));
        bt.setKhoiLuongGram(khoiLuongGram);
        bt.setGiaBan(giaBan);
        bt.setGiaKhuyenMai(giaKhuyenMai);
        bt.setSoLuongTon(soLuongTon == null ? 0 : soLuongTon);
        bt.setSoLuongToiThieu(soLuongToiThieu == null ? 5 : soLuongToiThieu);
        bt.setTrangThai(Boolean.TRUE);
        return bienTheRepository.save(bt);
    }

    /** Sinh SKU dạng {@code <mã sản phẩm>-<số thứ tự>} chưa dùng. */
    private String maSkuKeTiep(SanPham sp) {
        String goc = sp.getMaSanPham() == null ? "SP" : sp.getMaSanPham();
        int thu = bienTheRepository.findBySanPhamId(sp.getId()).size() + 1;
        String sku;
        do {
            sku = goc + "-" + thu;
            thu++;
        } while (bienTheRepository.findByMaSku(sku).isPresent());
        return sku;
    }

    /** Xoá một biến thể; chặn nếu biến thể đã phát sinh đơn hàng hoặc phiếu nhập. */
    @Transactional
    public void xoaBienThe(Long bienTheId) {
        BienTheSanPham bt = bienTheRepository.findById(bienTheId)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy biến thể"));
        if (!chiTietDonHangRepository.findByBienTheId(bienTheId).isEmpty()) {
            throw new IllegalArgumentException("Biến thể đã phát sinh đơn hàng nên không xoá được. "
                    + "Hãy đặt số lượng tồn về 0.");
        }
        if (!chiTietPhieuNhapRepository.findByBienTheId(bienTheId).isEmpty()) {
            throw new IllegalArgumentException("Biến thể đã có phiếu nhập kho nên không xoá được. "
                    + "Hãy đặt số lượng tồn về 0.");
        }
        bienTheRepository.delete(bt);
    }

    /**
     * Xoá sản phẩm cùng toàn bộ dữ liệu phụ thuộc.
     *
     * <p>CSDL đặt khoá ngoại {@code RESTRICT} từ {@code chi_tiet_don_hang} và
     * {@code chi_tiet_phieu_nhap} sang biến thể, nên sản phẩm đã từng bán hoặc
     * từng nhập kho không thể xoá mà phải chuyển sang trạng thái ngừng bán —
     * làm vậy mới giữ được lịch sử đơn hàng. Với sản phẩm chưa phát sinh giao
     * dịch, xoá luôn biến thể, ảnh và đánh giá (hai bảng sau có CASCADE nhưng
     * xoá tường minh để dọn được cả phần ảnh trên đĩa).</p>
     */
    @Transactional
    public void xoaSanPham(Long id) {
        SanPham sp = sanPhamRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy sản phẩm"));

        List<BienTheSanPham> bienThe = bienTheRepository.findBySanPhamId(id);
        for (BienTheSanPham bt : bienThe) {
            if (!chiTietDonHangRepository.findByBienTheId(bt.getId()).isEmpty()) {
                throw new IllegalArgumentException("Sản phẩm đã phát sinh đơn hàng nên không xoá được. "
                        + "Hãy chuyển sang trạng thái Ngừng bán.");
            }
            if (!chiTietPhieuNhapRepository.findByBienTheId(bt.getId()).isEmpty()) {
                throw new IllegalArgumentException("Sản phẩm đã có phiếu nhập kho nên không xoá được. "
                        + "Hãy chuyển sang trạng thái Ngừng bán.");
            }
        }

        for (HinhAnhSanPham anh : hinhAnhRepository.findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(id)) {
            luuTruTepService.xoa(anh.getDuongDan());
        }
        sanPhamRepository.delete(sp);
    }

    // ------------------------------------------------------------- BÀI VIẾT

    @Transactional
    public BaiViet taoBaiViet(BaiVietForm form, NguoiDung tacGia, TrangThaiBaiViet trangThai) {
        kiemTraBaiViet(form);
        BaiViet bv = new BaiViet();
        apDungBaiViet(bv, form, true);
        bv.setTacGia(tacGia);
        bv.setLuotXem(0);
        bv.setNgayTao(LocalDateTime.now());
        apDungTrangThai(bv, trangThai);
        return baiVietRepository.save(bv);
    }

    @Transactional
    public BaiViet suaBaiViet(Long id, BaiVietForm form, TrangThaiBaiViet trangThai) {
        BaiViet bv = baiVietRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy bài viết"));
        kiemTraBaiViet(form);
        apDungBaiViet(bv, form, false);
        apDungTrangThai(bv, trangThai);
        return baiVietRepository.save(bv);
    }

    private void kiemTraBaiViet(BaiVietForm form) {
        if (form.getTieuDe() == null || form.getTieuDe().isBlank()) {
            throw new IllegalArgumentException("Chưa nhập tiêu đề bài viết");
        }
        if (form.getTieuDe().trim().length() > 250) {
            throw new IllegalArgumentException("Tiêu đề tối đa 250 ký tự");
        }
        if (form.getTomTat() != null && form.getTomTat().length() > 500) {
            throw new IllegalArgumentException("Tóm tắt tối đa 500 ký tự");
        }
    }

    private void apDungBaiViet(BaiViet bv, BaiVietForm form, boolean taoMoi) {
        bv.setTieuDe(cat(form.getTieuDe(), 250));

        String slugNhap = form.getSlug() == null ? "" : form.getSlug().trim();
        if (!slugNhap.isEmpty()) {
            String slug = SlugHelper.taoSlug(slugNhap);
            if (!slug.equals(bv.getSlug()) && baiVietRepository.existsBySlug(slug)) {
                slug = SlugHelper.taoSlugDuyNhat(slugNhap, baiVietRepository::existsBySlug);
            }
            bv.setSlug(slug);
        } else if (taoMoi || bv.getSlug() == null) {
            bv.setSlug(SlugHelper.taoSlugDuyNhat(form.getTieuDe(), baiVietRepository::existsBySlug));
        }

        bv.setTomTat(cat(form.getTomTat(), 500));
        bv.setNoiDung(form.getNoiDung());
        bv.setAnhDaiDien(form.getAnhDaiDien() == null || form.getAnhDaiDien().isBlank()
                ? null : form.getAnhDaiDien().trim());

        if (form.getDanhMucBaiVietId() == null) {
            bv.setDanhMucBaiViet(null);
        } else {
            DanhMucBaiViet dm = danhMucBaiVietRepository.findById(form.getDanhMucBaiVietId())
                    .orElseThrow(() -> new IllegalArgumentException("Danh mục bài viết không tồn tại"));
            bv.setDanhMucBaiViet(dm);
        }
    }

    /** Đặt trạng thái và mốc ngày đăng tương ứng. */
    private void apDungTrangThai(BaiViet bv, TrangThaiBaiViet trangThai) {
        TrangThaiBaiViet moi = trangThai == null ? TrangThaiBaiViet.NHAP : trangThai;
        bv.setTrangThai(moi);
        if (moi == TrangThaiBaiViet.DA_DANG) {
            if (bv.getNgayDang() == null) {
                bv.setNgayDang(LocalDateTime.now());
            }
        } else {
            bv.setNgayDang(null);
        }
    }

    @Transactional
    public void xoaBaiViet(Long id) {
        BaiViet bv = baiVietRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy bài viết"));
        baiVietRepository.delete(bv);
    }

    // -------------------------------------------------------------- tiện ích

    @Transactional(readOnly = true)
    public Optional<BaiViet> baiVietTheoId(Long id) {
        return baiVietRepository.findById(id);
    }

    @Transactional(readOnly = true)
    public List<DanhMuc> dsDanhMuc() {
        return danhMucRepository.findAllByOrderByThuTuAsc();
    }

    @Transactional(readOnly = true)
    public List<ThuongHieu> dsThuongHieu() {
        return thuongHieuRepository.findByTrangThaiTrueOrderByIdAsc();
    }

    @Transactional(readOnly = true)
    public List<DanhMucBaiViet> dsDanhMucBaiViet() {
        return danhMucBaiVietRepository.findByTrangThaiTrueOrderByThuTuAsc();
    }

    /** Cắt bớt chuỗi theo độ dài cột, trả null khi rỗng để CSDL lưu NULL. */
    private static String cat(String s, int doDai) {
        if (s == null) {
            return null;
        }
        String tam = s.trim();
        if (tam.isEmpty()) {
            return null;
        }
        return tam.length() > doDai ? tam.substring(0, doDai) : tam;
    }

    /** Chuẩn hoá email để so trùng không phân biệt hoa thường. */
    static String chuanHoaEmail(String email) {
        return email == null ? "" : email.trim().toLowerCase(Locale.ROOT);
    }
}
