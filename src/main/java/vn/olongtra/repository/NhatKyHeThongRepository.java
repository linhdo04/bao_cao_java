package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import vn.olongtra.entity.NhatKyHeThong;

/**
 * Repository truy vấn bảng {@code nhat_ky_he_thong}.
 *
 * <p>Nhật ký thao tác của người dùng trên hệ thống (phục vụ truy vết).</p>
 */
@Repository
public interface NhatKyHeThongRepository extends JpaRepository<NhatKyHeThong, Long> {

    Page<NhatKyHeThong> findAllByOrderByThoiGianDesc(Pageable pageable);
}
