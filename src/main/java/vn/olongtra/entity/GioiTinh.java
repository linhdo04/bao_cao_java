package vn.olongtra.entity;

/**
 * Giới tính của người dùng.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum GioiTinh {

    NAM("Nam"),
    NU("Nữ"),
    KHAC("Khác");

    private final String moTa;

    GioiTinh(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
