package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import vn.olongtra.entity.PhieuNhap;

/**
 * Repository truy vấn bảng {@code phieu_nhap}.
 *
 * <p>Phiếu nhập kho, ghi nhận một lần nhập hàng từ nhà cung cấp.</p>
 */
@Repository
public interface PhieuNhapRepository extends JpaRepository<PhieuNhap, Long> {

    Page<PhieuNhap> findAllByOrderByNgayNhapDesc(Pageable pageable);
}
