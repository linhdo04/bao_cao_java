package vn.olongtra.dto;

import java.math.BigDecimal;

import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiSanPham;

/**
 * Dữ liệu biểu mẫu thêm/sửa sản phẩm trong khu quản trị.
 *
 * <p>Dùng thay cho việc bind thẳng vào entity để không cho phép gửi lên những
 * trường mà người dùng không được sửa (điểm đánh giá, lượt xem, ngày tạo,
 * danh sách ảnh…).</p>
 */
public class SanPhamForm {

    /** Bỏ trống khi thêm mới — hệ thống tự sinh theo tiền tố OL-. */
    private String maSanPham;

    private String tenSanPham;

    /** Bỏ trống thì tự sinh từ tên sản phẩm. */
    private String slug;

    private Integer danhMucId;

    private Integer thuongHieuId;

    private String moTaNgan;

    private String moTaChiTiet;

    private String thanhPhan;

    private String huongVi;

    private String xuatXu;

    private String quyCachDongGoi;

    private String huongDanBaoQuan;

    private String nhietDoPha;

    private BigDecimal giaNiemYet;

    private boolean noiBat;

    private TrangThaiSanPham trangThai = TrangThaiSanPham.DANG_BAN;

    /** Nạp sẵn dữ liệu của bản ghi đang sửa vào biểu mẫu. */
    public static SanPhamForm tu(SanPham sp) {
        SanPhamForm f = new SanPhamForm();
        f.maSanPham = sp.getMaSanPham();
        f.tenSanPham = sp.getTenSanPham();
        f.slug = sp.getSlug();
        f.danhMucId = sp.getDanhMuc() == null ? null : sp.getDanhMuc().getId();
        f.thuongHieuId = sp.getThuongHieu() == null ? null : sp.getThuongHieu().getId();
        f.moTaNgan = sp.getMoTaNgan();
        f.moTaChiTiet = sp.getMoTaChiTiet();
        f.thanhPhan = sp.getThanhPhan();
        f.huongVi = sp.getHuongVi();
        f.xuatXu = sp.getXuatXu();
        f.quyCachDongGoi = sp.getQuyCachDongGoi();
        f.huongDanBaoQuan = sp.getHuongDanBaoQuan();
        f.nhietDoPha = sp.getNhietDoPha();
        f.giaNiemYet = sp.getGiaNiemYet();
        f.noiBat = Boolean.TRUE.equals(sp.getNoiBat());
        f.trangThai = sp.getTrangThai();
        return f;
    }

    // ------------------------------------------------------- getter / setter

    public String getMaSanPham() {
        return maSanPham;
    }

    public void setMaSanPham(String maSanPham) {
        this.maSanPham = maSanPham;
    }

    public String getTenSanPham() {
        return tenSanPham;
    }

    public void setTenSanPham(String tenSanPham) {
        this.tenSanPham = tenSanPham;
    }

    public String getSlug() {
        return slug;
    }

    public void setSlug(String slug) {
        this.slug = slug;
    }

    public Integer getDanhMucId() {
        return danhMucId;
    }

    public void setDanhMucId(Integer danhMucId) {
        this.danhMucId = danhMucId;
    }

    public Integer getThuongHieuId() {
        return thuongHieuId;
    }

    public void setThuongHieuId(Integer thuongHieuId) {
        this.thuongHieuId = thuongHieuId;
    }

    public String getMoTaNgan() {
        return moTaNgan;
    }

    public void setMoTaNgan(String moTaNgan) {
        this.moTaNgan = moTaNgan;
    }

    public String getMoTaChiTiet() {
        return moTaChiTiet;
    }

    public void setMoTaChiTiet(String moTaChiTiet) {
        this.moTaChiTiet = moTaChiTiet;
    }

    public String getThanhPhan() {
        return thanhPhan;
    }

    public void setThanhPhan(String thanhPhan) {
        this.thanhPhan = thanhPhan;
    }

    public String getHuongVi() {
        return huongVi;
    }

    public void setHuongVi(String huongVi) {
        this.huongVi = huongVi;
    }

    public String getXuatXu() {
        return xuatXu;
    }

    public void setXuatXu(String xuatXu) {
        this.xuatXu = xuatXu;
    }

    public String getQuyCachDongGoi() {
        return quyCachDongGoi;
    }

    public void setQuyCachDongGoi(String quyCachDongGoi) {
        this.quyCachDongGoi = quyCachDongGoi;
    }

    public String getHuongDanBaoQuan() {
        return huongDanBaoQuan;
    }

    public void setHuongDanBaoQuan(String huongDanBaoQuan) {
        this.huongDanBaoQuan = huongDanBaoQuan;
    }

    public String getNhietDoPha() {
        return nhietDoPha;
    }

    public void setNhietDoPha(String nhietDoPha) {
        this.nhietDoPha = nhietDoPha;
    }

    public BigDecimal getGiaNiemYet() {
        return giaNiemYet;
    }

    public void setGiaNiemYet(BigDecimal giaNiemYet) {
        this.giaNiemYet = giaNiemYet;
    }

    public boolean isNoiBat() {
        return noiBat;
    }

    public void setNoiBat(boolean noiBat) {
        this.noiBat = noiBat;
    }

    public TrangThaiSanPham getTrangThai() {
        return trangThai;
    }

    public void setTrangThai(TrangThaiSanPham trangThai) {
        this.trangThai = trangThai;
    }
}
