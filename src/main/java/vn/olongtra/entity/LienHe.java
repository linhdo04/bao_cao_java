package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code lien_he}.
 *
 * <p>Ý kiến/góp ý của khách hàng gửi qua biểu mẫu liên hệ.</p>
 */
@Entity
@Table(name = "lien_he")
public class LienHe {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Long id;

    @Column(name = "ho_ten", nullable = false, length = 100)
    private String hoTen;

    @Column(name = "email", nullable = false, length = 150)
    private String email;

    @Column(name = "so_dien_thoai", length = 15)
    private String soDienThoai;

    @Column(name = "chu_de", nullable = false, length = 200)
    private String chuDe;

    @Column(name = "noi_dung", nullable = false)
    private String noiDung;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiLienHe trangThai;

    @Column(name = "ngay_gui", nullable = false)
    private LocalDateTime ngayGui;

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

    public String getChuDe() {
        return chuDe;
    }

    public void setChuDe(String chuDe) {
        this.chuDe = chuDe;
    }

    public String getNoiDung() {
        return noiDung;
    }

    public void setNoiDung(String noiDung) {
        this.noiDung = noiDung;
    }

    public TrangThaiLienHe getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiLienHe trangThai) {
        this.trangThai = trangThai;
    }

    public LocalDateTime getNgayGui() {
        return ngayGui;
    }

    public void setNgayGui(LocalDateTime ngayGui) {
        this.ngayGui = ngayGui;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.trangThai == null) {
            this.trangThai = vn.olongtra.entity.TrangThaiLienHe.MOI;
        }
        if (this.ngayGui == null) {
            this.ngayGui = java.time.LocalDateTime.now();
        }
    }

}
