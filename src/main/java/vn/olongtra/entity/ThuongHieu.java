package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code thuong_hieu}.
 *
 * <p>Danh mục thương hiệu/dòng trà (Trà Olong Nguyên Bản, Cao Sơn, Thượng Hạng).</p>
 */
@Entity
@Table(name = "thuong_hieu")
public class ThuongHieu {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Integer id;

    /** Ví dụ: Trà Olong, Trà Olong Cao Sơn */
    @Column(name = "ten_thuong_hieu", nullable = false, length = 100)
    private String tenThuongHieu;

    /** Chuỗi thân thiện URL, duy nhất */
    @Column(name = "slug", nullable = false, length = 120)
    private String slug;

    @Column(name = "logo_url", length = 255)
    private String logoUrl;

    /** Vùng nguyên liệu */
    @Column(name = "xuat_xu", length = 100)
    private String xuatXu;

    @Column(name = "nam_thanh_lap")
    private Integer namThanhLap;

    /** Giới thiệu về thương hiệu */
    @Column(name = "mo_ta")
    private String moTa;

    @Column(name = "trang_thai", nullable = false)
    private Boolean trangThai;

    /** Danh sách SanPham thuộc về bản ghi này. */
    @OneToMany(mappedBy = "thuongHieu", fetch = FetchType.LAZY)
    private List<SanPham> sanPhamList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getTenThuongHieu() {
        return tenThuongHieu;
    }

    public void setTenThuongHieu(String tenThuongHieu) {
        this.tenThuongHieu = tenThuongHieu;
    }

    public String getSlug() {
        return slug;
    }

    public void setSlug(String slug) {
        this.slug = slug;
    }

    public String getLogoUrl() {
        return logoUrl;
    }

    public void setLogoUrl(String logoUrl) {
        this.logoUrl = logoUrl;
    }

    public String getXuatXu() {
        return xuatXu;
    }

    public void setXuatXu(String xuatXu) {
        this.xuatXu = xuatXu;
    }

    public Integer getNamThanhLap() {
        return namThanhLap;
    }

    public void setNamThanhLap(Integer namThanhLap) {
        this.namThanhLap = namThanhLap;
    }

    public String getMoTa() {
        return moTa;
    }

    public void setMoTa(String moTa) {
        this.moTa = moTa;
    }

    public Boolean getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(Boolean trangThai) {
        this.trangThai = trangThai;
    }

    public List<SanPham> getSanPhamList() {
        return sanPhamList;
    }

    public void setSanPhamList(List<SanPham> sanPhamList) {
        this.sanPhamList = sanPhamList;
    }
}
