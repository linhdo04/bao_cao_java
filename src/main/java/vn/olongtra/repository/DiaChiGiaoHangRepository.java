package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.data.jpa.repository.Modifying;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.DiaChiGiaoHang;

/**
 * Repository truy vấn bảng {@code dia_chi_giao_hang}.
 *
 * <p>Sổ địa chỉ nhận hàng của khách hàng, một khách hàng có thể có nhiều địa chỉ.</p>
 */
@Repository
public interface DiaChiGiaoHangRepository extends JpaRepository<DiaChiGiaoHang, Long> {

    List<DiaChiGiaoHang> findByNguoiDungIdOrderByLaMacDinhDescIdDesc(Long nguoiDungId);

    Optional<DiaChiGiaoHang> findByIdAndNguoiDungId(Long id, Long nguoiDungId);

    @Modifying
    @Query("UPDATE DiaChiGiaoHang d SET d.laMacDinh = false WHERE d.nguoiDung.id = :nguoiDungId")
    void boMacDinhTatCa(@Param("nguoiDungId") Long nguoiDungId);
}
