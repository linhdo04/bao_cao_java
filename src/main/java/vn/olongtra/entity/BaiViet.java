package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code bai_viet}.
 *
 * <p>Bài viết giới thiệu thương hiệu, kiến thức về trà và tin tức khuyến mại.</p>
 */
@Entity
@Table(name = "bai_viet")
public class BaiViet {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    @Column(name = "tieu_de", nullable = false, length = 250)
    private String tieuDe;

    @Column(name = "slug", nullable = false, length = 270)
    private String slug;

    @Column(name = "tom_tat", length = 500)
    private String tomTat;

    @Column(name = "noi_dung")
    private String noiDung;

    @Column(name = "anh_dai_dien", length = 255)
    private String anhDaiDien;

    /** FK → danh_muc_bai_viet.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "danh_muc_bai_viet_id")
    private DanhMucBaiViet danhMucBaiViet;

    /** FK → nguoi_dung.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "tac_gia_id")
    private NguoiDung tacGia;

    @Column(name = "luot_xem", nullable = false)
    private Integer luotXem;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiBaiViet trangThai;

    @Column(name = "ngay_dang")
    private LocalDateTime ngayDang;

    @Column(name = "ngay_tao", nullable = false)
    private LocalDateTime ngayTao;

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getTieuDe() {
        return tieuDe;
    }

    public void setTieuDe(String tieuDe) {
        this.tieuDe = tieuDe;
    }

    public String getSlug() {
        return slug;
    }

    public void setSlug(String slug) {
        this.slug = slug;
    }

    public String getTomTat() {
        return tomTat;
    }

    public void setTomTat(String tomTat) {
        this.tomTat = tomTat;
    }

    public String getNoiDung() {
        return noiDung;
    }

    public void setNoiDung(String noiDung) {
        this.noiDung = noiDung;
    }

    public String getAnhDaiDien() {
        return anhDaiDien;
    }

    public void setAnhDaiDien(String anhDaiDien) {
        this.anhDaiDien = anhDaiDien;
    }

    public DanhMucBaiViet getDanhMucBaiViet() {
        return danhMucBaiViet;
    }

    public void setDanhMucBaiViet(DanhMucBaiViet danhMucBaiViet) {
        this.danhMucBaiViet = danhMucBaiViet;
    }

    public NguoiDung getTacGia() {
        return tacGia;
    }

    public void setTacGia(NguoiDung tacGia) {
        this.tacGia = tacGia;
    }

    public Integer getLuotXem() {
        return luotXem;
    }

    public void setLuotXem(Integer luotXem) {
        this.luotXem = luotXem;
    }

    public TrangThaiBaiViet getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiBaiViet trangThai) {
        this.trangThai = trangThai;
    }

    public LocalDateTime getNgayDang() {
        return ngayDang;
    }

    public void setNgayDang(LocalDateTime ngayDang) {
        this.ngayDang = ngayDang;
    }

    public LocalDateTime getNgayTao() {
        return ngayTao;
    }

    public void setNgayTao(LocalDateTime ngayTao) {
        this.ngayTao = ngayTao;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.luotXem == null) {
            this.luotXem = 0;
        }
        if (this.trangThai == null) {
            this.trangThai = vn.olongtra.entity.TrangThaiBaiViet.NHAP;
        }
        if (this.ngayDang == null) {
            this.ngayDang = java.time.LocalDateTime.now();
        }
        if (this.ngayTao == null) {
            this.ngayTao = java.time.LocalDateTime.now();
        }
    }

}
