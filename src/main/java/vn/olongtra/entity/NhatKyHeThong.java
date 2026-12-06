package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code nhat_ky_he_thong}.
 *
 * <p>Nhật ký thao tác của người dùng trên hệ thống (phục vụ truy vết).</p>
 */
@Entity
@Table(name = "nhat_ky_he_thong")
public class NhatKyHeThong {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    /** FK → nguoi_dung.id */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "nguoi_dung_id")
    private NguoiDung nguoiDung;

    /** THEM, SUA, XOA, DANG_NHAP... */
    @Column(name = "hanh_dong", nullable = false, length = 50)
    private String hanhDong;

    @Column(name = "bang_tac_dong", length = 50)
    private String bangTacDong;

    @Column(name = "khoa_chinh", length = 50)
    private String khoaChinh;

    @Column(name = "du_lieu_cu")
    private String duLieuCu;

    @Column(name = "du_lieu_moi")
    private String duLieuMoi;

    @Column(name = "dia_chi_ip", length = 45)
    private String diaChiIp;

    @Column(name = "thoi_gian", nullable = false)
    private LocalDateTime thoiGian;

    // ------------------------------------------------------- getter / setter

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public NguoiDung getNguoiDung() {
        return nguoiDung;
    }

    public void setNguoiDung(NguoiDung nguoiDung) {
        this.nguoiDung = nguoiDung;
    }

    public String getHanhDong() {
        return hanhDong;
    }

    public void setHanhDong(String hanhDong) {
        this.hanhDong = hanhDong;
    }

    public String getBangTacDong() {
        return bangTacDong;
    }

    public void setBangTacDong(String bangTacDong) {
        this.bangTacDong = bangTacDong;
    }

    public String getKhoaChinh() {
        return khoaChinh;
    }

    public void setKhoaChinh(String khoaChinh) {
        this.khoaChinh = khoaChinh;
    }

    public String getDuLieuCu() {
        return duLieuCu;
    }

    public void setDuLieuCu(String duLieuCu) {
        this.duLieuCu = duLieuCu;
    }

    public String getDuLieuMoi() {
        return duLieuMoi;
    }

    public void setDuLieuMoi(String duLieuMoi) {
        this.duLieuMoi = duLieuMoi;
    }

    public String getDiaChiIp() {
        return diaChiIp;
    }

    public void setDiaChiIp(String diaChiIp) {
        this.diaChiIp = diaChiIp;
    }

    public LocalDateTime getThoiGian() {
        return thoiGian;
    }

    public void setThoiGian(LocalDateTime thoiGian) {
        this.thoiGian = thoiGian;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.thoiGian == null) {
            this.thoiGian = java.time.LocalDateTime.now();
        }
    }

}
