package vn.olongtra.entity;

import java.math.BigDecimal;

/**
 * Bổ sung nghiệp vụ cho {@link BienTheSanPham}: giá đang bán và tình trạng kho.
 *
 * <p>Việc tách phần này khỏi entity giúp phần ánh xạ CSDL chỉ mô tả đúng bảng,
 * còn các quy tắc tính toán hiển thị nằm ở nơi dễ đọc và dễ kiểm thử hơn.</p>
 */
public final class BienTheSanPhamNghiepVu {

    private BienTheSanPhamNghiepVu() {
    }

    /**
     * Giá đang áp dụng để hiển thị và để ghi vào đơn hàng.
     *
     * <p>Nếu biến thể có giá khuyến mại và giá đó thấp hơn giá bán thì
     * khách được hưởng giá khuyến mại; ngược lại dùng giá bán.</p>
     */
    public static BigDecimal giaHienHanh(BienTheSanPham bt) {
        BigDecimal gia = bt.getGiaBan();
        BigDecimal km = bt.getGiaKhuyenMai();
        if (km != null && gia != null && km.compareTo(gia) < 0) {
            return km;
        }
        return gia;
    }

    /** Phần trăm giảm giá, dùng để hiển thị nhãn "-20%" trên thẻ sản phẩm. */
    public static int phanTramGiam(BienTheSanPham bt) {
        BigDecimal gia = bt.getGiaBan();
        BigDecimal km = bt.getGiaKhuyenMai();
        if (km == null || gia == null || gia.signum() == 0 || km.compareTo(gia) >= 0) {
            return 0;
        }
        return gia.subtract(km)
                .multiply(BigDecimal.valueOf(100))
                .divide(gia, 0, java.math.RoundingMode.HALF_UP)
                .intValue();
    }

    /** Biến thể còn có thể bán hay không (đang kinh doanh và còn hàng trong kho). */
    public static boolean conHang(BienTheSanPham bt) {
        return Boolean.TRUE.equals(bt.getTrangThai())
                && bt.getSoLuongTon() != null
                && bt.getSoLuongTon() > 0;
    }

    /** Sắp chạm ngưỡng cảnh báo tồn kho. */
    public static boolean sapHetHang(BienTheSanPham bt) {
        return bt.getSoLuongTon() != null
                && bt.getSoLuongToiThieu() != null
                && bt.getSoLuongTon() <= bt.getSoLuongToiThieu();
    }
}
