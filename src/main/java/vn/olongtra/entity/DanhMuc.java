package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code danh_muc}.
 *
 * <p>Danh mục sản phẩm phân cấp (tự tham chiếu qua danh_muc_cha_id).</p>
 */
@Entity
@Table(name = "danh_muc")
public class DanhMuc {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Integer id;

    /** FK → danh_muc.id; Danh mục cấp trên (NULL nếu là gốc) */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "danh_muc_cha_id")
    private DanhMuc danhMucCha;

    @Column(name = "ten_danh_muc", nullable = false, length = 100)
    private String tenDanhMuc;

    @Column(name = "slug", nullable = false, length = 120)
    private String slug;

    @Column(name = "mo_ta", length = 500)
    private String moTa;

    /** Thứ tự hiển thị */
    @Column(name = "thu_tu", nullable = false)
    private Integer thuTu;

    @Column(name = "trang_thai", nullable = false)
    private Boolean trangThai;

    /** Danh sách SanPham thuộc về bản ghi này. */
    @OneToMany(mappedBy = "danhMuc", fetch = FetchType.LAZY)
    private List<SanPham> sanPhamList = new ArrayList<>();

    /** Danh sách DanhMuc thuộc về bản ghi này. */
    @OneToMany(mappedBy = "danhMucCha", fetch = FetchType.LAZY)
    private List<DanhMuc> danhMucConList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public DanhMuc getDanhMucCha() {
        return danhMucCha;
    }

    public void setDanhMucCha(DanhMuc danhMucCha) {
        this.danhMucCha = danhMucCha;
    }

    public String getTenDanhMuc() {
        return tenDanhMuc;
    }

    public void setTenDanhMuc(String tenDanhMuc) {
        this.tenDanhMuc = tenDanhMuc;
    }

    public String getSlug() {
        return slug;
    }

    public void setSlug(String slug) {
        this.slug = slug;
    }

    public String getMoTa() {
        return moTa;
    }

    public void setMoTa(String moTa) {
        this.moTa = moTa;
    }

    public Integer getThuTu() {
        return thuTu;
    }

    public void setThuTu(Integer thuTu) {
        this.thuTu = thuTu;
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

    public List<DanhMuc> getDanhMucConList() {
        return danhMucConList;
    }

    public void setDanhMucConList(List<DanhMuc> danhMucConList) {
        this.danhMucConList = danhMucConList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.thuTu == null) {
            this.thuTu = 0;
        }
    }

}
