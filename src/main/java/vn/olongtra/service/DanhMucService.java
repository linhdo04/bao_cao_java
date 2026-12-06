package vn.olongtra.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.DanhMuc;
import vn.olongtra.entity.DanhMucBaiViet;
import vn.olongtra.entity.ThuongHieu;
import vn.olongtra.repository.DanhMucBaiVietRepository;
import vn.olongtra.repository.DanhMucRepository;
import vn.olongtra.repository.ThuongHieuRepository;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

/**
 * Nghiệp vụ danh mục sản phẩm, thương hiệu và danh mục bài viết.
 *
 * <p>Ba loại dữ liệu này đều là bảng tra cứu nhỏ, ít thay đổi, nên gom về một
 * lớp để tầng giao diện chỉ cần phụ thuộc vào một điểm.</p>
 */
@Service
public class DanhMucService {

    private final DanhMucRepository danhMucRepository;
    private final ThuongHieuRepository thuongHieuRepository;
    private final DanhMucBaiVietRepository danhMucBaiVietRepository;

    public DanhMucService(DanhMucRepository danhMucRepository,
                          ThuongHieuRepository thuongHieuRepository,
                          DanhMucBaiVietRepository danhMucBaiVietRepository) {
        this.danhMucRepository = danhMucRepository;
        this.thuongHieuRepository = thuongHieuRepository;
        this.danhMucBaiVietRepository = danhMucBaiVietRepository;
    }

    // -------------------------------------------------------- danh mục sản phẩm

    @Transactional(readOnly = true)
    public List<DanhMuc> danhMucGoc() {
        return danhMucRepository.findByDanhMucChaIsNullAndTrangThaiTrueOrderByThuTuAsc();
    }

    @Transactional(readOnly = true)
    public List<DanhMuc> tatCaDanhMuc() {
        return danhMucRepository.findByTrangThaiTrueOrderByThuTuAsc();
    }

    /** Cây danh mục hai cấp dựng sẵn cho menu điều hướng. */
    @Transactional(readOnly = true)
    public List<DanhMuc> cayDanhMuc() {
        List<DanhMuc> goc = danhMucRepository
                .findByDanhMucChaIsNullAndTrangThaiTrueOrderByThuTuAsc();
        for (DanhMuc d : goc) {
            d.setDanhMucConList(danhMucRepository
                    .findByDanhMucChaIdAndTrangThaiTrueOrderByThuTuAsc(d.getId()));
        }
        return goc;
    }

    @Transactional(readOnly = true)
    public Optional<DanhMuc> danhMucTheoSlug(String slug) {
        return danhMucRepository.findBySlug(slug);
    }

    @Transactional(readOnly = true)
    public Optional<DanhMuc> danhMucTheoId(Integer id) {
        return danhMucRepository.findById(id);
    }

    /** Danh mục cùng các danh mục con — dùng để lọc sản phẩm theo cả cây. */
    @Transactional(readOnly = true)
    public List<Integer> idCuaCay(Integer danhMucId) {
        List<Integer> ds = new ArrayList<>();
        ds.add(danhMucId);
        for (DanhMuc con : danhMucRepository
                .findByDanhMucChaIdAndTrangThaiTrueOrderByThuTuAsc(danhMucId)) {
            ds.add(con.getId());
        }
        return ds;
    }

    // ------------------------------------------------------------ thương hiệu

    @Transactional(readOnly = true)
    public List<ThuongHieu> thuongHieuDangBan() {
        return thuongHieuRepository.findByTrangThaiTrueOrderByIdAsc();
    }

    @Transactional(readOnly = true)
    public Optional<ThuongHieu> thuongHieuTheoSlug(String slug) {
        return thuongHieuRepository.findBySlug(slug);
    }

    @Transactional(readOnly = true)
    public Optional<ThuongHieu> thuongHieuTheoId(Integer id) {
        return thuongHieuRepository.findById(id);
    }

    // -------------------------------------------------------- danh mục bài viết

    @Transactional(readOnly = true)
    public List<DanhMucBaiViet> danhMucBaiViet() {
        return danhMucBaiVietRepository.findByTrangThaiTrueOrderByThuTuAsc();
    }
}
