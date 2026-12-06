package vn.olongtra.service;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.BienTheSanPham;
import vn.olongtra.entity.BienTheSanPhamNghiepVu;
import vn.olongtra.entity.ChiTietDonHang;
import vn.olongtra.entity.ChiTietGioHang;
import vn.olongtra.entity.DonHang;
import vn.olongtra.entity.DonHangNghiepVu;
import vn.olongtra.entity.GioHang;
import vn.olongtra.entity.LichSuTrangThaiDonHang;
import vn.olongtra.entity.MaGiamGia;
import vn.olongtra.entity.MaGiamGiaTinhToan;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.PhuongThucThanhToan;
import vn.olongtra.entity.TrangThaiDonHang;
import vn.olongtra.entity.TrangThaiThanhToan;
import vn.olongtra.repository.BienTheSanPhamRepository;
import vn.olongtra.repository.ChiTietDonHangRepository;
import vn.olongtra.repository.DonHangRepository;
import vn.olongtra.repository.GioHangRepository;
import vn.olongtra.repository.LichSuTrangThaiDonHangRepository;
import vn.olongtra.repository.MaGiamGiaRepository;
import vn.olongtra.repository.NguoiDungRepository;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.Optional;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Nghiệp vụ đặt hàng — nơi tập trung các quy tắc mà CSDL không tự bảo đảm được.
 *
 * <p>Lớp này minh hoạ ranh giới trách nhiệm giữa ba tầng: những gì CSDL có thể
 * kiểm tra bằng ràng buộc (khoá ngoại, CHECK, UNIQUE) thì giao cho CSDL; những
 * gì cần đọc - quyết định - ghi trong cùng một giao dịch thì đặt ở đây. Ví dụ
 * ràng buộc “không bán quá tồn kho” phải đọc tồn kho rồi mới quyết định nên
 * không thể là CHECK; còn “tổng thanh toán phải khớp công thức” thì đã có
 * CHECK lo, lớp này chỉ cần tính đúng.</p>
 */
@Service
public class DonHangService {

    /** Đơn từ mức này trở lên được miễn phí vận chuyển. */
    public static final BigDecimal NGUONG_MIEN_PHI = new BigDecimal("500000");

    /** Phí vận chuyển cố định khi chưa đạt ngưỡng miễn phí. */
    public static final BigDecimal PHI_CO_DINH = new BigDecimal("30000");

    private final DonHangRepository donHangRepository;
    private final GioHangRepository gioHangRepository;
    private final BienTheSanPhamRepository bienTheRepository;
    private final MaGiamGiaRepository maGiamGiaRepository;
    private final NguoiDungRepository nguoiDungRepository;
    private final ChiTietDonHangRepository chiTietDonHangRepository;
    private final LichSuTrangThaiDonHangRepository lichSuRepository;

    public DonHangService(DonHangRepository donHangRepository,
                          GioHangRepository gioHangRepository,
                          BienTheSanPhamRepository bienTheRepository,
                          MaGiamGiaRepository maGiamGiaRepository,
                          NguoiDungRepository nguoiDungRepository,
                          ChiTietDonHangRepository chiTietDonHangRepository,
                          LichSuTrangThaiDonHangRepository lichSuRepository) {
        this.donHangRepository = donHangRepository;
        this.gioHangRepository = gioHangRepository;
        this.bienTheRepository = bienTheRepository;
        this.maGiamGiaRepository = maGiamGiaRepository;
        this.nguoiDungRepository = nguoiDungRepository;
        this.chiTietDonHangRepository = chiTietDonHangRepository;
        this.lichSuRepository = lichSuRepository;
    }

