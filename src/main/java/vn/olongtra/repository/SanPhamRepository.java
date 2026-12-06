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
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiSanPham;

/**
 * Repository truy vấn bảng {@code san_pham}.
 *
 * <p>Thông tin chung của sản phẩm trà (một sản phẩm có nhiều biến thể đóng gói).</p>
 */
@Repository
public interface SanPhamRepository extends JpaRepository<SanPham, Long> {

    Page<SanPham> findByTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham trangThai, Pageable pageable);

    Optional<SanPham> findBySlug(String slug);

    Optional<SanPham> findByMaSanPham(String maSanPham);

    List<SanPham> findTop8ByNoiBatTrueAndTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham trangThai);

    List<SanPham> findTop4ByTrangThaiOrderByLuotXemDesc(TrangThaiSanPham trangThai);

    Page<SanPham> findByDanhMucIdAndTrangThai(Integer danhMucId, TrangThaiSanPham trangThai, Pageable pageable);

    /**
     * Sản phẩm thuộc một danh mục HOẶC bất kỳ danh mục con nào của nó.
     * Danh mục gốc (Trà Ô Long, Quà tặng trà) không gắn sản phẩm trực tiếp mà
     * gom theo các danh mục con, nên tra cứu phải đi xuống một cấp.
     */
    @Query("SELECT s FROM SanPham s WHERE s.trangThai = :trangThai "
         + "AND (s.danhMuc.id = :danhMucId OR s.danhMuc.danhMucCha.id = :danhMucId)")
    Page<SanPham> timTheoDanhMucVaCon(@Param("danhMucId") Integer danhMucId,
                                      @Param("trangThai") TrangThaiSanPham trangThai,
                                      Pageable pageable);

    Page<SanPham> findByThuongHieuIdAndTrangThai(Integer thuongHieuId, TrangThaiSanPham trangThai, Pageable pageable);

    Page<SanPham> findByTenSanPhamContainingIgnoreCaseAndTrangThai(String tuKhoa, TrangThaiSanPham trangThai, Pageable pageable);

    Page<SanPham> findByTrangThaiAndGiaNiemYetBetween(TrangThaiSanPham trangThai, BigDecimal tu, BigDecimal den, Pageable pageable);

    /** Tìm kiếm toàn văn trên tên và mô tả ngắn (dùng chỉ mục FULLTEXT). */
    @Query(value = "SELECT * FROM san_pham WHERE MATCH(ten_san_pham, mo_ta_ngan) "
                 + "AGAINST(:tuKhoa IN NATURAL LANGUAGE MODE) AND trang_thai = 'DANG_BAN'",
           countQuery = "SELECT COUNT(*) FROM san_pham WHERE MATCH(ten_san_pham, mo_ta_ngan) "
                      + "AGAINST(:tuKhoa IN NATURAL LANGUAGE MODE) AND trang_thai = 'DANG_BAN'",
           nativeQuery = true)
    Page<SanPham> timKiemFullText(@Param("tuKhoa") String tuKhoa, Pageable pageable);

    long countByTrangThai(TrangThaiSanPham trangThai);

    boolean existsBySlug(String slug);

    boolean existsByMaSanPham(String maSanPham);

    boolean existsByMaSanPhamAndIdNot(String maSanPham, Long id);

    /** Mã sản phẩm lớn nhất theo tiền tố, dùng để sinh mã kế tiếp (OL-011…). */
    @Query("SELECT MAX(s.maSanPham) FROM SanPham s WHERE s.maSanPham LIKE CONCAT(:tienTo, '%')")
    String maLonNhatTheoTienTo(@Param("tienTo") String tienTo);
}
