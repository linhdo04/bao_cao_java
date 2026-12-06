package vn.olongtra.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.dto.DongGioHang;
import vn.olongtra.entity.BienTheSanPham;
import vn.olongtra.entity.ChiTietGioHang;
import vn.olongtra.entity.GioHang;
import vn.olongtra.entity.HinhAnhSanPham;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.repository.BienTheSanPhamRepository;
import vn.olongtra.repository.ChiTietGioHangRepository;
import vn.olongtra.repository.GioHangRepository;
import vn.olongtra.repository.HinhAnhSanPhamRepository;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

/**
 * Nghiệp vụ giỏ hàng.
 *
 * <p>Giỏ hàng gắn với tài khoản khi người dùng đã đăng nhập, hoặc với một mã
 * phiên khi còn là khách vãng lai. Ràng buộc “mỗi giỏ thuộc về đúng một trong
 * hai” không khai báo được bằng CHECK (xem ghi chú trong kịch bản DDL) nên được
 * bảo đảm ở lớp này.</p>
 */
@Service
public class GioHangService {

    private final GioHangRepository gioHangRepository;
    private final ChiTietGioHangRepository chiTietRepository;
    private final BienTheSanPhamRepository bienTheRepository;
    private final HinhAnhSanPhamRepository hinhAnhRepository;

    public GioHangService(GioHangRepository gioHangRepository,
                          ChiTietGioHangRepository chiTietRepository,
                          BienTheSanPhamRepository bienTheRepository,
                          HinhAnhSanPhamRepository hinhAnhRepository) {
        this.gioHangRepository = gioHangRepository;
        this.chiTietRepository = chiTietRepository;
        this.bienTheRepository = bienTheRepository;
        this.hinhAnhRepository = hinhAnhRepository;
    }

    /** Lấy giỏ của người dùng, tạo mới nếu chưa có. */
    @Transactional
    public GioHang layHoacTao(NguoiDung nguoiDung) {
        return gioHangRepository.findByNguoiDungId(nguoiDung.getId())
                .orElseGet(() -> {
                    GioHang gh = new GioHang();
                    gh.setNguoiDung(nguoiDung);
                    gh.setNgayTao(LocalDateTime.now());
                    gh.setNgayCapNhat(LocalDateTime.now());
                    return gioHangRepository.save(gh);
                });
    }

    /** Lấy giỏ của khách vãng lai theo mã phiên. */
    @Transactional
    public GioHang layHoacTaoTheoPhien(String maPhien) {
        return gioHangRepository.findByMaPhien(maPhien)
                .orElseGet(() -> {
                    GioHang gh = new GioHang();
                    gh.setMaPhien(maPhien);
                    gh.setNgayTao(LocalDateTime.now());
                    gh.setNgayCapNhat(LocalDateTime.now());
                    return gioHangRepository.save(gh);
                });
    }

    @Transactional(readOnly = true)
    public Optional<GioHang> theoNguoiDung(Long nguoiDungId) {
        return gioHangRepository.findByNguoiDungId(nguoiDungId);
    }

    /**
     * Giỏ của khách vãng lai theo mã phiên — chỉ đọc, KHÔNG tạo mới.
     *
     * <p>Khác với {@link #layHoacTaoTheoPhien(String)}: dùng khi chỉ cần đếm số
     * món để hiển thị, tránh việc mỗi lần tải trang lại sinh thêm một giỏ rỗng.</p>
     */
    @Transactional(readOnly = true)
    public Optional<GioHang> theoPhien(String maPhien) {
        if (maPhien == null || maPhien.isBlank()) {
            return Optional.empty();
        }
        return gioHangRepository.findByMaPhien(maPhien);
    }

    /**
     * Thêm một biến thể vào giỏ. Nếu biến thể đã có, cộng dồn số lượng nhưng
     * không vượt quá tồn kho hiện tại.
     *
     * @throws IllegalStateException khi số lượng yêu cầu vượt tồn kho
     */
    @Transactional
    public void themVaoGio(GioHang gioHang, Long bienTheId, int soLuong) {
        if (soLuong <= 0) {
            throw new IllegalArgumentException("Số lượng phải lớn hơn 0");
        }
        BienTheSanPham bienThe = bienTheRepository.findById(bienTheId)
                .orElseThrow(() -> new IllegalArgumentException("Không tìm thấy biến thể sản phẩm"));

        if (!Boolean.TRUE.equals(bienThe.getTrangThai())) {
            throw new IllegalStateException("Biến thể này đang ngừng kinh doanh");
        }

        int ton = bienThe.getSoLuongTon() == null ? 0 : bienThe.getSoLuongTon();
        Optional<ChiTietGioHang> daCo =
                chiTietRepository.findByGioHangIdAndBienTheId(gioHang.getId(), bienTheId);

        int soLuongMoi = daCo.map(ct -> ct.getSoLuong() + soLuong).orElse(soLuong);
        if (soLuongMoi > ton) {
            throw new IllegalStateException(String.format(
                    "Sản phẩm “%s” chỉ còn %d trong kho, không thể thêm %d",
                    bienThe.getTenBienThe(), ton, soLuongMoi));
        }

        ChiTietGioHang ct = daCo.orElseGet(() -> {
            ChiTietGioHang moi = new ChiTietGioHang();
            moi.setGioHang(gioHang);
            moi.setBienThe(bienThe);
            moi.setNgayThem(LocalDateTime.now());
            return moi;
        });
        ct.setSoLuong(soLuongMoi);
        ct.setDonGia(bienThe.getGiaKhuyenMai() != null
                && bienThe.getGiaKhuyenMai().compareTo(BigDecimal.ZERO) > 0
                ? bienThe.getGiaKhuyenMai() : bienThe.getGiaBan());
        chiTietRepository.save(ct);

        gioHang.setNgayCapNhat(LocalDateTime.now());
        gioHangRepository.save(gioHang);
    }