    /**
     * Tạo đơn hàng từ giỏ hàng.
     *
     * <p>Toàn bộ thao tác nằm trong một giao dịch: nếu bất kỳ bước nào thất bại
     * (hết hàng, mã giảm giá không hợp lệ, ghi CSDL lỗi) thì mọi thay đổi đều
     * được hoàn nguyên, không để lại đơn hàng dở dang hay tồn kho bị trừ oan.</p>
     */
    @Transactional
    public DonHang taoDonHang(Long gioHangId, Long nguoiDungId, String tenNguoiNhan,
                              String soDienThoaiNhan, String diaChiGiao,
                              String maGiamGiaStr, PhuongThucThanhToan phuongThuc,
                              String ghiChu) {

        GioHang gioHang = gioHangRepository.findById(gioHangId)
                .orElseThrow(() -> new IllegalArgumentException("Giỏ hàng không tồn tại"));

        List<ChiTietGioHang> dongGio = gioHang.getChiTiet();
        if (dongGio == null || dongGio.isEmpty()) {
            throw new IllegalStateException("Giỏ hàng đang trống, không thể đặt hàng");
        }

        DonHang donHang = new DonHang();
        donHang.setMaDonHang(sinhMaDonHangDuyNhat());
        donHang.setNguoiDung(gioHang.getNguoiDung() != null
                ? gioHang.getNguoiDung()
                : nguoiDungRepository.getReferenceById(nguoiDungId));
        donHang.setTenNguoiNhan(tenNguoiNhan.trim());
        donHang.setSoDienThoaiNhan(soDienThoaiNhan.trim());
        donHang.setDiaChiGiao(diaChiGiao.trim());
        donHang.setPhuongThucThanhToan(phuongThuc == null
                ? PhuongThucThanhToan.COD : phuongThuc);
        donHang.setTrangThaiThanhToan(TrangThaiThanhToan.CHUA_THANH_TOAN);
        donHang.setGhiChu(ghiChu);
        donHang.setNgayDat(LocalDateTime.now());
        donHang.setNgayCapNhat(LocalDateTime.now());

        // 1. Chuyển từng dòng giỏ hàng thành dòng chi tiết, đồng thời giữ chỗ
        //    hàng trong kho. Giá được "chụp" lại tại thời điểm đặt.
        for (ChiTietGioHang ct : dongGio) {
            BienTheSanPham bienThe = bienTheRepository.findById(ct.getBienThe().getId())
                    .orElseThrow(() -> new IllegalStateException("Biến thể không tồn tại"));

            int ton = bienThe.getSoLuongTon() == null ? 0 : bienThe.getSoLuongTon();
            if (ton < ct.getSoLuong()) {
                throw new IllegalStateException(String.format(
                        "Sản phẩm “%s” chỉ còn %d trong kho", bienThe.getTenBienThe(), ton));
            }
            bienThe.setSoLuongTon(ton - ct.getSoLuong());
            bienTheRepository.save(bienThe);

            ChiTietDonHang dong = new ChiTietDonHang();
            dong.setBienThe(bienThe);
            dong.setTenSanPham(bienThe.getSanPham().getTenSanPham());
            dong.setTenBienThe(bienThe.getTenBienThe());
            dong.setMaSku(bienThe.getMaSku());
            dong.setSoLuong(ct.getSoLuong());
            dong.setDonGia(BienTheSanPhamNghiepVu.giaHienHanh(bienThe));
            DonHangNghiepVu.themChiTiet(donHang, dong);
        }

        BigDecimal tamTinh = donHang.getChiTiet().stream()
                .map(ChiTietDonHang::getThanhTien)
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        // 2. Áp dụng mã giảm giá nếu khách nhập.
        if (maGiamGiaStr != null && !maGiamGiaStr.isBlank()) {
            MaGiamGia ma = maGiamGiaRepository
                    .timMaConHieuLuc(maGiamGiaStr.trim().toUpperCase(), LocalDateTime.now())
                    .orElseThrow(() -> new IllegalArgumentException(
                            "Mã giảm giá không tồn tại, đã hết hạn hoặc đã dùng hết lượt"));

            if (tamTinh.compareTo(ma.getDonHangToiThieu()) < 0) {
                throw new IllegalArgumentException(String.format(
                        "Đơn hàng phải đạt tối thiểu %s đ mới dùng được mã này",
                        String.format("%,.0f", ma.getDonHangToiThieu())));
            }
            donHang.setMaGiamGia(ma);
            donHang.setTienGiamGia(MaGiamGiaTinhToan.tinhGiamGia(ma, tamTinh));
            ma.setDaSuDung((ma.getDaSuDung() == null ? 0 : ma.getDaSuDung()) + 1);
            maGiamGiaRepository.save(ma);
        }

        // 3. Phí vận chuyển và tổng thanh toán — công thức phải khớp CHECK
        //    ck_don_hang_cong_thuc.
        donHang.setPhiVanChuyen(tamTinh.compareTo(NGUONG_MIEN_PHI) >= 0
                ? BigDecimal.ZERO : PHI_CO_DINH);
        DonHangNghiepVu.tinhLaiTongTien(donHang);

        // 4. Ghi mốc trạng thái đầu tiên rồi lưu cả đơn và các dòng chi tiết.
        DonHangNghiepVu.chuyenTrangThai(donHang, TrangThaiDonHang.CHO_XAC_NHAN,
                donHang.getNguoiDung(), "Khách hàng đặt đơn trực tuyến");
        DonHang daLuu = donHangRepository.save(donHang);

        // 5. Xoá giỏ hàng sau khi đặt thành công.
        gioHangRepository.delete(gioHang);
        return daLuu;
    }

