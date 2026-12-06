package vn.olongtra.service;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.dto.TheSanPham;
import vn.olongtra.entity.BienTheSanPham;
import vn.olongtra.entity.DanhGia;
import vn.olongtra.entity.HinhAnhSanPham;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiDanhGia;
import vn.olongtra.entity.TrangThaiSanPham;
import vn.olongtra.repository.BienTheSanPhamRepository;
import vn.olongtra.repository.DanhGiaRepository;
import vn.olongtra.repository.HinhAnhSanPhamRepository;
import vn.olongtra.repository.SanPhamRepository;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

/**
 * Nghiệp vụ tra cứu và hiển thị sản phẩm.
 *
 * <p>Mọi phương thức trả dữ liệu ra ngoài đều được đánh dấu
 * {@code @Transactional(readOnly = true)} và chuyển entity sang bản ghi
 * {@link TheSanPham} ngay trong phạm vi giao dịch, nhờ đó tầng giao diện không
 * phải chạm vào quan hệ lười (đã tắt {@code open-in-view}).</p>
 */
@Service
public class SanPhamService {

    private final SanPhamRepository sanPhamRepository;
    private final BienTheSanPhamRepository bienTheRepository;
    private final HinhAnhSanPhamRepository hinhAnhRepository;
    private final DanhGiaRepository danhGiaRepository;

    public SanPhamService(SanPhamRepository sanPhamRepository,
                          BienTheSanPhamRepository bienTheRepository,
                          HinhAnhSanPhamRepository hinhAnhRepository,
                          DanhGiaRepository danhGiaRepository) {
        this.sanPhamRepository = sanPhamRepository;
        this.bienTheRepository = bienTheRepository;
        this.hinhAnhRepository = hinhAnhRepository;
        this.danhGiaRepository = danhGiaRepository;
    }

    // ------------------------------------------------------------ truy vấn

