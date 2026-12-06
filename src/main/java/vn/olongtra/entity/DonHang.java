package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code don_hang}.
 *
 * <p>Thông tin chung của đơn hàng do khách đặt.</p>
 */
@Entity
@Table(name = "don_hang")
public class DonHang {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** Ví dụ OL20251204001 */
    @Column(name = "ma_don_hang", nullable = false, length = 20)
    private String maDonHang;

    /** FK → nguoi_dung.id; NULL nếu đơn bị xoá tài khoản */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "nguoi_dung_id")
    private NguoiDung nguoiDung;

    /** FK → ma_giam_gia.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "ma_giam_gia_id")
    private MaGiamGia maGiamGia;

    @Column(name = "ten_nguoi_nhan", nullable = false, length = 100)
    private String tenNguoiNhan;

    @Column(name = "so_dien_thoai_nhan", nullable = false, length = 15)
    private String soDienThoaiNhan;

    /** Địa chỉ đầy đủ (ảnh chụp) */
    @Column(name = "dia_chi_giao", nullable = false, length = 500)
    private String diaChiGiao;

    @Column(name = "tong_tien_hang", nullable = false, precision = 14, scale = 0)
    private BigDecimal tongTienHang;

    @Column(name = "tien_giam_gia", nullable = false, precision = 14, scale = 0)
    private BigDecimal tienGiamGia;

    @Column(name = "phi_van_chuyen", nullable = false, precision = 12, scale = 0)
    private BigDecimal phiVanChuyen;

    /** Ràng buộc CSDL: tong_tien_hang - tien_giam_gia + phi_van_chuyen */
    @Column(name = "tong_thanh_toan", nullable = false, precision = 14, scale = 0)
    private BigDecimal tongThanhToan;

    @Enumerated(EnumType.STRING)
    @Column(name = "phuong_thuc_thanh_toan", nullable = false)
    private PhuongThucThanhToan phuongThucThanhToan;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiDonHang trangThai;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai_thanh_toan", nullable = false)
    private TrangThaiThanhToan trangThaiThanhToan;

    @Column(name = "ghi_chu", length = 500)
    private String ghiChu;

    @Column(name = "ngay_dat", nullable = false)
    private LocalDateTime ngayDat;

    @Column(name = "ngay_cap_nhat", nullable = false)
    private LocalDateTime ngayCapNhat;

    /** Danh sách ChiTietDonHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "donHang", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<ChiTietDonHang> chiTiet = new ArrayList<>();

    /** Danh sách LichSuTrangThaiDonHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "donHang", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<LichSuTrangThaiDonHang> lichSu = new ArrayList<>();

    /** Danh sách DanhGia thuộc về bản ghi này. */
    @OneToMany(mappedBy = "donHang", fetch = FetchType.LAZY)
    private List<DanhGia> danhGiaList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getMaDonHang() {
        return maDonHang;
    }

    public void setMaDonHang(String maDonHang) {
        this.maDonHang = maDonHang;
    }

    public NguoiDung getNguoiDung() {
        return nguoiDung;
    }

    public void setNguoiDung(NguoiDung nguoiDung) {
        this.nguoiDung = nguoiDung;
    }

    public MaGiamGia getMaGiamGia() {
        return maGiamGia;
    }

    public void setMaGiamGia(MaGiamGia maGiamGia) {
        this.maGiamGia = maGiamGia;
    }

    public String getTenNguoiNhan() {
        return tenNguoiNhan;
    }

    public void setTenNguoiNhan(String tenNguoiNhan) {
        this.tenNguoiNhan = tenNguoiNhan;
    }

    public String getSoDienThoaiNhan() {
        return soDienThoaiNhan;
    }

    public void setSoDienThoaiNhan(String soDienThoaiNhan) {
        this.soDienThoaiNhan = soDienThoaiNhan;
    }

    public String getDiaChiGiao() {
        return diaChiGiao;
    }

    public void setDiaChiGiao(String diaChiGiao) {
        this.diaChiGiao = diaChiGiao;
    }

    public BigDecimal getTongTienHang() {
        return tongTienHang;
    }

    public void setTongTienHang(BigDecimal tongTienHang) {
        this.tongTienHang = tongTienHang;
    }

    public BigDecimal getTienGiamGia() {
        return tienGiamGia;
    }

    public void setTienGiamGia(BigDecimal tienGiamGia) {
        this.tienGiamGia = tienGiamGia;
    }

    public BigDecimal getPhiVanChuyen() {
        return phiVanChuyen;
    }

    public void setPhiVanChuyen(BigDecimal phiVanChuyen) {
        this.phiVanChuyen = phiVanChuyen;
    }

    public BigDecimal getTongThanhToan() {
        return tongThanhToan;
    }

    public void setTongThanhToan(BigDecimal tongThanhToan) {
        this.tongThanhToan = tongThanhToan;
    }

    public PhuongThucThanhToan getPhuongThucThanhToan() {
        return phuongThucThanhToan;
    }

    public void setPhuongThucThanhToan(PhuongThucThanhToan phuongThucThanhToan) {
        this.phuongThucThanhToan = phuongThucThanhToan;
    }

    public TrangThaiDonHang getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiDonHang trangThai) {
        this.trangThai = trangThai;
    }

    public TrangThaiThanhToan getTrangThaiThanhToan() {
        return trangThaiThanhToan;
    }

    public void setTrangThaiThanhToan(TrangThaiThanhToan trangThaiThanhToan) {
        this.trangThaiThanhToan = trangThaiThanhToan;
    }

    public String getGhiChu() {
        return ghiChu;
    }

    public void setGhiChu(String ghiChu) {
        this.ghiChu = ghiChu;
    }

    public LocalDateTime getNgayDat() {
        return ngayDat;
    }

    public void setNgayDat(LocalDateTime ngayDat) {
        this.ngayDat = ngayDat;
    }

    public LocalDateTime getNgayCapNhat() {
        return ngayCapNhat;
    }

    public void setNgayCapNhat(LocalDateTime ngayCapNhat) {
        this.ngayCapNhat = ngayCapNhat;
    }

    public List<ChiTietDonHang> getChiTiet() {
        return chiTiet;
    }

    public void setChiTiet(List<ChiTietDonHang> chiTiet) {
        this.chiTiet = chiTiet;
    }

    public List<LichSuTrangThaiDonHang> getLichSu() {
        return lichSu;
    }

    public void setLichSu(List<LichSuTrangThaiDonHang> lichSu) {
        this.lichSu = lichSu;
    }

    public List<DanhGia> getDanhGiaList() {
        return danhGiaList;
    }

    public void setDanhGiaList(List<DanhGia> danhGiaList) {
        this.danhGiaList = danhGiaList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.tongTienHang == null) {
            this.tongTienHang = java.math.BigDecimal.ZERO;
        }
        if (this.tienGiamGia == null) {
            this.tienGiamGia = java.math.BigDecimal.ZERO;
        }
        if (this.phiVanChuyen == null) {
            this.phiVanChuyen = java.math.BigDecimal.ZERO;
        }
        if (this.tongThanhToan == null) {
            this.tongThanhToan = java.math.BigDecimal.ZERO;
        }
        if (this.phuongThucThanhToan == null) {
            this.phuongThucThanhToan = vn.olongtra.entity.PhuongThucThanhToan.COD;
        }
        if (this.trangThai == null) {
            this.trangThai = vn.olongtra.entity.TrangThaiDonHang.CHO_XAC_NHAN;
        }
        if (this.trangThaiThanhToan == null) {
            this.trangThaiThanhToan = vn.olongtra.entity.TrangThaiThanhToan.CHUA_THANH_TOAN;
        }
        if (this.ngayDat == null) {
            this.ngayDat = java.time.LocalDateTime.now();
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
