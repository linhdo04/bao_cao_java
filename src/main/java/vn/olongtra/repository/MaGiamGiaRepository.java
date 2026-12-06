package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;
import java.util.Optional;
import java.time.LocalDateTime;
import vn.olongtra.entity.MaGiamGia;

/**
 * Repository truy vấn bảng {@code ma_giam_gia}.
 *
 * <p>Mã khuyến mại/giảm giá áp dụng khi thanh toán.</p>
 */
@Repository
public interface MaGiamGiaRepository extends JpaRepository<MaGiamGia, Integer> {

    Optional<MaGiamGia> findByMa(String ma);

    List<MaGiamGia> findAllByOrderByNgayKetThucDesc();

    /** Mã còn hiệu lực tại thời điểm hiện tại. */
    @Query("SELECT m FROM MaGiamGia m WHERE m.ma = :ma AND m.trangThai = true "
         + "AND :bayGio BETWEEN m.ngayBatDau AND m.ngayKetThuc "
         + "AND m.daSuDung < m.soLuong")
    Optional<MaGiamGia> timMaConHieuLuc(@Param("ma") String ma, @Param("bayGio") LocalDateTime bayGio);
}
