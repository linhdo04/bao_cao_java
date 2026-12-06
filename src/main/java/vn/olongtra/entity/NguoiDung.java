package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code nguoi_dung}.
 *
 * <p>Lưu tài khoản của toàn bộ người dùng: quản trị viên, nhân viên và khách hàng.</p>
 */
@Entity
@Table(name = "nguoi_dung")
public class NguoiDung {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** Họ và tên đầy đủ */
    @Column(name = "ho_ten", nullable = false, length = 100)
    private String hoTen;

    /** Email đăng nhập, duy nhất */
    @Column(name = "email", nullable = false, length = 150)
    private String email;

    /** Số điện thoại liên hệ */
    @Column(name = "so_dien_thoai", length = 15)
    private String soDienThoai;

    /** Mật khẩu đã băm bằng BCrypt, không bao giờ lưu bản rõ */
    @Column(name = "mat_khau", nullable = false, length = 255)
    private String matKhau;

    @Enumerated(EnumType.STRING)
    @Column(name = "gioi_tinh")
    private GioiTinh gioiTinh;

    @Column(name = "ngay_sinh")
    private LocalDate ngaySinh;

    /** Đường dẫn ảnh đại diện */
    @Column(name = "anh_dai_dien", length = 255)
    private String anhDaiDien;

    /** FK → vai_tro.id; FK → vai_tro.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "vai_tro_id")
    private VaiTro vaiTro;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiNguoiDung trangThai;

    @Column(name = "email_da_xac_thuc", nullable = false)
    private Boolean emailDaXacThuc;

    @Column(name = "lan_dang_nhap_cuoi")
    private LocalDateTime lanDangNhapCuoi;

    @Column(name = "ngay_tao", nullable = false)
    private LocalDateTime ngayTao;

    @Column(name = "ngay_cap_nhat", nullable = false)
    private LocalDateTime ngayCapNhat;

    /** Danh sách DiaChiGiaoHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "nguoiDung", fetch = FetchType.LAZY)
    private List<DiaChiGiaoHang> diaChiList = new ArrayList<>();

    /** Danh sách DonHang thuộc về bản ghi này. */
    @OneToMany(mappedBy = "nguoiDung", fetch = FetchType.LAZY)
    private List<DonHang> donHangList = new ArrayList<>();

    /** Danh sách DanhGia thuộc về bản ghi này. */
    @OneToMany(mappedBy = "nguoiDung", fetch = FetchType.LAZY)
    private List<DanhGia> danhGiaList = new ArrayList<>();

    /** Danh sách BaiViet thuộc về bản ghi này. */
    @OneToMany(mappedBy = "tacGia", fetch = FetchType.LAZY)
    private List<BaiViet> baiVietList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getHoTen() {
        return hoTen;
    }

    public void setHoTen(String hoTen) {
        this.hoTen = hoTen;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getSoDienThoai() {
        return soDienThoai;
    }

    public void setSoDienThoai(String soDienThoai) {
        this.soDienThoai = soDienThoai;
    }

    public String getMatKhau() {
        return matKhau;
    }

    public void setMatKhau(String matKhau) {
        this.matKhau = matKhau;
    }

    public GioiTinh getGioiTinh() {
        return gioiTinh;
    }

    public void setGioiTinh(GioiTinh gioiTinh) {
        this.gioiTinh = gioiTinh;
    }

    public LocalDate getNgaySinh() {
        return ngaySinh;
    }

    public void setNgaySinh(LocalDate ngaySinh) {
        this.ngaySinh = ngaySinh;
    }

    public String getAnhDaiDien() {
        return anhDaiDien;
    }

    public void setAnhDaiDien(String anhDaiDien) {
        this.anhDaiDien = anhDaiDien;
    }

    public VaiTro getVaiTro() {
        return vaiTro;
    }

    public void setVaiTro(VaiTro vaiTro) {
        this.vaiTro = vaiTro;
    }

    public TrangThaiNguoiDung getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiNguoiDung trangThai) {
        this.trangThai = trangThai;
    }

    public Boolean getEmailDaXacThuc() {
        return emailDaXacThuc;
    }

    public void setEmailDaXacThuc(Boolean emailDaXacThuc) {
        this.emailDaXacThuc = emailDaXacThuc;
    }

    public LocalDateTime getLanDangNhapCuoi() {
        return lanDangNhapCuoi;
    }

    public void setLanDangNhapCuoi(LocalDateTime lanDangNhapCuoi) {
        this.lanDangNhapCuoi = lanDangNhapCuoi;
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

    public List<DiaChiGiaoHang> getDiaChiList() {
        return diaChiList;
    }

    public void setDiaChiList(List<DiaChiGiaoHang> diaChiList) {
        this.diaChiList = diaChiList;
    }

    public List<DonHang> getDonHangList() {
        return donHangList;
    }

    public void setDonHangList(List<DonHang> donHangList) {
        this.donHangList = donHangList;
    }

    public List<DanhGia> getDanhGiaList() {
        return danhGiaList;
    }

    public void setDanhGiaList(List<DanhGia> danhGiaList) {
        this.danhGiaList = danhGiaList;
    }

    public List<BaiViet> getBaiVietList() {
        return baiVietList;
    }

    public void setBaiVietList(List<BaiViet> baiVietList) {
        this.baiVietList = baiVietList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.trangThai == null) {
            this.trangThai = vn.olongtra.entity.TrangThaiNguoiDung.HOAT_DONG;
        }
        if (this.emailDaXacThuc == null) {
            this.emailDaXacThuc = Boolean.FALSE;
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