    /**
     * Sinh mã đơn hàng dạng OL + yyyyMMdd + 3 chữ số, ví dụ OL20251204001.
     * Lặp lại nếu trùng — trường hợp hiếm nhưng UNIQUE sẽ chặn nếu bỏ qua.
     */
    private String sinhMaDonHangDuyNhat() {
        String ngay = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMdd"));
        for (int i = 0; i < 20; i++) {
            String ma = String.format("OL%s%03d", ngay,
                    ThreadLocalRandom.current().nextInt(1, 1000));
            if (donHangRepository.findByMaDonHang(ma).isEmpty()) {
                return ma;
            }
        }
        // Sau 20 lần vẫn trùng thì dùng mốc thời gian chính xác đến giây.
        return "OL" + LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyMMddHHmmss"));
    }

    /**
     * Chuyển trạng thái đơn hàng theo đúng luồng nghiệp vụ.
     *
     * <p>Huỷ đơn thì hoàn hàng về kho; giao thành công thì đánh dấu đã thanh
     * toán với đơn COD.</p>
     */
    @Transactional
    public void chuyenTrangThai(Long donHangId, TrangThaiDonHang moi,
                                Long nguoiThucHienId, String ghiChu) {
        DonHang dh = donHangRepository.findById(donHangId)
                .orElseThrow(() -> new IllegalArgumentException("Đơn hàng không tồn tại"));

        if (dh.getTrangThai() == moi) {
            return;
        }
        if (moi == TrangThaiDonHang.DA_HUY && !DonHangNghiepVu.coTheHuy(dh)) {
            throw new IllegalStateException("Đơn hàng đang ở trạng thái “"
                    + dh.getTrangThai().getMoTa() + "” nên không thể huỷ");
        }
        if (moi == TrangThaiDonHang.DA_HUY) {
            for (ChiTietDonHang ct : dh.getChiTiet()) {
                BienTheSanPham bt = ct.getBienThe();
                if (bt != null) {
                    bt.setSoLuongTon((bt.getSoLuongTon() == null ? 0 : bt.getSoLuongTon())
                            + ct.getSoLuong());
                    bienTheRepository.save(bt);
                }
            }
            if (dh.getTrangThaiThanhToan() == TrangThaiThanhToan.DA_THANH_TOAN) {
                dh.setTrangThaiThanhToan(TrangThaiThanhToan.DA_HOAN_TIEN);
            }
        }
        if (moi == TrangThaiDonHang.DA_GIAO
                && dh.getPhuongThucThanhToan() == PhuongThucThanhToan.COD) {
            dh.setTrangThaiThanhToan(TrangThaiThanhToan.DA_THANH_TOAN);
        }

        NguoiDung nguoi = nguoiThucHienId == null ? null
                : nguoiDungRepository.getReferenceById(nguoiThucHienId);
        DonHangNghiepVu.chuyenTrangThai(dh, moi, nguoi, ghiChu);
        donHangRepository.save(dh);
    }

