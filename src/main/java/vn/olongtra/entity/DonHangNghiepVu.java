package vn.olongtra.entity;

import java.math.BigDecimal;
import java.time.LocalDateTime;

/**
 * Bổ sung nghiệp vụ cho {@link DonHang}.
 *
 * <p>Entity chỉ mô tả đúng cấu trúc bảng; các phép tính và quy tắc chuyển
 * trạng thái được đặt ở đây để tầng Service gọi lại, tránh lặp công thức ở
 * nhiều nơi và giữ cho công thức luôn khớp với ràng buộc CHECK của CSDL.</p>
 */
public final class DonHangNghiepVu {

    private DonHangNghiepVu() {
    }

    /**
     * Tính lại tổng tiền hàng và tổng thanh toán từ các dòng chi tiết.
     *
     * <p>Công thức bắt buộc phải khớp với ràng buộc
     * {@code ck_don_hang_cong_thuc} trong CSDL:
     * {@code tong_thanh_toan = tong_tien_hang - tien_giam_gia + phi_van_chuyen}.
     * Nếu lệch, câu lệnh INSERT sẽ bị MySQL từ chối với lỗi 3819.</p>
     */
    public static void tinhLaiTongTien(DonHang dh) {
        BigDecimal tongTienHang = dh.getChiTiet().stream()
                .map(ChiTietDonHang::getThanhTien)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
        dh.setTongTienHang(tongTienHang);

        BigDecimal tienGiam = dh.getTienGiamGia() == null
                ? BigDecimal.ZERO : dh.getTienGiamGia();
        if (tienGiam.compareTo(tongTienHang) > 0) {
            tienGiam = tongTienHang;          // không giảm quá giá trị đơn hàng
        }
        dh.setTienGiamGia(tienGiam);

        BigDecimal phiVanChuyen = dh.getPhiVanChuyen() == null
                ? BigDecimal.ZERO : dh.getPhiVanChuyen();

        dh.setTongThanhToan(tongTienHang.subtract(tienGiam).add(phiVanChuyen));
    }

    /** Thêm một dòng chi tiết và giữ liên kết hai chiều đúng. */
    public static void themChiTiet(DonHang dh, ChiTietDonHang ct) {
        ct.setDonHang(dh);
        dh.getChiTiet().add(ct);
    }

    /**
     * Ghi nhận một mốc chuyển trạng thái vào bảng lịch sử
     * {@code lich_su_trang_thai_don_hang} và cập nhật trạng thái hiện tại.
     */
    public static void chuyenTrangThai(DonHang dh, TrangThaiDonHang moi,
                                       NguoiDung nguoiThucHien, String ghiChu) {
        LichSuTrangThaiDonHang ls = new LichSuTrangThaiDonHang();
        ls.setDonHang(dh);
        ls.setTrangThaiCu(dh.getTrangThai() == null ? null : dh.getTrangThai().name());
        ls.setTrangThaiMoi(moi.name());
        ls.setNguoiDung(nguoiThucHien);
        ls.setGhiChu(ghiChu);
        ls.setThoiGian(LocalDateTime.now());
        dh.getLichSu().add(ls);

        dh.setTrangThai(moi);
        dh.setNgayCapNhat(LocalDateTime.now());
    }

    /** Đơn đã giao thì không được huỷ nữa. */
    public static boolean coTheHuy(DonHang dh) {
        TrangThaiDonHang t = dh.getTrangThai();
        return t == TrangThaiDonHang.CHO_XAC_NHAN || t == TrangThaiDonHang.DA_XAC_NHAN;
    }
}
