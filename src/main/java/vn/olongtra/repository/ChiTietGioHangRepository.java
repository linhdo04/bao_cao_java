package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.data.jpa.repository.Modifying;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.ChiTietGioHang;

/**
 * Repository truy vấn bảng {@code chi_tiet_gio_hang}.
 *
 * <p>Các sản phẩm đang có trong giỏ hàng.</p>
 */
@Repository
public interface ChiTietGioHangRepository extends JpaRepository<ChiTietGioHang, Long> {

    List<ChiTietGioHang> findByGioHangIdOrderByIdAsc(Long gioHangId);

    Optional<ChiTietGioHang> findByGioHangIdAndBienTheId(Long gioHangId, Long bienTheId);

    @Modifying
    @Query("DELETE FROM ChiTietGioHang c WHERE c.gioHang.id = :gioHangId")
    void xoaTatCaTheoGioHang(@Param("gioHangId") Long gioHangId);
}
