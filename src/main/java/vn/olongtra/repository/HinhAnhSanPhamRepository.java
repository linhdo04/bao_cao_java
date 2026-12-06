package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.HinhAnhSanPham;

/**
 * Repository truy vấn bảng {@code hinh_anh_san_pham}.
 *
 * <p>Danh sách ảnh của sản phẩm, có một ảnh được đánh dấu là ảnh chính.</p>
 */
@Repository
public interface HinhAnhSanPhamRepository extends JpaRepository<HinhAnhSanPham, Long> {

    List<HinhAnhSanPham> findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(Long sanPhamId);

    Optional<HinhAnhSanPham> findFirstBySanPhamIdAndLaAnhChinhTrue(Long sanPhamId);
}
