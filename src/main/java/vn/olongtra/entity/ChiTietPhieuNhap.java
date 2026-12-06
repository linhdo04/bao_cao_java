package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code chi_tiet_phieu_nhap}.
 *
 * <p>Chi tiết từng mặt hàng trong một phiếu nhập kho.</p>
 */
@Entity
@Table(name = "chi_tiet_phieu_nhap")
public class ChiTietPhieuNhap {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → phieu_nhap.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "phieu_nhap_id")
    private PhieuNhap phieuNhap;

    /** FK → bien_the_san_pham.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "bien_the_id")
    private BienTheSanPham bienThe;

    @Column(name = "so_luong", nullable = false)
    private Integer soLuong;

    /** Giá nhập trên một đơn vị */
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

    public PhieuNhap getPhieuNhap() {
        return phieuNhap;
    }

    public void setPhieuNhap(PhieuNhap phieuNhap) {
        this.phieuNhap = phieuNhap;
    }

    public BienTheSanPham getBienThe() {
        return bienThe;
    }

    public void setBienThe(BienTheSanPham bienThe) {
        this.bienThe = bienThe;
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