    /** Đánh dấu đã nhận tiền (dùng cho đơn chuyển khoản / ví điện tử). */
    @Transactional
    public void danhDauDaThanhToan(Long donHangId, Long nguoiThucHienId) {
        DonHang dh = donHangRepository.findById(donHangId)
                .orElseThrow(() -> new IllegalArgumentException("Đơn hàng không tồn tại"));
        dh.setTrangThaiThanhToan(TrangThaiThanhToan.DA_THANH_TOAN);
        dh.setNgayCapNhat(LocalDateTime.now());
        donHangRepository.save(dh);
    }

    // -------------------------------------------------------------- truy vấn

    @Transactional(readOnly = true)
    public List<DonHang> lichSuDonHang(Long nguoiDungId) {
        return donHangRepository
                .findByNguoiDungIdOrderByNgayDatDesc(nguoiDungId, PageRequest.of(0, 100))
                .getContent();
    }

    @Transactional(readOnly = true)
    public Page<DonHang> lichSuDonHang(Long nguoiDungId, int trang, int kichThuoc) {
        return donHangRepository.findByNguoiDungIdOrderByNgayDatDesc(
                nguoiDungId, PageRequest.of(Math.max(trang, 0), kichThuoc));
    }

    @Transactional(readOnly = true)
    public Optional<DonHang> traCuuTheoMa(String maDonHang) {
        if (maDonHang == null || maDonHang.isBlank()) {
            return Optional.empty();
        }
        return donHangRepository.findByMaDonHang(maDonHang.trim().toUpperCase());
    }

    @Transactional(readOnly = true)
    public Optional<DonHang> theoId(Long id) {
        return donHangRepository.findById(id);
    }

    /** Chi tiết đơn kèm danh sách dòng hàng đã nạp sẵn. */
    @Transactional(readOnly = true)
    public Optional<DonHang> chiTietDayDu(Long id) {
        Optional<DonHang> dh = donHangRepository.findById(id);
        dh.ifPresent(d -> {
            d.getChiTiet().size();
            d.getLichSu().size();
        });
        return dh;
    }

    @Transactional(readOnly = true)
    public List<ChiTietDonHang> dongCuaDon(Long donHangId) {
        return chiTietDonHangRepository.findByDonHangId(donHangId);
    }

    @Transactional(readOnly = true)
    public List<LichSuTrangThaiDonHang> lichSuTrangThai(Long donHangId) {
        return lichSuRepository.findByDonHangIdOrderByThoiGianAsc(donHangId);
    }

    @Transactional(readOnly = true)
    public Page<DonHang> tatCaDon(int trang, int kichThuoc) {
        return donHangRepository.findAllByOrderByNgayDatDesc(
                PageRequest.of(Math.max(trang, 0), kichThuoc));
    }

    @Transactional(readOnly = true)
    public Page<DonHang> donTheoTrangThai(TrangThaiDonHang trangThai, int trang, int kichThuoc) {
        return donHangRepository.findByTrangThaiOrderByNgayDatAsc(
                trangThai, PageRequest.of(Math.max(trang, 0), kichThuoc));
    }

    /** Các trạng thái mà một đơn có thể chuyển tới từ trạng thái hiện tại. */
    public List<TrangThaiDonHang> trangThaiKeTiep(TrangThaiDonHang hienTai) {
        return switch (hienTai) {
            case CHO_XAC_NHAN -> List.of(TrangThaiDonHang.DA_XAC_NHAN, TrangThaiDonHang.DA_HUY);
            case DA_XAC_NHAN -> List.of(TrangThaiDonHang.DANG_DONG_GOI, TrangThaiDonHang.DA_HUY);
            case DANG_DONG_GOI -> List.of(TrangThaiDonHang.DANG_GIAO, TrangThaiDonHang.DA_HUY);
            case DANG_GIAO -> List.of(TrangThaiDonHang.DA_GIAO, TrangThaiDonHang.HOAN_TRA);
            case DA_GIAO -> List.of(TrangThaiDonHang.HOAN_TRA);
            case DA_HUY, HOAN_TRA -> List.of();
        };
    }
}
