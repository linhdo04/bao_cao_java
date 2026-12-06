package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code phieu_nhap}.
 *
 * <p>Phiếu nhập kho, ghi nhận một lần nhập hàng từ nhà cung cấp.</p>
 */
@Entity
@Table(name = "phieu_nhap")
public class PhieuNhap {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** Ví dụ PN-2025-001 */
    @Column(name = "ma_phieu", nullable = false, length = 20)
    private String maPhieu;

    /** FK → nha_cung_cap.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "nha_cung_cap_id")
    private NhaCungCap nhaCungCap;

    /** FK → nguoi_dung.id; Nhân viên lập phiếu */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "nguoi_dung_id")
    private NguoiDung nguoiDung;

    @Column(name = "ngay_nhap", nullable = false)
    private LocalDateTime ngayNhap;

    @Column(name = "tong_tien", nullable = false, precision = 14, scale = 0)
    private BigDecimal tongTien;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiPhieuNhap trangThai;

    @Column(name = "ghi_chu", length = 500)
    private String ghiChu;

    /** Danh sách ChiTietPhieuNhap thuộc về bản ghi này. */
    @OneToMany(mappedBy = "phieuNhap", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<ChiTietPhieuNhap> chiTiet = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getMaPhieu() {
        return maPhieu;
    }

    public void setMaPhieu(String maPhieu) {
        this.maPhieu = maPhieu;
    }

    public NhaCungCap getNhaCungCap() {
        return nhaCungCap;
    }

    public void setNhaCungCap(NhaCungCap nhaCungCap) {
        this.nhaCungCap = nhaCungCap;
    }

    public NguoiDung getNguoiDung() {
        return nguoiDung;
    }

    public void setNguoiDung(NguoiDung nguoiDung) {
        this.nguoiDung = nguoiDung;
    }

    public LocalDateTime getNgayNhap() {
        return ngayNhap;
    }

    public void setNgayNhap(LocalDateTime ngayNhap) {
        this.ngayNhap = ngayNhap;
    }

    public BigDecimal getTongTien() {
        return tongTien;
    }

    public void setTongTien(BigDecimal tongTien) {
        this.tongTien = tongTien;
    }

    public TrangThaiPhieuNhap getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiPhieuNhap trangThai) {
        this.trangThai = trangThai;
    }

    public String getGhiChu() {
        return ghiChu;
    }

    public void setGhiChu(String ghiChu) {
        this.ghiChu = ghiChu;
    }

    public List<ChiTietPhieuNhap> getChiTiet() {
        return chiTiet;
    }

    public void setChiTiet(List<ChiTietPhieuNhap> chiTiet) {
        this.chiTiet = chiTiet;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.ngayNhap == null) {
            this.ngayNhap = java.time.LocalDateTime.now();
        }
        if (this.tongTien == null) {
            this.tongTien = java.math.BigDecimal.ZERO;
        }
        if (this.trangThai == null) {
            this.trangThai = vn.olongtra.entity.TrangThaiPhieuNhap.NHAP;
        }
    }

}
