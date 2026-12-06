package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import java.util.Optional;
import vn.olongtra.entity.NguoiDung;

/**
 * Repository truy vấn bảng {@code nguoi_dung}.
 *
 * <p>Lưu tài khoản của toàn bộ người dùng: quản trị viên, nhân viên và khách hàng.</p>
 */
@Repository
public interface NguoiDungRepository extends JpaRepository<NguoiDung, Long> {

    Optional<NguoiDung> findByEmail(String email);

    boolean existsByEmail(String email);

    boolean existsBySoDienThoai(String soDienThoai);

    Page<NguoiDung> findByHoTenContainingIgnoreCaseOrderByIdDesc(String tuKhoa, Pageable pageable);

    Page<NguoiDung> findAllByOrderByIdDesc(Pageable pageable);

    long countByVaiTroMaVaiTro(String maVaiTro);
}
