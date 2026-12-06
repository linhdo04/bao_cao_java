package vn.olongtra.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Entity ánh xạ bảng {@code vai_tro}.
 *
 * <p>Lưu danh mục vai trò (phân quyền) của người dùng trong hệ thống.</p>
 */
@Entity
@Table(name = "vai_tro")
public class VaiTro {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id", nullable = false)
    private Integer id;

    /** Mã vai trò: ADMIN, NHANVIEN, KHACHHANG */
    @Column(name = "ma_vai_tro", nullable = false, length = 20)
    private String maVaiTro;

    /** Tên hiển thị của vai trò */
    @Column(name = "ten_vai_tro", nullable = false, length = 50)
    private String tenVaiTro;

    /** Mô tả quyền hạn của vai trò */
    @Column(name = "mo_ta", length = 255)
    private String moTa;

    @Column(name = "ngay_tao", nullable = false)
    private LocalDateTime ngayTao;

    /** Danh sách NguoiDung thuộc về bản ghi này. */
    @OneToMany(mappedBy = "vaiTro", fetch = FetchType.LAZY)
    private List<NguoiDung> nguoiDungList = new ArrayList<>();

    // ------------------------------------------------------- getter / setter

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getMaVaiTro() {
        return maVaiTro;
    }

    public void setMaVaiTro(String maVaiTro) {
        this.maVaiTro = maVaiTro;
    }

    public String getTenVaiTro() {
        return tenVaiTro;
    }

    public void setTenVaiTro(String tenVaiTro) {
        this.tenVaiTro = tenVaiTro;
    }

    public String getMoTa() {
        return moTa;
    }

    public void setMoTa(String moTa) {
        this.moTa = moTa;
    }

    public LocalDateTime getNgayTao() {
        return ngayTao;
    }

    public void setNgayTao(LocalDateTime ngayTao) {
        this.ngayTao = ngayTao;
    }

    public List<NguoiDung> getNguoiDungList() {
        return nguoiDungList;
    }

    public void setNguoiDungList(List<NguoiDung> nguoiDungList) {
        this.nguoiDungList = nguoiDungList;
    }

    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
        if (this.ngayTao == null) {
            this.ngayTao = java.time.LocalDateTime.now();
        }
    }

}
