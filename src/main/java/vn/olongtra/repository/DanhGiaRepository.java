package vn.olongtra.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Page;
import java.util.List;
import java.math.BigDecimal;
import vn.olongtra.entity.DanhGia;
import vn.olongtra.entity.TrangThaiDanhGia;

/**
 * Repository truy vấn bảng {@code danh_gia}.
 *
 * <p>Đánh giá và xếp hạng sao của khách hàng cho sản phẩm đã mua.</p>
 */
@Repository
public interface DanhGiaRepository extends JpaRepository<DanhGia, Long> {

    Page<DanhGia> findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(Long sanPhamId, TrangThaiDanhGia trangThai, Pageable pageable);

    List<DanhGia> findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(Long sanPhamId, TrangThaiDanhGia trangThai);

    Page<DanhGia> findByTrangThaiOrderByNgayTaoDesc(TrangThaiDanhGia trangThai, Pageable pageable);

    List<DanhGia> findByTrangThaiOrderByNgayTaoDesc(TrangThaiDanhGia trangThai);

    boolean existsBySanPhamIdAndNguoiDungId(Long sanPhamId, Long nguoiDungId);

    @Query("SELECT AVG(d.diem) FROM DanhGia d WHERE d.sanPham.id = :sanPhamId AND d.trangThai = :trangThai")
    BigDecimal diemTrungBinh(@Param("sanPhamId") Long sanPhamId, @Param("trangThai") TrangThaiDanhGia trangThai);

    long countByTrangThai(TrangThaiDanhGia trangThai);

    /** Tổng số đánh giá đã duyệt của toàn hệ thống (dùng cho khối số liệu trang chủ). */
    @Query("SELECT COUNT(d) FROM DanhGia d WHERE d.trangThai = :trangThai")
    long demTheoTrangThai(@Param("trangThai") TrangThaiDanhGia trangThai);

    /** Điểm trung bình của mọi đánh giá đã duyệt (dùng cho khối số liệu trang chủ). */
    @Query("SELECT AVG(d.diem) FROM DanhGia d WHERE d.trangThai = :trangThai")
    BigDecimal diemTrungBinhToanHeThong(@Param("trangThai") TrangThaiDanhGia trangThai);
}
