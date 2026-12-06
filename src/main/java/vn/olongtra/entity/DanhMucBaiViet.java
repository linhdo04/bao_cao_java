package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code danh_muc_bai_viet}.
 *
 * <p>Danh mục phân loại bài viết giới thiệu (thương hiệu, kiến thức, tin tức).</p>
 */
@Entity
@Table(name = "danh_muc_bai_viet")
public class DanhMucBaiViet {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Integer id;

    @Column(name = "ten", nullable = false, length = 100)
    private String ten;

    @Column(name = "slug", nullable = false, length = 120)
    private String slug;

    @Column(name = "mo_ta", length = 500)
    private String moTa;

    @Column(name = "thu_tu", nullable = false)
    private Integer thuTu;

    @Column(name = "trang_thai", nullable = false)
    private Boolean trangThai;

    /** Danh sách BaiViet thuộc về bản ghi này. */
    @OneToMany(mappedBy = "danhMucBaiViet", fetch = FetchType.LAZY)
    private List<BaiViet> baiVietList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getTen() {
        return ten;
    }

    public void setTen(String ten) {
        this.ten = ten;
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

    public List<BaiViet> getBaiVietList() {
        return baiVietList;
    }

    public void setBaiVietList(List<BaiViet> baiVietList) {
        this.baiVietList = baiVietList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.thuTu == null) {
            this.thuTu = 0;
        }
    }

}
