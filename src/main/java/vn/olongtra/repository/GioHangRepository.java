package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.Optional;
import vn.olongtra.entity.GioHang;

/**
 * Repository truy vấn bảng {@code gio_hang}.
 *
 * <p>Giỏ hàng của khách (đã đăng nhập hoặc khách vãng lai theo phiên).</p>
 */
@Repository
public interface GioHangRepository extends JpaRepository<GioHang, Long> {

    Optional<GioHang> findByNguoiDungId(Long nguoiDungId);

    Optional<GioHang> findByMaPhien(String maPhien);
}
