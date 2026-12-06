package vn.olongtra.dto;

import java.math.BigDecimal;
import java.util.List;

/**
 * Dữ liệu gói gọn cho một thẻ sản phẩm trên giao diện.
 *
 * <p>Entity {@code SanPham} chứa nhiều trường chỉ dùng ở trang chi tiết (thành
 * phần, hướng dẫn pha, mô tả dài). Trang danh sách chỉ cần một tập nhỏ, nên
 * dùng bản ghi này để tránh nạp thừa và tránh lỗi truy vấn lười ngoài phiên.</p>
 */
public record TheSanPham(
        Long id,
        String maSanPham,
        String tenSanPham,
        String slug,
        String moTaNgan,
        String anhChinh,
        BigDecimal giaNiemYet,
        BigDecimal giaThapNhat,
        BigDecimal giaKhuyenMai,
        int phanTramGiam,
        int tongTonKho,
        double diemDanhGia,
        int soDanhGia,
        boolean noiBat,
        String tenDanhMuc,
        String tenThuongHieu
) {
    /** Giá hiển thị: ưu tiên giá khuyến mại nếu có. */
    public BigDecimal giaHienThi() {
        return giaKhuyenMai != null && giaKhuyenMai.compareTo(BigDecimal.ZERO) > 0
                ? giaKhuyenMai : giaThapNhat;
    }

    public boolean conHang() {
        return tongTonKho > 0;
    }
}
