package vn.olongtra.entity;

/**
 * Kiểu giảm giá của mã khuyến mại.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum LoaiGiamGia {

    PHAN_TRAM("Giảm theo phần trăm"),
    SO_TIEN("Giảm theo số tiền");

    private final String moTa;

    LoaiGiamGia(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
