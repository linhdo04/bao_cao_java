package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.ThuongHieu;

/**
 * Repository truy vấn bảng {@code thuong_hieu}.
 *
 * <p>Danh mục thương hiệu/dòng trà (Trà Olong Nguyên Bản, Cao Sơn, Thượng Hạng).</p>
 */
@Repository
public interface ThuongHieuRepository extends JpaRepository<ThuongHieu, Integer> {

    List<ThuongHieu> findByTrangThaiTrueOrderByIdAsc();

    Optional<ThuongHieu> findBySlug(String slug);
}
