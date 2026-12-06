package vn.olongtra.entity;

/**
 * Trạng thái xử lý của đơn hàng.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiDonHang {

    CHO_XAC_NHAN("Chờ xác nhận"),
    DA_XAC_NHAN("Đã xác nhận"),
    DANG_DONG_GOI("Đang đóng gói"),
    DANG_GIAO("Đang giao"),
    DA_GIAO("Đã giao"),
    DA_HUY("Đã huỷ"),
    HOAN_TRA("Hoàn trả");

    private final String moTa;

    TrangThaiDonHang(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }

    /** Tên lớp CSS dùng để tô màu nhãn trạng thái trên giao diện. */
    public String getCss() {
        return switch (this) {
            case CHO_XAC_NHAN -> "tt-cho";
            case DA_XAC_NHAN -> "tt-xac-nhan";
            case DANG_DONG_GOI -> "tt-dong-goi";
            case DANG_GIAO -> "tt-giao";
            case DA_GIAO -> "tt-xong";
            case DA_HUY -> "tt-huy";
            case HOAN_TRA -> "tt-tra";
        };
    }
}
