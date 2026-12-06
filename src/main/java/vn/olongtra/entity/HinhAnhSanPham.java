package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code hinh_anh_san_pham}.
 *
 * <p>Danh sách ảnh của sản phẩm, có một ảnh được đánh dấu là ảnh chính.</p>
 */
@Entity
@Table(name = "hinh_anh_san_pham")
public class HinhAnhSanPham {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → san_pham.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "san_pham_id")
    private SanPham sanPham;

    @Column(name = "duong_dan", nullable = false, length = 255)
    private String duongDan;

    /** Mô tả ảnh phục vụ SEO/trợ năng */
    @Column(name = "alt_text", length = 200)
    private String altText;

    @Column(name = "la_anh_chinh", nullable = false)
    private Boolean laAnhChinh;

    @Column(name = "thu_tu", nullable = false)
    private Integer thuTu;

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

    public Boolean getLaAnhChinh() {
        return laAnhChinh;
    }

    public void setLaAnhChinh(Boolean laAnhChinh) {
        this.laAnhChinh = laAnhChinh;
    }

    public Integer getThuTu() {
        return thuTu;
    }

    public void setThuTu(Integer thuTu) {
        this.thuTu = thuTu;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.laAnhChinh == null) {
            this.laAnhChinh = Boolean.FALSE;
        }
        if (this.thuTu == null) {
            this.thuTu = 0;
        }
    }

}
