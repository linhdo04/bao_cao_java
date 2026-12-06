package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.DanhMucBaiViet;

/**
 * Repository truy vấn bảng {@code danh_muc_bai_viet}.
 *
 * <p>Danh mục phân loại bài viết giới thiệu (thương hiệu, kiến thức, tin tức).</p>
 */
@Repository
public interface DanhMucBaiVietRepository extends JpaRepository<DanhMucBaiViet, Integer> {

    List<DanhMucBaiViet> findByTrangThaiTrueOrderByThuTuAsc();

    Optional<DanhMucBaiViet> findBySlug(String slug);
}
