package vn.olongtra.dto;

import java.math.BigDecimal;

/**
 * Một dòng trong giỏ hàng, đã tính sẵn thành tiền để hiển thị.
 */
public record DongGioHang(
        Long chiTietId,
        Long bienTheId,
        String maSku,
        String tenSanPham,
        String tenBienThe,
        String slugSanPham,
        String anh,
        BigDecimal donGia,
        int soLuong,
        int tonKho
) {
    public BigDecimal thanhTien() {
        return donGia.multiply(BigDecimal.valueOf(soLuong));
    }

    public boolean vuotTonKho() {
        return soLuong > tonKho;
    }
}
