package vn.olongtra.entity;

/**
 * Trạng thái kiểm duyệt của đánh giá.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiDanhGia {

    CHO_DUYET("Chờ duyệt"),
    DA_DUYET("Đã duyệt"),
    TU_CHOI("Từ chối");

    private final String moTa;

    TrangThaiDanhGia(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }

    /** Tên lớp CSS dùng để tô màu nhãn trạng thái trên giao diện. */
    public String getCss() {
        return switch (this) {
            case CHO_DUYET -> "tt-cho";
            case DA_DUYET -> "tt-xong";
            case TU_CHOI -> "tt-huy";
        };
    }
}
