package vn.olongtra.entity;

/**
 * Trạng thái hoạt động của tài khoản người dùng.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiNguoiDung {

    HOAT_DONG("Đang hoạt động"),
    BI_KHOA("Bị khoá"),
    CHO_XAC_THUC("Chờ xác thực");

    private final String moTa;

    TrangThaiNguoiDung(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
