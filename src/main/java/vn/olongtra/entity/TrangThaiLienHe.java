package vn.olongtra.entity;

/**
 * Trạng thái xử lý của một liên hệ gửi từ website.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiLienHe {

    MOI("Mới"),
    DA_PHAN_HOI("Đã phản hồi"),
    DA_DONG("Đã đóng");

    private final String moTa;

    TrangThaiLienHe(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }

    /** Tên lớp CSS dùng để tô màu nhãn trạng thái trên giao diện. */
    public String getCss() {
        return switch (this) {
            case MOI -> "tt-moi";
            case DA_PHAN_HOI -> "tt-da";
            case DA_DONG -> "tt-an";
        };
    }
}
