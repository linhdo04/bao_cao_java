package vn.olongtra.entity;

/**
 * Phương thức thanh toán mà khách hàng lựa chọn.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum PhuongThucThanhToan {

    COD("Thanh toán khi nhận hàng"),
    CHUYEN_KHOAN("Chuyển khoản ngân hàng"),
    VI_DIEN_TU("Ví điện tử");

    private final String moTa;

    PhuongThucThanhToan(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
