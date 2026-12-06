package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code chi_tiet_gio_hang}.
 *
 * <p>Các sản phẩm đang có trong giỏ hàng.</p>
 */
@Entity
@Table(name = "chi_tiet_gio_hang")
public class ChiTietGioHang {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → gio_hang.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "gio_hang_id")
    private GioHang gioHang;

    /** FK → bien_the_san_pham.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "bien_the_id")
    private BienTheSanPham bienThe;

    @Column(name = "so_luong", nullable = false)
    private Integer soLuong;

    /** Giá tại thời điểm thêm vào giỏ */
    @Column(name = "don_gia", nullable = false, precision = 12, scale = 0)
    private BigDecimal donGia;

    @Column(name = "ngay_them", nullable = false)
    private LocalDateTime ngayThem;

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public GioHang getGioHang() {
        return gioHang;
    }

    public void setGioHang(GioHang gioHang) {
        this.gioHang = gioHang;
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

    public LocalDateTime getNgayThem() {
        return ngayThem;
    }

    public void setNgayThem(LocalDateTime ngayThem) {
        this.ngayThem = ngayThem;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.soLuong == null) {
            this.soLuong = 0;
        }
        if (this.ngayThem == null) {
            this.ngayThem = java.time.LocalDateTime.now();
        }
    }

}