    /** Đổi số lượng một dòng; truyền 0 để xoá dòng đó. */
    @Transactional
    public void capNhatSoLuong(Long chiTietId, int soLuong) {
        ChiTietGioHang ct = chiTietRepository.findById(chiTietId)
                .orElseThrow(() -> new IllegalArgumentException("Dòng giỏ hàng không tồn tại"));
        if (soLuong <= 0) {
            chiTietRepository.delete(ct);
            return;
        }
        int ton = ct.getBienThe().getSoLuongTon() == null ? 0 : ct.getBienThe().getSoLuongTon();
        if (soLuong > ton) {
            throw new IllegalStateException("Số lượng vượt quá tồn kho (" + ton + ")");
        }
        ct.setSoLuong(soLuong);
        chiTietRepository.save(ct);
    }

    @Transactional
    public void xoaDong(Long chiTietId) {
        chiTietRepository.deleteById(chiTietId);
    }

    @Transactional
    public void xoaSach(Long gioHangId) {
        chiTietRepository.xoaTatCaTheoGioHang(gioHangId);
    }

    /** Đếm tổng số món trong giỏ để hiển thị trên biểu tượng giỏ hàng. */
    @Transactional(readOnly = true)
    public int demSoMon(Long gioHangId) {
        return chiTietRepository.findByGioHangIdOrderByIdAsc(gioHangId).stream()
                .mapToInt(ChiTietGioHang::getSoLuong).sum();
    }

    /**
     * Chuyển các dòng giỏ hàng thành DTO để hiển thị, kèm ảnh và tồn kho hiện
     * tại của từng biến thể.
     */
    @Transactional(readOnly = true)
    public List<DongGioHang> noiDungGio(Long gioHangId) {
        List<DongGioHang> ds = new ArrayList<>();
        if (gioHangId == null) {
            return ds;
        }
        for (ChiTietGioHang ct : chiTietRepository.findByGioHangIdOrderByIdAsc(gioHangId)) {
            BienTheSanPham bt = ct.getBienThe();
            String anh = hinhAnhRepository
                    .findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(bt.getSanPham().getId())
                    .stream().map(HinhAnhSanPham::getDuongDan).findFirst().orElse(null);

            ds.add(new DongGioHang(
                    ct.getId(),
                    bt.getId(),
                    bt.getMaSku(),
                    bt.getSanPham().getTenSanPham(),
                    bt.getTenBienThe(),
                    bt.getSanPham().getSlug(),
                    anh,
                    ct.getDonGia(),
                    ct.getSoLuong(),
                    bt.getSoLuongTon() == null ? 0 : bt.getSoLuongTon()));
        }
        return ds;
    }

    /** Tổng tiền hàng (chưa gồm phí vận chuyển và giảm giá). */
    public BigDecimal tongTienHang(List<DongGioHang> ds) {
        return ds.stream().map(DongGioHang::thanhTien)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }

    @Transactional
    public void ganGioChoNguoiDung(String maPhien, NguoiDung nguoiDung) {
        gioHangRepository.findByMaPhien(maPhien).ifPresent(ghPhien -> {
            Optional<GioHang> cuaNguoiDung = gioHangRepository.findByNguoiDungId(nguoiDung.getId());
            if (cuaNguoiDung.isEmpty()) {
                ghPhien.setNguoiDung(nguoiDung);
                ghPhien.setMaPhien(null);
                gioHangRepository.save(ghPhien);
            } else {
                // Gộp các dòng của giỏ phiên vào giỏ tài khoản rồi xoá giỏ phiên.
                GioHang dich = cuaNguoiDung.get();
                for (ChiTietGioHang ct : chiTietRepository.findByGioHangIdOrderByIdAsc(ghPhien.getId())) {
                    Optional<ChiTietGioHang> trung =
                            chiTietRepository.findByGioHangIdAndBienTheId(dich.getId(), ct.getBienThe().getId());
                    if (trung.isPresent()) {
                        ChiTietGioHang d = trung.get();
                        d.setSoLuong(d.getSoLuong() + ct.getSoLuong());
                        chiTietRepository.save(d);
                        chiTietRepository.delete(ct);
                    } else {
                        ct.setGioHang(dich);
                        chiTietRepository.save(ct);
                    }
                }
                gioHangRepository.delete(ghPhien);
            }
        });
    }
}
