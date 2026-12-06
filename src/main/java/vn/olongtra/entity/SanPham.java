package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code san_pham}.
 *
 * <p>Thông tin chung của sản phẩm trà (một sản phẩm có nhiều biến thể đóng gói).</p>
 */
@Entity
@Table(name = "san_pham")
public class SanPham {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** Mã nội bộ, ví dụ OL-001 */
    @Column(name = "ma_san_pham", nullable = false, length = 20)
    private String maSanPham;

    @Column(name = "ten_san_pham", nullable = false, length = 200)
    private String tenSanPham;

    @Column(name = "slug", nullable = false, length = 220)
    private String slug;

    /** FK → danh_muc.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "danh_muc_id")
    private DanhMuc danhMuc;

    /** FK → thuong_hieu.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "thuong_hieu_id")
    private ThuongHieu thuongHieu;

    /** Mô tả ngắn hiển thị ở danh sách */
    @Column(name = "mo_ta_ngan", length = 500)
    private String moTaNgan;

    /** Bài viết giới thiệu chi tiết */
    @Column(name = "mo_ta_chi_tiet")
    private String moTaChiTiet;

    /** Thành phần nguyên liệu */
    @Column(name = "thanh_phan", length = 1000)
    private String thanhPhan;

    /** Hương và vị đặc trưng */
    @Column(name = "huong_vi", length = 255)
    private String huongVi;

    @Column(name = "xuat_xu", length = 100)
    private String xuatXu;

    @Column(name = "quy_cach_dong_goi", length = 100)
    private String quyCachDongGoi;

    @Column(name = "huong_dan_bao_quan", length = 500)
    private String huongDanBaoQuan;

    /** Ví dụ: 85–90°C */
    @Column(name = "nhiet_do_pha", length = 100)
    private String nhietDoPha;

    /** Giá niêm yết (VNĐ) */
    @Column(name = "gia_niem_yet", nullable = false, precision = 12, scale = 0)
    private BigDecimal giaNiemYet;

    /** Điểm TB 0–5 */
    @Column(name = "diem_danh_gia", nullable = false, precision = 3, scale = 2)
    private BigDecimal diemDanhGia;

    @Column(name = "luot_xem", nullable = false)
    private Integer luotXem;

    @Column(name = "noi_bat", nullable = false)
    private Boolean noiBat;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiSanPham trangThai;

    @Column(name = "ngay_tao", nullable = false)
    private LocalDateTime ngayTao;

    @Column(name = "ngay_cap_nhat", nullable = false)
    private LocalDateTime ngayCapNhat;

    /** Danh sách HinhAnhSanPham thuộc về bản ghi này — ảnh chính luôn đứng đầu. */
    @OneToMany(mappedBy = "sanPham", cascade = CascadeType.ALL, orphanRemoval = true)
    @OrderBy("laAnhChinh DESC, thuTu ASC, id ASC")
    private List<HinhAnhSanPham> hinhAnhList = new ArrayList<>();

    /** Danh sách BienTheSanPham thuộc về bản ghi này. */
    @OneToMany(mappedBy = "sanPham", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<BienTheSanPham> bienTheList = new ArrayList<>();

    /** Danh sách DanhGia thuộc về bản ghi này. */
    @OneToMany(mappedBy = "sanPham", fetch = FetchType.LAZY)
    private List<DanhGia> danhGiaList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getMaSanPham() {
        return maSanPham;
    }

    public void setMaSanPham(String maSanPham) {
        this.maSanPham = maSanPham;
    }

    public String getTenSanPham() {
        return tenSanPham;
    }

    public void setTenSanPham(String tenSanPham) {
        this.tenSanPham = tenSanPham;
    }

    public String getSlug() {
        return slug;
    }

    public void setSlug(String slug) {
        this.slug = slug;
    }

    public DanhMuc getDanhMuc() {
        return danhMuc;
    }

    public void setDanhMuc(DanhMuc danhMuc) {
        this.danhMuc = danhMuc;
    }

    public ThuongHieu getThuongHieu() {
        return thuongHieu;
    }

    public void setThuongHieu(ThuongHieu thuongHieu) {
        this.thuongHieu = thuongHieu;
    }

    public String getMoTaNgan() {
        return moTaNgan;
    }

    public void setMoTaNgan(String moTaNgan) {
        this.moTaNgan = moTaNgan;
    }

    public String getMoTaChiTiet() {
        return moTaChiTiet;
    }

    public void setMoTaChiTiet(String moTaChiTiet) {
        this.moTaChiTiet = moTaChiTiet;
    }

    public String getThanhPhan() {
        return thanhPhan;
    }

    public void setThanhPhan(String thanhPhan) {
        this.thanhPhan = thanhPhan;
    }

    public String getHuongVi() {
        return huongVi;
    }

    public void setHuongVi(String huongVi) {
        this.huongVi = huongVi;
    }

    public String getXuatXu() {
        return xuatXu;
    }

    public void setXuatXu(String xuatXu) {
        this.xuatXu = xuatXu;
    }

    public String getQuyCachDongGoi() {
        return quyCachDongGoi;
    }

    public void setQuyCachDongGoi(String quyCachDongGoi) {
        this.quyCachDongGoi = quyCachDongGoi;
    }

    public String getHuongDanBaoQuan() {
        return huongDanBaoQuan;
    }

    public void setHuongDanBaoQuan(String huongDanBaoQuan) {
        this.huongDanBaoQuan = huongDanBaoQuan;
    }

    public String getNhietDoPha() {
        return nhietDoPha;
    }

    public void setNhietDoPha(String nhietDoPha) {
        this.nhietDoPha = nhietDoPha;
    }

    public BigDecimal getGiaNiemYet() {
        return giaNiemYet;
    }

    public void setGiaNiemYet(BigDecimal giaNiemYet) {
        this.giaNiemYet = giaNiemYet;
    }

    public BigDecimal getDiemDanhGia() {
        return diemDanhGia;
    }

    public void setDiemDanhGia(BigDecimal diemDanhGia) {
        this.diemDanhGia = diemDanhGia;
    }

    public Integer getLuotXem() {
        return luotXem;
    }

    public void setLuotXem(Integer luotXem) {
        this.luotXem = luotXem;
    }

    public Boolean getNoiBat() {
        return noiBat;
    }

    public void setNoiBat(Boolean noiBat) {
        this.noiBat = noiBat;
    }

    public TrangThaiSanPham getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiSanPham trangThai) {
        this.trangThai = trangThai;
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

    public List<HinhAnhSanPham> getHinhAnhList() {
        return hinhAnhList;
    }

    public void setHinhAnhList(List<HinhAnhSanPham> hinhAnhList) {
        this.hinhAnhList = hinhAnhList;
    }

    public List<BienTheSanPham> getBienTheList() {
        return bienTheList;
    }

    public void setBienTheList(List<BienTheSanPham> bienTheList) {
        this.bienTheList = bienTheList;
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
        if (this.giaNiemYet == null) {
            this.giaNiemYet = java.math.BigDecimal.ZERO;
        }
        if (this.diemDanhGia == null) {
            this.diemDanhGia = java.math.BigDecimal.ZERO;
        }
        if (this.luotXem == null) {
            this.luotXem = 0;
        }
        if (this.noiBat == null) {
            this.noiBat = Boolean.FALSE;
        }
        if (this.trangThai == null) {
            this.trangThai = vn.olongtra.entity.TrangThaiSanPham.NHAP;
        }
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
