package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.DanhMuc;

/**
 * Repository truy vấn bảng {@code danh_muc}.
 *
 * <p>Danh mục sản phẩm phân cấp (tự tham chiếu qua danh_muc_cha_id).</p>
 */
@Repository
public interface DanhMucRepository extends JpaRepository<DanhMuc, Integer> {

    List<DanhMuc> findByTrangThaiTrueOrderByThuTuAsc();

    List<DanhMuc> findByDanhMucChaIsNullAndTrangThaiTrueOrderByThuTuAsc();

    List<DanhMuc> findByDanhMucChaIdAndTrangThaiTrueOrderByThuTuAsc(Integer danhMucChaId);

    Optional<DanhMuc> findBySlug(String slug);

    List<DanhMuc> findAllByOrderByThuTuAsc();
}
