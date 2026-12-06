package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import vn.olongtra.entity.LienHe;
import vn.olongtra.entity.TrangThaiLienHe;

/**
 * Repository truy vấn bảng {@code lien_he}.
 *
 * <p>Ý kiến/góp ý của khách hàng gửi qua biểu mẫu liên hệ.</p>
 */
@Repository
public interface LienHeRepository extends JpaRepository<LienHe, Long> {

    Page<LienHe> findAllByOrderByNgayGuiDesc(Pageable pageable);

    Page<LienHe> findByTrangThaiOrderByNgayGuiDesc(TrangThaiLienHe trangThai, Pageable pageable);
}
