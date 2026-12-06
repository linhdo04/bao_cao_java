package vn.olongtra.entity;

/**
 * Nhóm giao diện của một vị trí ảnh, dùng để gom mục ở trang quản trị.
 *
 * <p>Được ánh xạ xuống cột kiểu chuỗi để bảng vẫn đọc được bằng công cụ SQL
 * thông thường.</p>
 */
public enum NhomAnhGiaoDien {

    TRANG_CHU("Trang chủ"),
    GIOI_THIEU("Giới thiệu"),
    LIEN_HE("Liên hệ"),
    XAC_THUC("Đăng nhập / Đăng ký");

    private final String moTa;

    NhomAnhGiaoDien(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
