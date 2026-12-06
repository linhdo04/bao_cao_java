package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code gio_hang}.
 *
 * <p>Giỏ hàng của khách (đã đăng nhập hoặc khách vãng lai theo phiên).</p>
 */
@Entity
@Table(name = "gio_hang")
public class GioHang {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → nguoi_dung.id; NULL nếu là khách vãng lai */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "nguoi_dung_id")
    private NguoiDung nguoiDung;

    /** Mã phiên cho khách chưa đăng nhập */
    @Column(name = "ma_phien", length = 64)
    private String maPhien;

    @Column(name = "ngay_tao", nullable = false)
    private LocalDateTime ngayTao;

    @Column(name = "ngay_cap_nhat", nullable = false)
    private LocalDateTime ngayCapNhat;

    /** Danh sách ChiTietGioHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "gioHang", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<ChiTietGioHang> chiTiet = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public NguoiDung getNguoiDung() {
        return nguoiDung;
    }

    public void setNguoiDung(NguoiDung nguoiDung) {
        this.nguoiDung = nguoiDung;
    }

    public String getMaPhien() {
        return maPhien;
    }

    public void setMaPhien(String maPhien) {
        this.maPhien = maPhien;
    }

    public LocalDateTime getNgayTao() {
        return ngayTao;
    }

    public void setNgayTao(LocalDateTime ngayTao) {
        this.ngayTao = ngayTao;
    }

    public LocalDateTime getNgayCapNhat() {
        return ngayCapNhat;
    }

    public void setNgayCapNhat(LocalDateTime ngayCapNhat) {
        this.ngayCapNhat = ngayCapNhat;
    }

    public List<ChiTietGioHang> getChiTiet() {
        return chiTiet;
    }

    public void setChiTiet(List<ChiTietGioHang> chiTiet) {
        this.chiTiet = chiTiet;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.ngayTao == null) {
            this.ngayTao = java.time.LocalDateTime.now();
        }
        if (this.ngayCapNhat == null) {
            this.ngayCapNhat = java.time.LocalDateTime.now();
        }
    }

    /** Cập nhật mốc thời gian sửa đổi nếu bảng có cột tương ứng. */
    @jakarta.persistence.PreUpdate
    void capNhatMocThoiGian() {
        if (this.ngayCapNhat != null) {
            this.ngayCapNhat = java.time.LocalDateTime.now();
        }
    }
}
