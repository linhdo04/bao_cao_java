package vn.olongtra.entity;

/**
 * Trạng thái của phiếu nhập kho.
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum TrangThaiPhieuNhap {

    NHAP("Nháp"),
    DA_DUYET("Đã duyệt"),
    HUY("Đã huỷ");

    private final String moTa;

    TrangThaiPhieuNhap(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
