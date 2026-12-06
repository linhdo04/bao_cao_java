package vn.olongtra.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

/**
 * Entity ánh xạ bảng {@code anh_giao_dien}.
 *
 * <p>Mỗi bản ghi giữ chỗ cho một ảnh trên giao diện (ảnh bìa trang chủ, ảnh
 * khối sứ mệnh, bản đồ showroom, ảnh trang đăng nhập…). Template không ghi
 * cứng đường dẫn mà tra theo {@code maViTri}: có ảnh do quản trị viên tải lên
 * thì dùng, chưa có thì quay về ảnh mặc định đóng gói sẵn trong classpath.</p>
 *
 * <p>Cách làm này giữ được hai yêu cầu cùng lúc: quản trị viên đổi ảnh không
 * phải sửa mã nguồn, mà cơ sở dữ liệu dựng mới từ script vẫn có ảnh hiển thị
 * ngay nhờ giá trị dự phòng.</p>
 */
@Entity
@Table(name = "anh_giao_dien")
public class AnhGiaoDien {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Integer id;

    /** Khoá kỹ thuật cố định mà template tra cứu, ví dụ {@code trang-chu-hero}. */
    @Column(name = "ma_vi_tri", nullable = false, length = 50)
    private String maViTri;

    /** Nhãn tiếng Việt hiển thị ở trang quản trị ảnh. */
    @Column(name = "ten_vi_tri", nullable = false, length = 150)
    private String tenViTri;

    /** Nhóm giao diện: TRANG_CHU, GIOI_THIEU, LIEN_HE, XAC_THUC. */
    @Enumerated(EnumType.STRING)
    @Column(name = "nhom", nullable = false, length = 30)
    private NhomAnhGiaoDien nhom;

    /** Đường dẫn công khai; {@code null} nghĩa là dùng ảnh mặc định. */
    @Column(name = "duong_dan", length = 255)
    private String duongDan;

    /** Mô tả ảnh phục vụ SEO/trợ năng, cũng là nội dung thuộc tính {@code alt}. */
    @Column(name = "alt_text", length = 200)
    private String altText;

    /** Gợi ý kích thước hiển thị cho người tải ảnh lên. */
    @Column(name = "ghi_chu", length = 255)
    private String ghiChu;

    @Column(name = "thu_tu", nullable = false)
    private Integer thuTu;

    @Column(name = "ngay_cap_nhat", nullable = false)
    private LocalDateTime ngayCapNhat;

    // ------------------------------------------------------- getter / setter

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getMaViTri() {
        return maViTri;
    }

    public void setMaViTri(String maViTri) {
        this.maViTri = maViTri;
    }

    public String getTenViTri() {
        return tenViTri;
    }

    public void setTenViTri(String tenViTri) {
        this.tenViTri = tenViTri;
    }

    public NhomAnhGiaoDien getNhom() {
        return nhom;
    }

    public void setNhom(NhomAnhGiaoDien nhom) {
        this.nhom = nhom;
    }

    public String getDuongDan() {
        return duongDan;
    }

    public void setDuongDan(String duongDan) {
        this.duongDan = duongDan;
    }

    public String getAltText() {
        return altText;
    }

    public void setAltText(String altText) {
        this.altText = altText;
    }

    public String getGhiChu() {
        return ghiChu;
    }

    public void setGhiChu(String ghiChu) {
        this.ghiChu = ghiChu;
    }

    public Integer getThuTu() {
        return thuTu;
    }

    public void setThuTu(Integer thuTu) {
        this.thuTu = thuTu;
    }

    public LocalDateTime getNgayCapNhat() {
        return ngayCapNhat;
    }

    public void setNgayCapNhat(LocalDateTime ngayCapNhat) {
        this.ngayCapNhat = ngayCapNhat;
    }

    /** Đã có ảnh riêng hay còn dùng ảnh mặc định. */
    public boolean isCoAnh() {
        return this.duongDan != null && !this.duongDan.isBlank();
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @PrePersist
    void dienMacDinh() {
        if (this.thuTu == null) {
            this.thuTu = 0;
        }
        if (this.ngayCapNhat == null) {
            this.ngayCapNhat = LocalDateTime.now();
        }
    }
}
