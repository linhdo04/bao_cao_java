package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code ma_giam_gia}.
 *
 * <p>Mã khuyến mại/giảm giá áp dụng khi thanh toán.</p>
 */
@Entity
@Table(name = "ma_giam_gia")
public class MaGiamGia {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Integer id;

    /** Chuỗi khách nhập, ví dụ OLONG10 */
    @Column(name = "ma", nullable = false, length = 30)
    private String ma;

    @Column(name = "ten_chuong_trinh", nullable = false, length = 150)
    private String tenChuongTrinh;

    @Enumerated(EnumType.STRING)
    @Column(name = "loai_giam", nullable = false)
    private LoaiGiamGia loaiGiam;

    /** % hoặc số tiền giảm */
    @Column(name = "gia_tri", nullable = false, precision = 12, scale = 0)
    private BigDecimal giaTri;

    @Column(name = "don_hang_toi_thieu", nullable = false, precision = 12, scale = 0)
    private BigDecimal donHangToiThieu;

    /** Trần giảm khi loại = PHAN_TRAM */
    @Column(name = "giam_toi_da", precision = 12, scale = 0)
    private BigDecimal giamToiDa;

    /** 0 = không giới hạn */
    @Column(name = "so_luong", nullable = false)
    private Integer soLuong;

    @Column(name = "da_su_dung", nullable = false)
    private Integer daSuDung;

    @Column(name = "ngay_bat_dau", nullable = false)
    private LocalDateTime ngayBatDau;

    @Column(name = "ngay_ket_thuc", nullable = false)
    private LocalDateTime ngayKetThuc;

    @Column(name = "trang_thai", nullable = false)
    private Boolean trangThai;

    /** Danh sách DonHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "maGiamGia", fetch = FetchType.LAZY)
    private List<DonHang> donHangList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getMa() {
        return ma;
    }

    public void setMa(String ma) {
        this.ma = ma;
    }

    public String getTenChuongTrinh() {
        return tenChuongTrinh;
    }

    public void setTenChuongTrinh(String tenChuongTrinh) {
        this.tenChuongTrinh = tenChuongTrinh;
    }

    public LoaiGiamGia getLoaiGiam() {
        return loaiGiam;
    }

    public void setLoaiGiam(LoaiGiamGia loaiGiam) {
        this.loaiGiam = loaiGiam;
    }

    public BigDecimal getGiaTri() {
        return giaTri;
    }

    public void setGiaTri(BigDecimal giaTri) {
        this.giaTri = giaTri;
    }

    public BigDecimal getDonHangToiThieu() {
        return donHangToiThieu;
    }

    public void setDonHangToiThieu(BigDecimal donHangToiThieu) {
        this.donHangToiThieu = donHangToiThieu;
    }

    public BigDecimal getGiamToiDa() {
        return giamToiDa;
    }

    public void setGiamToiDa(BigDecimal giamToiDa) {
        this.giamToiDa = giamToiDa;
    }

    public Integer getSoLuong() {
        return soLuong;
    }

    public void setSoLuong(Integer soLuong) {
        this.soLuong = soLuong;
    }

    public Integer getDaSuDung() {
        return daSuDung;
    }

    public void setDaSuDung(Integer daSuDung) {
        this.daSuDung = daSuDung;
    }

    public LocalDateTime getNgayBatDau() {
        return ngayBatDau;
    }

    public void setNgayBatDau(LocalDateTime ngayBatDau) {
        this.ngayBatDau = ngayBatDau;
    }

    public LocalDateTime getNgayKetThuc() {
        return ngayKetThuc;
    }

    public void setNgayKetThuc(LocalDateTime ngayKetThuc) {
        this.ngayKetThuc = ngayKetThuc;
    }

    public Boolean getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(Boolean trangThai) {
        this.trangThai = trangThai;
    }

    public List<DonHang> getDonHangList() {
        return donHangList;
    }

    public void setDonHangList(List<DonHang> donHangList) {
        this.donHangList = donHangList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.loaiGiam == null) {
            this.loaiGiam = vn.olongtra.entity.LoaiGiamGia.PHAN_TRAM;
        }
        if (this.giaTri == null) {
            this.giaTri = java.math.BigDecimal.ZERO;
        }
        if (this.donHangToiThieu == null) {
            this.donHangToiThieu = java.math.BigDecimal.ZERO;
        }
        if (this.giamToiDa == null) {
            this.giamToiDa = java.math.BigDecimal.ZERO;
        }
        if (this.soLuong == null) {
            this.soLuong = 0;
        }
        if (this.daSuDung == null) {
            this.daSuDung = 0;
        }
        if (this.ngayBatDau == null) {
            this.ngayBatDau = java.time.LocalDateTime.now();
        }
    }

}
