package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code chi_tiet_don_hang}.
 *
 * <p>Chi tiết từng mặt hàng trong đơn hàng, lưu giá tại thời điểm đặt.</p>
 */
@Entity
@Table(name = "chi_tiet_don_hang")
public class ChiTietDonHang {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → don_hang.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "don_hang_id")
    private DonHang donHang;

    /** FK → bien_the_san_pham.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "bien_the_id")
    private BienTheSanPham bienThe;

    /** Ảnh chụp tên sản phẩm */
    @Column(name = "ten_san_pham", nullable = false, length = 200)
    private String tenSanPham;

    /** Ảnh chụp quy cách */
    @Column(name = "ten_bien_the", nullable = false, length = 150)
    private String tenBienThe;

    @Column(name = "ma_sku", nullable = false, length = 30)
    private String maSku;

    @Column(name = "so_luong", nullable = false)
    private Integer soLuong;

    /** Ảnh chụp giá bán */
    @Column(name = "don_gia", nullable = false, precision = 12, scale = 0)
    private BigDecimal donGia;

    /** Cột sinh tự động (GENERATED STORED) = so_luong * don_gia */
    @Column(name = "thanh_tien", precision = 14, scale = 0, insertable = false, updatable = false)
    private BigDecimal thanhTien;

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public DonHang getDonHang() {
        return donHang;
    }

    public void setDonHang(DonHang donHang) {
        this.donHang = donHang;
    }

    public BienTheSanPham getBienThe() {
        return bienThe;
    }

    public void setBienThe(BienTheSanPham bienThe) {
        this.bienThe = bienThe;
    }

    public String getTenSanPham() {
        return tenSanPham;
    }

    public void setTenSanPham(String tenSanPham) {
        this.tenSanPham = tenSanPham;
    }

    public String getTenBienThe() {
        return tenBienThe;
    }

    public void setTenBienThe(String tenBienThe) {
        this.tenBienThe = tenBienThe;
    }

    public String getMaSku() {
        return maSku;
    }

    public void setMaSku(String maSku) {
        this.maSku = maSku;
    }

    public Integer getSoLuong() {
        return soLuong;
    }

    public void setSoLuong(Integer soLuong) {
        this.soLuong = soLuong;
    }

    public BigDecimal getDonGia() {
        return donGia;
    }

    public void setDonGia(BigDecimal donGia) {
        this.donGia = donGia;
    }

    /** Giá trị do CSDL sinh ra; nếu chưa có thì tự tính. */
    public BigDecimal getThanhTien() {
        if (thanhTien != null) {
            return thanhTien;
        }
        if (soLuong == null || donGia == null) {
            return BigDecimal.ZERO;
        }
        return donGia.multiply(BigDecimal.valueOf(soLuong));
    }

    /** Không dùng setter này: cột thanh_tien do CSDL tự tính. */
    public void setThanhTien(BigDecimal thanhTien) {
        this.thanhTien = thanhTien;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.soLuong == null) {
            this.soLuong = 0;
        }
    }

}
