package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import vn.olongtra.entity.ChiTietPhieuNhap;

/**
 * Repository truy vấn bảng {@code chi_tiet_phieu_nhap}.
 *
 * <p>Chi tiết từng mặt hàng trong một phiếu nhập kho.</p>
 */
@Repository
public interface ChiTietPhieuNhapRepository extends JpaRepository<ChiTietPhieuNhap, Long> {

    List<ChiTietPhieuNhap> findByPhieuNhapId(Long phieuNhapId);

    /** Dùng khi xoá sản phẩm: đã nhập kho nghĩa là không được xoá. */
    List<ChiTietPhieuNhap> findByBienTheId(Long bienTheId);
}
