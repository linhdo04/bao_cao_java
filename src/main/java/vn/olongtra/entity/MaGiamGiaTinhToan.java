package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;

/**
 * Phần bổ sung nghiệp vụ cho entity {@link MaGiamGia}.
 *
 * <p>Lớp tiện ích này gom các phép tính của mã giảm giá về một chỗ để cả
 * tầng Service và tầng hiển thị dùng chung một công thức.</p>
 */
public final class MaGiamGiaTinhToan {

    private MaGiamGiaTinhToan() {
        // lớp tiện ích, không khởi tạo
    }

    /**
     * Tính số tiền được giảm cho một đơn hàng có giá trị {@code tongTien}.
     *
     * <p>Quy tắc: nếu loại giảm là PHAN_TRAM thì số tiền giảm =
     * tongTien * giaTri / 100, nhưng không vượt quá {@code giamToiDa};
     * nếu là SO_TIEN thì giảm đúng {@code giaTri} và cũng không vượt quá
     * giá trị đơn hàng (để tổng thanh toán không âm).</p>
     */
    public static BigDecimal tinhGiamGia(MaGiamGia ma, BigDecimal tongTien) {
        if (ma == null || tongTien == null || tongTien.signum() <= 0) {
            return BigDecimal.ZERO;
        }
        BigDecimal giam;
        if (ma.getLoaiGiam() == LoaiGiamGia.PHAN_TRAM) {
            giam = tongTien.multiply(ma.getGiaTri())
                    .divide(new BigDecimal("100"), 0, java.math.RoundingMode.HALF_UP);
            if (ma.getGiamToiDa() != null && giam.compareTo(ma.getGiamToiDa()) > 0) {
                giam = ma.getGiamToiDa();
            }
        } else {
            giam = ma.getGiaTri();
        }
        // Không giảm quá giá trị đơn hàng.
        return giam.compareTo(tongTien) > 0 ? tongTien : giam;
    }
}
