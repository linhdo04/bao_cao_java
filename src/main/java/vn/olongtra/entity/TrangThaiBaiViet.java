package vn.olongtra.entity;

/**
 * Trạng thái xuất bản của bài viết.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiBaiViet {

    NHAP("Nháp"),
    DA_DANG("Đã đăng"),
    AN("Đang ẩn");

    private final String moTa;

    TrangThaiBaiViet(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }

    /** Tên lớp CSS dùng để tô màu nhãn trạng thái trên giao diện. */
    public String getCss() {
        return switch (this) {
            case NHAP -> "tt-cho";
            case DA_DANG -> "tt-xong";
            case AN -> "tt-an";
        };
    }
}