    @Transactional(readOnly = true)
    public Page<TheSanPham> danhSachDangBan(int trang, int kichThuoc, String sapXep) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc, sapXep(sapXep));
        return sanPhamRepository
                .findByTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham.DANG_BAN, pageable)
                .map(this::toThe);
    }

    @Transactional(readOnly = true)
    public Page<TheSanPham> theoDanhMuc(Integer danhMucId, int trang, int kichThuoc, String sapXep) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc, sapXep(sapXep));
        return sanPhamRepository
                .timTheoDanhMucVaCon(danhMucId, TrangThaiSanPham.DANG_BAN, pageable)
                .map(this::toThe);
    }

    @Transactional(readOnly = true)
    public Page<TheSanPham> theoThuongHieu(Integer thuongHieuId, int trang, int kichThuoc, String sapXep) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc, sapXep(sapXep));
        return sanPhamRepository
                .findByThuongHieuIdAndTrangThai(thuongHieuId, TrangThaiSanPham.DANG_BAN, pageable)
                .map(this::toThe);
    }

    /**
     * Tìm kiếm theo từ khoá.
     *
     * <p>Nếu từ khoá có từ hai ký tự trở lên, dùng chỉ mục FULLTEXT của MySQL
     * (cho kết quả xếp theo độ liên quan tốt hơn LIKE), ngược lại dùng LIKE để
     * tránh lỗi cú pháp của MATCH với chuỗi quá ngắn.</p>
     */
    @Transactional(readOnly = true)
    public Page<TheSanPham> timKiem(String tuKhoa, int trang, int kichThuoc) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc);
        String tk = tuKhoa == null ? "" : tuKhoa.trim();
        if (tk.length() < 2) {
            return Page.empty(pageable);
        }
        return sanPhamRepository.timKiemFullText(tk, pageable).map(this::toThe);
    }

    @Transactional(readOnly = true)
    public Page<TheSanPham> theoKhoangGia(BigDecimal tu, BigDecimal den, int trang, int kichThuoc) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc);
        return sanPhamRepository
                .findByTrangThaiAndGiaNiemYetBetween(TrangThaiSanPham.DANG_BAN, tu, den, pageable)
                .map(this::toThe);
    }

    @Transactional(readOnly = true)
    public List<TheSanPham> sanPhamNoiBat() {
        List<TheSanPham> ds = new ArrayList<>();
        for (SanPham sp : sanPhamRepository
                .findTop8ByNoiBatTrueAndTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham.DANG_BAN)) {
            ds.add(toThe(sp));
        }
        return ds;
    }

    @Transactional(readOnly = true)
    public List<TheSanPham> sanPhamXemNhieu() {
        List<TheSanPham> ds = new ArrayList<>();
        for (SanPham sp : sanPhamRepository
                .findTop4ByTrangThaiOrderByLuotXemDesc(TrangThaiSanPham.DANG_BAN)) {
            ds.add(toThe(sp));
        }
        return ds;
    }

    /** Cùng danh mục, trừ chính sản phẩm đang xem. */
    @Transactional(readOnly = true)
    public List<TheSanPham> sanPhamLienQuan(SanPham goc, int soLuong) {
        List<TheSanPham> ds = new ArrayList<>();
        if (goc.getDanhMuc() == null) {
            return ds;
        }
        Page<TheSanPham> page = sanPhamRepository
                .findByDanhMucIdAndTrangThai(goc.getDanhMuc().getId(), TrangThaiSanPham.DANG_BAN,
                        PageRequest.of(0, soLuong + 1))
                .map(this::toThe);
        for (TheSanPham t : page) {
            if (!t.id().equals(goc.getId())) {
                ds.add(t);
            }
            if (ds.size() >= soLuong) {
                break;
            }
        }
        return ds;
    }

    @Transactional(readOnly = true)
    public Optional<SanPham> theoSlug(String slug) {
        return sanPhamRepository.findBySlug(slug)
                .filter(sp -> sp.getTrangThai() == TrangThaiSanPham.DANG_BAN);
    }

    @Transactional(readOnly = true)
    public Optional<SanPham> theoId(Long id) {
        return sanPhamRepository.findById(id);
    }

    /** Danh sách biến thể còn kinh doanh của một sản phẩm. */
    @Transactional(readOnly = true)
    public List<BienTheSanPham> bienTheCuaSanPham(Long sanPhamId) {
        return bienTheRepository.findBySanPhamIdAndTrangThaiTrue(sanPhamId);
    }

    @Transactional(readOnly = true)
    public List<HinhAnhSanPham> hinhAnhCuaSanPham(Long sanPhamId) {
        return hinhAnhRepository.findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(sanPhamId);
    }

    @Transactional(readOnly = true)
    public Optional<BienTheSanPham> bienTheTheoId(Long id) {
        return bienTheRepository.findById(id);
    }

    @Transactional(readOnly = true)
    public List<DanhGia> danhGiaDaDuyet(Long sanPhamId) {
        return danhGiaRepository.findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(
                sanPhamId, TrangThaiDanhGia.DA_DUYET);
    }

    /** Tăng lượt xem — gọi từ trang chi tiết sản phẩm. */
    @Transactional
    public void tangLuotXem(Long sanPhamId) {
        sanPhamRepository.findById(sanPhamId).ifPresent(sp -> {
            int cu = sp.getLuotXem() == null ? 0 : sp.getLuotXem();
            sp.setLuotXem(cu + 1);
        });
    }

    /** Cập nhật lại điểm đánh giá trung bình sau khi có đánh giá mới được duyệt. */
    @Transactional
    public void capNhatDiemDanhGia(Long sanPhamId) {
        BigDecimal diem = danhGiaRepository.diemTrungBinh(sanPhamId, TrangThaiDanhGia.DA_DUYET);
        sanPhamRepository.findById(sanPhamId).ifPresent(sp ->
                sp.setDiemDanhGia(diem == null ? BigDecimal.ZERO
                        : diem.setScale(1, RoundingMode.HALF_UP)));
    }

    // ------------------------------------------------------- chuyển đổi DTO

    /** Chuyển entity sang bản ghi hiển thị, gom giá và tồn kho từ các biến thể. */
    public TheSanPham toThe(SanPham sp) {
        List<BienTheSanPham> bienThe = bienTheRepository
                .findBySanPhamIdAndTrangThaiTrue(sp.getId());

        BigDecimal giaThapNhat = null;
        BigDecimal giaKhuyenMai = null;
        int tongTon = 0;
        int phanTram = 0;

        for (BienTheSanPham bt : bienThe) {
            tongTon += bt.getSoLuongTon() == null ? 0 : bt.getSoLuongTon();
            if (giaThapNhat == null || bt.getGiaBan().compareTo(giaThapNhat) < 0) {
                giaThapNhat = bt.getGiaBan();
            }
            if (bt.getGiaKhuyenMai() != null
                    && bt.getGiaKhuyenMai().compareTo(BigDecimal.ZERO) > 0
                    && (giaKhuyenMai == null || bt.getGiaKhuyenMai().compareTo(giaKhuyenMai) < 0)) {
                giaKhuyenMai = bt.getGiaKhuyenMai();
            }
            phanTram = Math.max(phanTram, tinhPhanTram(bt.getGiaBan(), bt.getGiaKhuyenMai()));
        }

        String anh = hinhAnhRepository.findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(sp.getId())
                .stream().map(HinhAnhSanPham::getDuongDan).findFirst().orElse(null);

        int soDanhGia = danhGiaRepository.findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(
                sp.getId(), TrangThaiDanhGia.DA_DUYET).size();

        return new TheSanPham(
                sp.getId(),
                sp.getMaSanPham(),
                sp.getTenSanPham(),
                sp.getSlug(),
                sp.getMoTaNgan(),
                anh,
                sp.getGiaNiemYet(),
                giaThapNhat == null ? sp.getGiaNiemYet() : giaThapNhat,
                giaKhuyenMai,
                phanTram,
                tongTon,
                sp.getDiemDanhGia() == null ? 0d : sp.getDiemDanhGia().doubleValue(),
                soDanhGia,
                Boolean.TRUE.equals(sp.getNoiBat()),
                sp.getDanhMuc() == null ? "" : sp.getDanhMuc().getTenDanhMuc(),
                sp.getThuongHieu() == null ? "" : sp.getThuongHieu().getTenThuongHieu());
    }

    private int tinhPhanTram(BigDecimal gia, BigDecimal khuyenMai) {
        if (khuyenMai == null || gia == null || gia.compareTo(BigDecimal.ZERO) <= 0) {
            return 0;
        }
        if (khuyenMai.compareTo(gia) >= 0) {
            return 0;
        }
        return gia.subtract(khuyenMai)
                .multiply(BigDecimal.valueOf(100))
                .divide(gia, 0, RoundingMode.HALF_UP)
                .intValue();
    }

    private Sort sapXep(String kieu) {
        if (kieu == null) {
            return Sort.by(Sort.Direction.DESC, "ngayTao");
        }
        return switch (kieu) {
            case "gia-tang" -> Sort.by(Sort.Direction.ASC, "giaNiemYet");
            case "gia-giam" -> Sort.by(Sort.Direction.DESC, "giaNiemYet");
            case "ban-chay" -> Sort.by(Sort.Direction.DESC, "luotXem");
            case "danh-gia" -> Sort.by(Sort.Direction.DESC, "diemDanhGia");
            case "ten" -> Sort.by(Sort.Direction.ASC, "tenSanPham");
            default -> Sort.by(Sort.Direction.DESC, "ngayTao");
        };
    }
}
