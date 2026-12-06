package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import java.util.List;
import java.util.Optional;
import vn.olongtra.entity.BienTheSanPham;

/**
 * Repository truy vấn bảng {@code bien_the_san_pham}.
 *
 * <p>Biến thể bán thực tế của sản phẩm theo quy cách đóng gói (SKU), nơi lưu giá bán và tồn kho.</p>
 */
@Repository
public interface BienTheSanPhamRepository extends JpaRepository<BienTheSanPham, Long> {

    Optional<BienTheSanPham> findByMaSku(String maSku);

    List<BienTheSanPham> findBySanPhamIdAndTrangThaiTrue(Long sanPhamId);

    List<BienTheSanPham> findBySanPhamId(Long sanPhamId);

    /** Các biến thể sắp chạm ngưỡng cảnh báo tồn kho. */
    @Query("SELECT b FROM BienTheSanPham b WHERE b.trangThai = true "
         + "AND b.soLuongTon <= b.soLuongToiThieu ORDER BY b.soLuongTon ASC")
    List<BienTheSanPham> canhBaoSapHetHang();
}
