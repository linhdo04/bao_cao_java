package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.AnhGiaoDien;
import vn.olongtra.entity.NhomAnhGiaoDien;

/**
 * Repository truy vấn bảng {@code anh_giao_dien}.
 *
 * <p>Vị trí ảnh được tra theo {@code maViTri} — một khoá kỹ thuật cố định nên
 * dùng {@link Optional} thay vì ném lỗi khi thiếu.</p>
 */
@Repository
public interface AnhGiaoDienRepository extends JpaRepository<AnhGiaoDien, Integer> {

    Optional<AnhGiaoDien> findByMaViTri(String maViTri);

    List<AnhGiaoDien> findAllByOrderByNhomAscThuTuAsc();

    List<AnhGiaoDien> findByNhomOrderByThuTuAsc(NhomAnhGiaoDien nhom);
}
