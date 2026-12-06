package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.BaiViet;
import vn.olongtra.entity.TrangThaiBaiViet;

/**
 * Repository truy vấn bảng {@code bai_viet}.
 *
 * <p>Bài viết giới thiệu thương hiệu, kiến thức về trà và tin tức khuyến mại.</p>
 */
@Repository
public interface BaiVietRepository extends JpaRepository<BaiViet, Long> {

    Optional<BaiViet> findBySlugAndTrangThai(String slug, TrangThaiBaiViet trangThai);

    Optional<BaiViet> findBySlug(String slug);

    Page<BaiViet> findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet trangThai, Pageable pageable);

    Page<BaiViet> findByDanhMucBaiVietIdAndTrangThaiOrderByNgayDangDesc(Integer danhMucId, TrangThaiBaiViet trangThai, Pageable pageable);

    List<BaiViet> findTop3ByTrangThaiAndIdNotOrderByNgayDangDesc(TrangThaiBaiViet trangThai, Long id);

    List<BaiViet> findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet trangThai);

    boolean existsBySlug(String slug);
}
