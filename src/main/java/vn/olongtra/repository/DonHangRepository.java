package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import java.util.List;
import java.util.Optional;
import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.Collection;
import vn.olongtra.entity.DonHang;
import vn.olongtra.entity.TrangThaiDonHang;

/**
 * Repository truy vấn bảng {@code don_hang}.
 *
 * <p>Thông tin chung của đơn hàng do khách đặt.</p>
 */
@Repository
public interface DonHangRepository extends JpaRepository<DonHang, Long> {

    Optional<DonHang> findByMaDonHang(String maDonHang);

    Page<DonHang> findByNguoiDungIdOrderByNgayDatDesc(Long nguoiDungId, Pageable pageable);

    Page<DonHang> findByTrangThaiOrderByNgayDatAsc(TrangThaiDonHang trangThai, Pageable pageable);

    Page<DonHang> findAllByOrderByNgayDatDesc(Pageable pageable);

    @Query("SELECT COUNT(d) FROM DonHang d WHERE d.ngayDat BETWEEN :tu AND :den "
         + "AND d.trangThai NOT IN (:loaiTru)")
    long demDonTrongKy(@Param("tu") LocalDateTime tu, @Param("den") LocalDateTime den,
                       @Param("loaiTru") Collection<TrangThaiDonHang> loaiTru);

    @Query("SELECT COALESCE(SUM(d.tongThanhToan), 0) FROM DonHang d "
         + "WHERE d.ngayDat BETWEEN :tu AND :den AND d.trangThai = :trangThai")
    BigDecimal tongDoanhThu(@Param("tu") LocalDateTime tu, @Param("den") LocalDateTime den,
                            @Param("trangThai") TrangThaiDonHang trangThai);

    @Query("SELECT COALESCE(SUM(d.tongThanhToan), 0) FROM DonHang d WHERE d.trangThai = :trangThai")
    BigDecimal tongDoanhThuToanKy(@Param("trangThai") TrangThaiDonHang trangThai);

    /** [0]=năm, [1]=tháng, [2]=số đơn, [3]=doanh thu. */
    @Query("SELECT YEAR(d.ngayDat), MONTH(d.ngayDat), COUNT(d), COALESCE(SUM(d.tongThanhToan), 0) "
         + "FROM DonHang d WHERE d.trangThai = :trangThai "
         + "GROUP BY YEAR(d.ngayDat), MONTH(d.ngayDat) "
         + "ORDER BY YEAR(d.ngayDat) ASC, MONTH(d.ngayDat) ASC")
    List<Object[]> doanhThuTheoThang(@Param("trangThai") TrangThaiDonHang trangThai);

    long countByTrangThai(TrangThaiDonHang trangThai);

    long countByNguoiDungId(Long nguoiDungId);
}
