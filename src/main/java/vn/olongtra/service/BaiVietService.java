package vn.olongtra.service;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.TrangThaiBaiViet;
import vn.olongtra.repository.BaiVietRepository;

import java.util.List;
import java.util.Optional;

/**
 * Nghiệp vụ bài viết: tin tức, kiến thức về trà, câu chuyện thương hiệu.
 */
@Service
public class BaiVietService {

    private final BaiVietRepository baiVietRepository;

    public BaiVietService(BaiVietRepository baiVietRepository) {
        this.baiVietRepository = baiVietRepository;
    }

    @Transactional(readOnly = true)
    public Page<BaiViet> danhSach(int trang, int kichThuoc) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc);
        return baiVietRepository.findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet.DA_DANG, pageable);
    }

    @Transactional(readOnly = true)
    public Page<BaiViet> theoDanhMuc(Integer danhMucId, int trang, int kichThuoc) {
        Pageable pageable = PageRequest.of(Math.max(trang, 0), kichThuoc);
        return baiVietRepository.findByDanhMucBaiVietIdAndTrangThaiOrderByNgayDangDesc(
                danhMucId, TrangThaiBaiViet.DA_DANG, pageable);
    }

    @Transactional(readOnly = true)
    public Optional<BaiViet> theoSlug(String slug) {
        return baiVietRepository.findBySlugAndTrangThai(slug, TrangThaiBaiViet.DA_DANG);
    }

    @Transactional(readOnly = true)
    public List<BaiViet> baiVietMoiNhat() {
        return baiVietRepository.findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet.DA_DANG);
    }

    @Transactional(readOnly = true)
    public List<BaiViet> lienQuan(Long id) {
        return baiVietRepository.findTop3ByTrangThaiAndIdNotOrderByNgayDangDesc(
                TrangThaiBaiViet.DA_DANG, id);
    }

    @Transactional
    public void tangLuotXem(Long id) {
        baiVietRepository.findById(id).ifPresent(bv -> {
            int cu = bv.getLuotXem() == null ? 0 : bv.getLuotXem();
            bv.setLuotXem(cu + 1);
        });
    }
}
