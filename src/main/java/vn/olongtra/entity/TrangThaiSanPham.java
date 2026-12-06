package vn.olongtra.entity;

/**
 * Trạng thái kinh doanh của sản phẩm.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiSanPham {

    NHAP("Nháp"),
    DANG_BAN("Đang bán"),
    NGUNG_BAN("Ngừng bán"),
    HET_HANG("Hết hàng");

    private final String moTa;

    TrangThaiSanPham(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }

    /** Tên lớp CSS dùng để tô màu nhãn trạng thái trên giao diện. */
    public String getCss() {
        return switch (this) {
            case NHAP -> "tt-cho";
            case DANG_BAN -> "tt-xong";
            case NGUNG_BAN -> "tt-an";
            case HET_HANG -> "tt-huy";
        };
    }
}
