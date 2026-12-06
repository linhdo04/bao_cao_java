# -*- coding: utf-8 -*-
"""Sinh lại toàn bộ repository với đầy đủ truy vấn cho ứng dụng web."""
import os, json

D = json.load(open("build/tu_dien_du_lieu.json", encoding="utf-8"))
PKG = "src/main/java/vn/olongtra/repository"
os.makedirs(PKG, exist_ok=True)

def cls_name(t):
    return "".join(p.capitalize() for p in t.split("_"))

EXTRA = {
"VaiTro": '''
    Optional<VaiTro> findByMaVaiTro(String maVaiTro);
''',
"NguoiDung": '''
    Optional<NguoiDung> findByEmail(String email);

    boolean existsByEmail(String email);

    boolean existsBySoDienThoai(String soDienThoai);

    Page<NguoiDung> findByHoTenContainingIgnoreCaseOrderByIdDesc(String tuKhoa, Pageable pageable);

    Page<NguoiDung> findAllByOrderByIdDesc(Pageable pageable);

    long countByVaiTroMaVaiTro(String maVaiTro);
''',
"DiaChiGiaoHang": '''
    List<DiaChiGiaoHang> findByNguoiDungIdOrderByLaMacDinhDescIdDesc(Long nguoiDungId);

    Optional<DiaChiGiaoHang> findByIdAndNguoiDungId(Long id, Long nguoiDungId);

    @Modifying
    @Query("UPDATE DiaChiGiaoHang d SET d.laMacDinh = false WHERE d.nguoiDung.id = :nguoiDungId")
    void boMacDinhTatCa(@Param("nguoiDungId") Long nguoiDungId);
''',
"ThuongHieu": '''
    List<ThuongHieu> findByTrangThaiTrueOrderByIdAsc();

    Optional<ThuongHieu> findBySlug(String slug);
''',
"DanhMuc": '''
    List<DanhMuc> findByTrangThaiTrueOrderByThuTuAsc();

    List<DanhMuc> findByDanhMucChaIsNullAndTrangThaiTrueOrderByThuTuAsc();

    List<DanhMuc> findByDanhMucChaIdAndTrangThaiTrueOrderByThuTuAsc(Integer danhMucChaId);

    Optional<DanhMuc> findBySlug(String slug);

    List<DanhMuc> findAllByOrderByThuTuAsc();
''',
"SanPham": '''
    Page<SanPham> findByTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham trangThai, Pageable pageable);

    Optional<SanPham> findBySlug(String slug);

    Optional<SanPham> findByMaSanPham(String maSanPham);

    List<SanPham> findTop8ByNoiBatTrueAndTrangThaiOrderByNgayTaoDesc(TrangThaiSanPham trangThai);

    List<SanPham> findTop4ByTrangThaiOrderByLuotXemDesc(TrangThaiSanPham trangThai);

    Page<SanPham> findByDanhMucIdAndTrangThai(Integer danhMucId, TrangThaiSanPham trangThai, Pageable pageable);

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
''',
"HinhAnhSanPham": '''
    List<HinhAnhSanPham> findBySanPhamIdOrderByLaAnhChinhDescThuTuAsc(Long sanPhamId);

    Optional<HinhAnhSanPham> findFirstBySanPhamIdAndLaAnhChinhTrue(Long sanPhamId);
''',
"BienTheSanPham": '''
    Optional<BienTheSanPham> findByMaSku(String maSku);

    List<BienTheSanPham> findBySanPhamIdAndTrangThaiTrue(Long sanPhamId);

    List<BienTheSanPham> findBySanPhamId(Long sanPhamId);

    /** Các biến thể sắp chạm ngưỡng cảnh báo tồn kho. */
    @Query("SELECT b FROM BienTheSanPham b WHERE b.trangThai = true "
         + "AND b.soLuongTon <= b.soLuongToiThieu ORDER BY b.soLuongTon ASC")
    List<BienTheSanPham> canhBaoSapHetHang();
''',
"NhaCungCap": '''
    List<NhaCungCap> findByTrangThaiTrueOrderByIdAsc();
''',
"PhieuNhap": '''
    Page<PhieuNhap> findAllByOrderByNgayNhapDesc(Pageable pageable);
''',
"ChiTietPhieuNhap": '''
    List<ChiTietPhieuNhap> findByPhieuNhapId(Long phieuNhapId);
''',
"GioHang": '''
    Optional<GioHang> findByNguoiDungId(Long nguoiDungId);

    Optional<GioHang> findByMaPhien(String maPhien);
''',
"ChiTietGioHang": '''
    List<ChiTietGioHang> findByGioHangIdOrderByIdAsc(Long gioHangId);

    Optional<ChiTietGioHang> findByGioHangIdAndBienTheId(Long gioHangId, Long bienTheId);

    @Modifying
    @Query("DELETE FROM ChiTietGioHang c WHERE c.gioHang.id = :gioHangId")
    void xoaTatCaTheoGioHang(@Param("gioHangId") Long gioHangId);
''',
"MaGiamGia": '''
    Optional<MaGiamGia> findByMa(String ma);

    List<MaGiamGia> findAllByOrderByNgayKetThucDesc();

    /** Mã còn hiệu lực tại thời điểm hiện tại. */
    @Query("SELECT m FROM MaGiamGia m WHERE m.ma = :ma AND m.trangThai = true "
         + "AND :bayGio BETWEEN m.ngayBatDau AND m.ngayKetThuc "
         + "AND m.daSuDung < m.soLuong")
    Optional<MaGiamGia> timMaConHieuLuc(@Param("ma") String ma, @Param("bayGio") LocalDateTime bayGio);
''',
"DonHang": '''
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
         + "ORDER BY YEAR(d.ngayDat) DESC, MONTH(d.ngayDat) DESC")
    List<Object[]> doanhThuTheoThang(@Param("trangThai") TrangThaiDonHang trangThai);

    long countByTrangThai(TrangThaiDonHang trangThai);

    long countByNguoiDungId(Long nguoiDungId);
''',
"ChiTietDonHang": '''
    List<ChiTietDonHang> findByDonHangId(Long donHangId);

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
''',
"LichSuTrangThaiDonHang": '''
    List<LichSuTrangThaiDonHang> findByDonHangIdOrderByThoiGianAsc(Long donHangId);
''',
"DanhGia": '''
    Page<DanhGia> findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(Long sanPhamId, TrangThaiDanhGia trangThai, Pageable pageable);

    List<DanhGia> findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(Long sanPhamId, TrangThaiDanhGia trangThai);

    Page<DanhGia> findByTrangThaiOrderByNgayTaoDesc(TrangThaiDanhGia trangThai, Pageable pageable);

    boolean existsBySanPhamIdAndNguoiDungId(Long sanPhamId, Long nguoiDungId);

    @Query("SELECT AVG(d.diem) FROM DanhGia d WHERE d.sanPham.id = :sanPhamId AND d.trangThai = :trangThai")
    BigDecimal diemTrungBinh(@Param("sanPhamId") Long sanPhamId, @Param("trangThai") TrangThaiDanhGia trangThai);

    long countByTrangThai(TrangThaiDanhGia trangThai);
''',
"DanhMucBaiViet": '''
    List<DanhMucBaiViet> findByTrangThaiTrueOrderByThuTuAsc();

    Optional<DanhMucBaiViet> findBySlug(String slug);
''',
"BaiViet": '''
    Optional<BaiViet> findBySlugAndTrangThai(String slug, TrangThaiBaiViet trangThai);

    Optional<BaiViet> findBySlug(String slug);

    Page<BaiViet> findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet trangThai, Pageable pageable);

    Page<BaiViet> findByDanhMucBaiVietIdAndTrangThaiOrderByNgayDangDesc(Integer danhMucId, TrangThaiBaiViet trangThai, Pageable pageable);

    List<BaiViet> findTop3ByTrangThaiAndIdNotOrderByNgayDangDesc(TrangThaiBaiViet trangThai, Long id);

    List<BaiViet> findByTrangThaiOrderByNgayDangDesc(TrangThaiBaiViet trangThai);
''',
"LienHe": '''
    Page<LienHe> findAllByOrderByNgayGuiDesc(Pageable pageable);

    Page<LienHe> findByTrangThaiOrderByNgayGuiDesc(TrangThaiLienHe trangThai, Pageable pageable);
''',
"NhatKyHeThong": '''
    Page<NhatKyHeThong> findAllByOrderByThoiGianDesc(Pageable pageable);
''',
}

