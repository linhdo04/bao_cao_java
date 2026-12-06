package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import vn.olongtra.entity.LichSuTrangThaiDonHang;
import vn.olongtra.entity.TrangThaiDonHang;

/**
 * Repository truy vấn bảng {@code lich_su_trang_thai_don_hang}.
 *
 * <p>Lịch sử thay đổi trạng thái của đơn hàng (audit trail).</p>
 */
@Repository
public interface LichSuTrangThaiDonHangRepository extends JpaRepository<LichSuTrangThaiDonHang, Long> {

    List<LichSuTrangThaiDonHang> findByDonHangIdOrderByThoiGianAsc(Long donHangId);
}
