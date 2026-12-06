package vn.olongtra.dto;

import vn.olongtra.entity.BaiViet;

/**
 * Dữ liệu biểu mẫu thêm/sửa bài viết trong khu quản trị.
 *
 * <p>Không bind thẳng vào entity để tránh người dùng sửa được lượt xem,
 * tác giả hay ngày tạo.</p>
 */
public class BaiVietForm {

    private String tieuDe;

    /** Bỏ trống thì tự sinh từ tiêu đề. */
    private String slug;

    private String tomTat;

    private String noiDung;

    private String anhDaiDien;

    private Integer danhMucBaiVietId;

    /** Nạp sẵn dữ liệu của bản ghi đang sửa vào biểu mẫu. */
    public static BaiVietForm tu(BaiViet bv) {
        BaiVietForm f = new BaiVietForm();
        f.tieuDe = bv.getTieuDe();
        f.slug = bv.getSlug();
        f.tomTat = bv.getTomTat();
        f.noiDung = bv.getNoiDung();
        f.anhDaiDien = bv.getAnhDaiDien();
        f.danhMucBaiVietId = bv.getDanhMucBaiViet() == null ? null : bv.getDanhMucBaiViet().getId();
        return f;
    }

    // ------------------------------------------------------- getter / setter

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

    public Integer getDanhMucBaiVietId() {
        return danhMucBaiVietId;
    }

    public void setDanhMucBaiVietId(Integer danhMucBaiVietId) {
        this.danhMucBaiVietId = danhMucBaiVietId;
    }
}
