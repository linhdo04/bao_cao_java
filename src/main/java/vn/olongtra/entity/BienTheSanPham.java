package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code bien_the_san_pham}.
 *
 * <p>Biến thể bán thực tế của sản phẩm theo quy cách đóng gói (SKU), nơi lưu giá bán và tồn kho.</p>
 */
@Entity
@Table(name = "bien_the_san_pham")
public class BienTheSanPham {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → san_pham.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "san_pham_id")
    private SanPham sanPham;

    /** Mã quản lý kho, duy nhất */
    @Column(name = "ma_sku", nullable = false, length = 30)
    private String maSku;

    /** Ví dụ: Hộp 20 túi lọc */
    @Column(name = "ten_bien_the", nullable = false, length = 150)
    private String tenBienThe;

    @Column(name = "khoi_luong_gram")
    private Integer khoiLuongGram;

    /** Ví dụ: 20 túi × 2 g */
    @Column(name = "quy_cach", length = 100)
    private String quyCach;

    @Column(name = "gia_ban", nullable = false, precision = 12, scale = 0)
    private BigDecimal giaBan;

    /** Giá sau giảm, NULL nếu không giảm */
    @Column(name = "gia_khuyen_mai", precision = 12, scale = 0)
    private BigDecimal giaKhuyenMai;

    @Column(name = "so_luong_ton", nullable = false)
    private Integer soLuongTon;

    /** Ngưỡng cảnh báo tồn */
    @Column(name = "so_luong_toi_thieu", nullable = false)
    private Integer soLuongToiThieu;

    @Column(name = "trang_thai", nullable = false)
    private Boolean trangThai;

    /** Danh sách ChiTietDonHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "bienThe", fetch = FetchType.LAZY)
    private List<ChiTietDonHang> chiTietDonHangList = new ArrayList<>();

    /** Danh sách ChiTietGioHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "bienThe", fetch = FetchType.LAZY)
    private List<ChiTietGioHang> chiTietGioHangList = new ArrayList<>();

    /** Danh sách ChiTietPhieuNhap thuộc về bản ghi này. */
    @OneToMany(mappedBy = "bienThe", fetch = FetchType.LAZY)
    private List<ChiTietPhieuNhap> chiTietPhieuNhapList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public SanPham getSanPham() {
        return sanPham;
    }

    public void setSanPham(SanPham sanPham) {
        this.sanPham = sanPham;
    }

    public String getMaSku() {
        return maSku;
    }

    public void setMaSku(String maSku) {
        this.maSku = maSku;
    }

    public String getTenBienThe() {
        return tenBienThe;
    }

    public void setTenBienThe(String tenBienThe) {
        this.tenBienThe = tenBienThe;
    }

    public Integer getKhoiLuongGram() {
        return khoiLuongGram;
    }

    public void setKhoiLuongGram(Integer khoiLuongGram) {
        this.khoiLuongGram = khoiLuongGram;
    }

    public String getQuyCach() {
        return quyCach;
    }

    public void setQuyCach(String quyCach) {
        this.quyCach = quyCach;
    }

    public BigDecimal getGiaBan() {
        return giaBan;
    }

    public void setGiaBan(BigDecimal giaBan) {
        this.giaBan = giaBan;
    }

    public BigDecimal getGiaKhuyenMai() {
        return giaKhuyenMai;
    }

    public void setGiaKhuyenMai(BigDecimal giaKhuyenMai) {
        this.giaKhuyenMai = giaKhuyenMai;
    }

    public Integer getSoLuongTon() {
        return soLuongTon;
    }

    public void setSoLuongTon(Integer soLuongTon) {
        this.soLuongTon = soLuongTon;
    }

    public Integer getSoLuongToiThieu() {
        return soLuongToiThieu;
    }

    public void setSoLuongToiThieu(Integer soLuongToiThieu) {
        this.soLuongToiThieu = soLuongToiThieu;
    }

    public Boolean getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(Boolean trangThai) {
        this.trangThai = trangThai;
    }

    public List<ChiTietDonHang> getChiTietDonHangList() {
        return chiTietDonHangList;
    }

    public void setChiTietDonHangList(List<ChiTietDonHang> chiTietDonHangList) {
        this.chiTietDonHangList = chiTietDonHangList;
    }

    public List<ChiTietGioHang> getChiTietGioHangList() {
        return chiTietGioHangList;
    }

    public void setChiTietGioHangList(List<ChiTietGioHang> chiTietGioHangList) {
        this.chiTietGioHangList = chiTietGioHangList;
    }

    public List<ChiTietPhieuNhap> getChiTietPhieuNhapList() {
        return chiTietPhieuNhapList;
    }

    public void setChiTietPhieuNhapList(List<ChiTietPhieuNhap> chiTietPhieuNhapList) {
        this.chiTietPhieuNhapList = chiTietPhieuNhapList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.giaBan == null) {
            this.giaBan = java.math.BigDecimal.ZERO;
        }
        if (this.soLuongTon == null) {
            this.soLuongTon = 0;
        }
        if (this.soLuongToiThieu == null) {
            this.soLuongToiThieu = 5;
        }
    }

}