ENUMS = {"TrangThaiSanPham","TrangThaiDonHang","TrangThaiDanhGia","TrangThaiBaiViet",
         "TrangThaiLienHe","TrangThaiNguoiDung","TrangThaiPhieuNhap","LoaiGiamGia",
         "PhuongThucThanhToan","TrangThaiThanhToan","GioiTinh"}

for table, info in D.items():
    cls = cls_name(table)
    pk = [c for c in info["cot"] if c["ten"] == "id"][0]["kieu"].lower()
    id_type = "Integer" if pk.startswith(("int", "smallint")) else "Long"
    extra = EXTRA.get(cls, "")

    imports = ["org.springframework.data.jpa.repository.JpaRepository",
               "org.springframework.stereotype.Repository"]
    for tok, imp in [("@Query", "org.springframework.data.jpa.repository.Query"),
                     ("@Param", "org.springframework.data.repository.query.Param"),
                     ("@Modifying", "org.springframework.data.jpa.repository.Modifying"),
                     ("Pageable", "org.springframework.data.domain.Pageable"),
                     ("Page<", "org.springframework.data.domain.Page")]:
        if tok in extra:
            imports.append(imp)
    for typ, imp in [("List<", "java.util.List"), ("Optional<", "java.util.Optional"),
                     ("BigDecimal", "java.math.BigDecimal"),
                     ("LocalDateTime", "java.time.LocalDateTime"),
                     ("Collection<", "java.util.Collection")]:
        if typ in extra:
            imports.append(imp)

    ents = ["vn.olongtra.entity." + cls] + \
           ["vn.olongtra.entity." + e for e in sorted(ENUMS) if e in extra]
    seen, ordered = set(), []
    for i in imports + ents:
        if i not in seen:
            seen.add(i); ordered.append(i)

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
""" % ("\n".join("import %s;" % i for i in ordered), table, info["mo_ta"],
       cls, cls, id_type,
       extra if extra else "\n    // Truy vấn CRUD cơ bản do JpaRepository cung cấp sẵn.\n")

    open(os.path.join(PKG, cls + "Repository.java"), "w", encoding="utf-8").write(src)

print("Đã sinh", len(D), "repository đầy đủ")
