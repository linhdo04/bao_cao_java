# -*- coding: utf-8 -*-
"""Sinh các interface Repository cho 22 entity."""
import os, json

D = json.load(open("build/tu_dien_du_lieu.json", encoding="utf-8"))
PKG = "src/main/java/vn/olongtra/repository"
os.makedirs(PKG, exist_ok=True)

def cls_name(t):
    return "".join(p.capitalize() for p in t.split("_"))

EXTRA = {
 "SanPham": '''
    /** Tìm kiếm theo từ khoá trên tên và mô tả ngắn (dùng FULLTEXT index). */
    @Query(value = "SELECT * FROM san_pham WHERE MATCH(ten_san_pham, mo_ta_ngan) "
                 + "AGAINST(:tuKhoa IN NATURAL LANGUAGE MODE) AND trang_thai = 'DANG_BAN'",
           nativeQuery = true)
    Page<SanPham> timKiemFullText(@Param("tuKhoa") String tuKhoa, Pageable pageable);

    /** Lọc theo danh mục, chỉ lấy sản phẩm đang bán. */
    Page<SanPham> findByDanhMucIdAndTrangThai(Integer danhMucId,
                                              TrangThaiSanPham trangThai,
                                              Pageable pageable);

    /** Sản phẩm nổi bật hiển thị ở trang chủ. */
    List<SanPham> findTop8ByNoiBatTrueAndTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham trangThai);

    /** Lọc theo khoảng giá niêm yết. */
    Page<SanPham> findByGiaNiemYetBetweenAndTrangThai(BigDecimal tu, BigDecimal den,
                                                      TrangThaiSanPham trangThai,
                                                      Pageable pageable);
''',
 "DonHang": '''
    Optional<DonHang> findByMaDonHang(String maDonHang);

    /** Đơn hàng của một khách, mới nhất trước. */
    Page<DonHang> findByNguoiDungIdOrderByNgayDatDesc(Long nguoiDungId, Pageable pageable);

    /** Đơn theo trạng thái, phục vụ màn hình xử lý của nhân viên. */
    Page<DonHang> findByTrangThaiOrderByNgayDatAsc(TrangThaiDonHang trangThai, Pageable pageable);

    /** Đếm số đơn thực tế phát sinh trong kỳ (loại đơn huỷ và hoàn trả). */
    @Query("SELECT COUNT(d) FROM DonHang d WHERE d.ngayDat BETWEEN :tu AND :den "
         + "AND d.trangThai NOT IN (:trangThaiLoaiTru)")
    long demDonTrongKy(@Param("tu") LocalDateTime tu,
                       @Param("den") LocalDateTime den,
                       @Param("trangThaiLoaiTru") Collection<TrangThaiDonHang> trangThaiLoaiTru);

    /** Tổng doanh thu ghi nhận được trong kỳ (chỉ tính đơn đã giao). */
    @Query("SELECT COALESCE(SUM(d.tongThanhToan), 0) FROM DonHang d "
         + "WHERE d.ngayDat BETWEEN :tu AND :den AND d.trangThai = :trangThai")
    BigDecimal tongDoanhThu(@Param("tu") LocalDateTime tu,
                            @Param("den") LocalDateTime den,
                            @Param("trangThai") TrangThaiDonHang trangThai);

    /**
     * Báo cáo doanh thu theo tháng: trả về mảng Object[] gồm
     * [0] = năm, [1] = tháng, [2] = số đơn, [3] = tổng doanh thu.
     */
    @Query("SELECT YEAR(d.ngayDat), MONTH(d.ngayDat), COUNT(d), "
         + "COALESCE(SUM(d.tongThanhToan), 0) "
         + "FROM DonHang d WHERE d.trangThai = :trangThai "
         + "GROUP BY YEAR(d.ngayDat), MONTH(d.ngayDat) "
         + "ORDER BY YEAR(d.ngayDat) DESC, MONTH(d.ngayDat) DESC")
    List<Object[]> doanhThuTheoThang(@Param("trangThai") TrangThaiDonHang trangThai);
''',
 "NguoiDung": '''
    Optional<NguoiDung> findByEmail(String email);

    boolean existsByEmail(String email);

    boolean existsBySoDienThoai(String soDienThoai);
''',
 "MaGiamGia": '''
    Optional<MaGiamGia> findByMaAndTrangThaiTrue(String ma);

    /** Mã còn hiệu lực tại thời điểm hiện tại. */
    @Query("SELECT m FROM MaGiamGia m WHERE m.ma = :ma AND m.trangThai = true "
         + "AND :bayGio BETWEEN m.ngayBatDau AND m.ngayKetThuc "
         + "AND m.daSuDung < m.soLuong")
    Optional<MaGiamGia> timMaConHieuLuc(@Param("ma") String ma,
                                        @Param("bayGio") LocalDateTime bayGio);
''',
 "BienTheSanPham": '''
    Optional<BienTheSanPham> findByMaSku(String maSku);

    /** Các biến thể đang kinh doanh của một sản phẩm. */
    List<BienTheSanPham> findBySanPhamIdAndTrangThaiTrue(Long sanPhamId);

    /** Các biến thể sắp hết hàng (ngưỡng cảnh báo). */
    @Query("SELECT b FROM BienTheSanPham b WHERE b.soLuongTon <= :nguong "
         + "ORDER BY b.soLuongTon ASC")
    List<BienTheSanPham> canhBaoSapHetHang(@Param("nguong") Integer nguong);
''',
 "DanhGia": '''
    Page<DanhGia> findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(Long sanPhamId,
                                                               TrangThaiDanhGia trangThai,
                                                               Pageable pageable);

    /** Điểm đánh giá trung bình của một sản phẩm (chỉ tính đánh giá đã duyệt). */
    @Query("SELECT AVG(d.diem) FROM DanhGia d WHERE d.sanPham.id = :sanPhamId "
         + "AND d.trangThai = :trangThai")
    BigDecimal diemTrungBinh(@Param("sanPhamId") Long sanPhamId,
                             @Param("trangThai") TrangThaiDanhGia trangThai);

    boolean existsBySanPhamIdAndNguoiDungId(Long sanPhamId, Long nguoiDungId);
''',
 "BaiViet": '''
    Optional<BaiViet> findBySlugAndTrangThai(String slug, TrangThaiBaiViet trangThai);

    Page<BaiViet> findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet trangThai,
                                                     Pageable pageable);
''',
}

