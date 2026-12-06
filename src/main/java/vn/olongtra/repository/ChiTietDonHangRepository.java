package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;
import vn.olongtra.entity.ChiTietDonHang;
import vn.olongtra.entity.TrangThaiDonHang;

/**
 * Repository truy vấn bảng {@code chi_tiet_don_hang}.
 *
 * <p>Chi tiết từng mặt hàng trong đơn hàng, lưu giá tại thời điểm đặt.</p>
 */
@Repository
public interface ChiTietDonHangRepository extends JpaRepository<ChiTietDonHang, Long> {

    List<ChiTietDonHang> findByDonHangId(Long donHangId);

    /** Dùng khi xoá sản phẩm: còn chi tiết đơn hàng nghĩa là không được xoá. */
    List<ChiTietDonHang> findByBienTheId(Long bienTheId);

    /** [0]=mã sản phẩm, [1]=tên sản phẩm, [2]=số lượng bán, [3]=doanh thu. */
    @Query("SELECT sp.maSanPham, sp.tenSanPham, SUM(ct.soLuong), SUM(ct.thanhTien) "
         + "FROM ChiTietDonHang ct JOIN ct.bienThe bt JOIN bt.sanPham sp "
         + "JOIN ct.donHang dh WHERE dh.trangThai = :trangThai "
         + "GROUP BY sp.maSanPham, sp.tenSanPham ORDER BY SUM(ct.soLuong) DESC")
    List<Object[]> sanPhamBanChay(@Param("trangThai") TrangThaiDonHang trangThai);

    /** [0]=tên danh mục, [1]=số lượng bán, [2]=doanh thu. */
    @Query("SELECT dm.tenDanhMuc, SUM(ct.soLuong), SUM(ct.thanhTien) "
         + "FROM ChiTietDonHang ct JOIN ct.bienThe bt JOIN bt.sanPham sp "
         + "JOIN sp.danhMuc dm JOIN ct.donHang dh WHERE dh.trangThai = :trangThai "
         + "GROUP BY dm.tenDanhMuc ORDER BY SUM(ct.thanhTien) DESC")
    List<Object[]> doanhThuTheoDanhMuc(@Param("trangThai") TrangThaiDonHang trangThai);
}
