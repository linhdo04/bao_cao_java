package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.Optional;
import vn.olongtra.entity.VaiTro;

/**
 * Repository truy vấn bảng {@code vai_tro}.
 *
 * <p>Lưu danh mục vai trò (phân quyền) của người dùng trong hệ thống.</p>
 */
@Repository
public interface VaiTroRepository extends JpaRepository<VaiTro, Integer> {

    Optional<VaiTro> findByMaVaiTro(String maVaiTro);
}