ENUMS = {"TrangThaiSanPham", "TrangThaiDonHang", "TrangThaiBienThe",
         "TrangThaiDanhGia", "TrangThaiBaiViet", "TrangThaiNguoiDung",
         "PhuongThucThanhToan", "TrangThaiThanhToan", "TrangThaiPhieuNhap",
         "TrangThaiLienHe", "LoaiGiamGia", "GioiTinh"}

for table, info in D.items():
    cls = cls_name(table)
    # kiểu khoá chính lấy từ từ điển
    pk = [c for c in info["cot"] if c["ten"] == "id"][0]["kieu"].lower()
    id_type = "Integer" if pk.startswith(("int", "smallint")) else "Long"
    extra = EXTRA.get(cls, "")
    need_params = ":Param" in extra or "@Param" in extra
    imports = ["org.springframework.data.jpa.repository.JpaRepository",
               "org.springframework.stereotype.Repository"]
    if "@Query" in extra:
        imports.append("org.springframework.data.jpa.repository.Query")
    if "@Param" in extra:
        imports.append("org.springframework.data.repository.query.Param")
    if "Pageable" in extra or "Page<" in extra:
        imports += ["org.springframework.data.domain.Page",
                    "org.springframework.data.domain.Pageable"]
    if "List<" in extra or "List<" in extra:
        imports.append("java.util.List")
    if "Optional<" in extra:
        imports.append("java.util.Optional")
    if "BigDecimal" in extra:
        imports.append("java.math.BigDecimal")
    if "LocalDateTime" in extra:
        imports.append("java.time.LocalDateTime")
    if "Collection<" in extra:
        imports.append("java.util.Collection")

    enum_imports = []
    for m in ("TrangThaiSanPham", "TrangThaiDonHang", "TrangThaiBienThe",
              "TrangThaiDanhGia", "TrangThaiBaiViet"):
        if m in extra:
            enum_imports.append("vn.olongtra.entity." + m)

    # import entity + mọi enum được dùng trong chữ ký phương thức
    used_enums = sorted({e for e in ENUMS if e in extra})
    all_imports = (imports + sorted(set(enum_imports))
                   + ["vn.olongtra.entity." + cls]
                   + ["vn.olongtra.entity." + e for e in used_enums])
    seen, ordered = set(), []
    for i in all_imports:
        if i not in seen:
            seen.add(i)
            ordered.append(i)
    all_imp = "\n".join("import %s;" % i for i in ordered)

    src = """package vn.olongtra.repository;

%s

/**
 * Repository truy vấn bảng {@code %s}.
 *
 * <p>%s</p>
 */
@Repository
public interface %sRepository extends JpaRepository<%s, %s> {
%s}
""" % (all_imp, table, info["mo_ta"], cls, cls, id_type,
       extra if extra else "\n    // Truy vấn CRUD cơ bản do JpaRepository cung cấp sẵn.\n")

    open(os.path.join(PKG, cls + "Repository.java"), "w",
         encoding="utf-8").write(src)

print("Đã sinh repository cho", len(D), "entity")
