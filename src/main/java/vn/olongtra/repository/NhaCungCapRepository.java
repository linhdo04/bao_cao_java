package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import vn.olongtra.entity.NhaCungCap;

/**
 * Repository truy vấn bảng {@code nha_cung_cap}.
 *
 * <p>Danh mục nhà cung cấp/đối tác cung ứng nguyên liệu trà.</p>
 */
@Repository
public interface NhaCungCapRepository extends JpaRepository<NhaCungCap, Integer> {

    List<NhaCungCap> findByTrangThaiTrueOrderByIdAsc();
}
