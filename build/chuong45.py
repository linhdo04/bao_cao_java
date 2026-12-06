# -*- coding: utf-8 -*-
"""Chương 4 - Cài đặt và kết quả; Chương 5 - Kết luận."""
from docx.shared import Pt, Cm
from docx_lib import (P, RICH, BULLETS, H, TABLE, FIGURE, CAPTION, CODE,
                      NOTE_BOX)


def chuong_4(doc):
    H(doc, "CHƯƠNG 4. CÀI ĐẶT VÀ KẾT QUẢ", level=1, page_break_before=True)

    # ------------------------------------------------------------------
    H(doc, "4.1. Môi trường cài đặt", level=2)
    P(doc, "Bảng 4.1 liệt kê môi trường đã dùng để tạo lập và kiểm thử cơ sở "
           "dữ liệu. Toàn bộ thành phần đều là phần mềm tự do hoặc miễn phí, "
           "và đều chạy được trên máy cá nhân không cần cấu hình đặc biệt.")
    TABLE(doc, ["Thành phần", "Phiên bản", "Ghi chú"],
          [["Hệ điều hành", "macOS 15 (Apple Silicon)",
            "Máy phát triển; CSDL chạy trong Docker nên không phụ thuộc hệ "
            "điều hành"],
           ["MySQL", "8.4 (InnoDB)",
            "Chạy trong Docker, ánh xạ cổng 3399 ra ngoài để tránh trùng với "
            "MySQL cài sẵn"],
           ["Docker", "29.5", "Đóng gói môi trường CSDL, cài lại chỉ mất vài "
            "giây"],
           ["JDK", "Temurin 17.0.21.1 (LTS)",
            "Bản phân phối OpenJDK; dùng chung cho biên dịch và chạy"],
           ["Maven", "3.9.9", "Quản lý phụ thuộc, đóng gói tệp JAR"],
           ["Spring Boot", "3.2.5",
            "Khung ứng dụng, nhúng Tomcat, tự động cấu hình"],
           ["MySQL Connector/J", "8.4",
            "Trình điều khiển JDBC cho MySQL"],
           ["Trình duyệt kiểm thử", "Chromium 131",
            "Công cụ kiểm thử tự động bằng Playwright và chụp ảnh giao diện"]],
          [4.0, 3.6, 7.4], size=10,
          align_cols=["l", "l", "l"],
          caption="Bảng 4.1. Môi trường cài đặt")

    H(doc, "4.1.1. Khởi tạo CSDL bằng Docker", level=3)
    P(doc, "Việc dùng Docker giải quyết một vấn đề thực tế khi báo cáo đồ án "
           "được nộp kèm mã nguồn: người chấm mở lại đề tài trên một máy khác "
           "sẽ không có sẵn MySQL 8.4 với đúng cấu hình. Hai lệnh dưới đây tạo "
           "lại nguyên vẹn môi trường, kể cả khi máy chưa từng cài MySQL.")
    CODE(doc, """# 1. Khởi động MySQL 8.4 trong container, ánh xạ cổng 3399
docker run -d --name olong_test \\
  -e MYSQL_ROOT_PASSWORD=root \\
  -e MYSQL_DATABASE=tra_olong_db \\
  -p 3399:3306 \\
  mysql:8.4

# 2. Nạp lần lượt bốn tệp SQL theo đúng thứ tự phụ thuộc
docker exec -i olong_test mysql --default-character-set=utf8mb4 \\
  -uroot -proot tra_olong_db < sql/01_tao_csdl.sql
docker exec -i olong_test mysql --default-character-set=utf8mb4 \\
  -uroot -proot tra_olong_db < sql/02_du_lieu_mau.sql
docker exec -i olong_test mysql --default-character-set=utf8mb4 \\
  -uroot -proot tra_olong_db < sql/03_noi_dung_bai_viet.sql
docker exec -i olong_test mysql --default-character-set=utf8mb4 \\
  -uroot -proot tra_olong_db < sql/04_mo_ta_san_pham.sql""",
         caption="Lệnh khởi tạo môi trường CSDL", lang="bash")

    NOTE_BOX(doc, "Tham số --default-character-set=utf8mb4 không được bỏ",
             "Đây là lỗi đã gặp trong quá trình làm đề tài. Nếu nạp tệp SQL "
             "mà không có tham số này, trình khách mysql mặc định dùng bảng "
             "mã latin1 cho phần kết nối, và mọi chữ tiếng Việt trong tệp sẽ "
             "bị chuyển sai trước khi vào tới máy chủ. Kết quả là dữ liệu "
             "trong bảng trông như “ChÆ°Æ¡ng trÃ¬nh” dù cột đã khai báo "
             "utf8mb4. Bản thân CSDL không sai; lỗi nằm ở đường truyền.")

    H(doc, "4.1.2. Cấu hình kết nối", level=3)
    P(doc, "Tệp application.properties khai báo ba nhóm thông số: kết nối "
           "CSDL, cấu hình Hibernate và cấu hình khuôn mẫu Thymeleaf. Tham số "
           "characterEncoding phải là UTF-8 chứ không phải utf8mb4, vì đây "
           "là tên bảng mã của trình điều khiển JDBC chứ không phải tên bộ "
           "ký tự của MySQL; dùng utf8mb4 ở vị trí này gây lỗi "
           "UnsupportedEncodingException ngay khi khởi động.")
    CODE(doc, """spring.datasource.url=jdbc:mysql://127.0.0.1:3399/tra_olong_db\\
  ?useUnicode=true&characterEncoding=UTF-8\\
  &serverTimezone=Asia/Ho_Chi_Minh&allowPublicKeyRetrieval=true&useSSL=false
spring.datasource.username=root
spring.datasource.password=root

# Schema do tệp SQL quản lý, Hibernate không được tự sửa
spring.jpa.hibernate.ddl-auto=none
spring.jpa.open-in-view=true

spring.thymeleaf.cache=false
spring.thymeleaf.encoding=UTF-8""",
         caption="Cấu hình kết nối CSDL", lang="bash")

    # ------------------------------------------------------------------
    H(doc, "4.2. Kết quả tạo lập CSDL", level=2)
    P(doc, "Chạy hai tệp 01_tao_csdl.sql và 02_du_lieu_mau.sql trên một CSDL "
           "trống cho kết quả như Bảng 4.2. Cột cuối là số dòng thực tế sau "
           "khi nạp, đếm bằng lệnh SELECT COUNT(*) trên từng bảng.")
    TABLE(doc, ["STT", "Bảng", "Số cột", "Số dòng", "Nhóm"],
          [["1", "vai_tro", "5", "3", "Người dùng"],
           ["2", "nguoi_dung", "14", "10", "Người dùng"],
           ["3", "dia_chi_giao_hang", "10", "6", "Người dùng"],
           ["4", "thuong_hieu", "8", "3", "Sản phẩm"],
           ["5", "danh_muc", "7", "8", "Sản phẩm"],
           ["6", "san_pham", "21", "10", "Sản phẩm"],
           ["7", "hinh_anh_san_pham", "6", "25", "Sản phẩm"],
           ["8", "bien_the_san_pham", "11", "13", "Sản phẩm"],
           ["9", "nha_cung_cap", "9", "5", "Kho"],
           ["10", "phieu_nhap", "8", "5", "Kho"],
           ["11", "chi_tiet_phieu_nhap", "6", "11", "Kho"],
           ["12", "gio_hang", "5", "8", "Bán hàng"],
           ["13", "chi_tiet_gio_hang", "6", "14", "Bán hàng"],
           ["14", "ma_giam_gia", "12", "4", "Bán hàng"],
           ["15", "don_hang", "17", "10", "Bán hàng"],
           ["16", "chi_tiet_don_hang", "9", "13", "Bán hàng"],
           ["17", "lich_su_trang_thai_don_hang", "7", "25", "Bán hàng"],
           ["18", "danh_gia", "9", "8", "Bán hàng"],
           ["19", "danh_muc_bai_viet", "6", "3", "Nội dung"],
           ["20", "bai_viet", "12", "8", "Nội dung"],
           ["21", "lien_he", "8", "4", "Nội dung"],
           ["22", "nhat_ky_he_thong", "9", "7", "Hệ thống"],
           ["23", "anh_giao_dien", "9", "5", "Nội dung"]],
          [1.2, 5.0, 1.8, 1.8, 3.2], size=9.5,
          align_cols=["c", "l", "c", "c", "l"],
          caption="Bảng 4.2. Kết quả tạo lập 23 bảng và nạp dữ liệu mẫu")

    P(doc, "Câu lệnh kiểm tra số dòng dùng UNION ALL để chỉ cần một lần gõ, "
           "thay vì hai mươi ba lần SELECT riêng lẻ. Đây cũng là câu lệnh "
           "dùng để đối chiếu sau mỗi lần nạp lại dữ liệu trong quá trình "
           "phát triển.")
    CODE(doc, """SELECT 'vai_tro' AS bang, COUNT(*) AS so_dong FROM vai_tro
UNION ALL SELECT 'nguoi_dung',           COUNT(*) FROM nguoi_dung
UNION ALL SELECT 'san_pham',             COUNT(*) FROM san_pham
UNION ALL SELECT 'bien_the_san_pham',    COUNT(*) FROM bien_the_san_pham
UNION ALL SELECT 'don_hang',             COUNT(*) FROM don_hang
UNION ALL SELECT 'chi_tiet_don_hang',    COUNT(*) FROM chi_tiet_don_hang
UNION ALL SELECT 'lich_su_trang_thai_don_hang',
                 COUNT(*) FROM lich_su_trang_thai_don_hang
UNION ALL SELECT 'bai_viet',             COUNT(*) FROM bai_viet;""",
         caption="Kiểm tra số dòng của các bảng chính", lang="sql")

    P(doc, "Dữ liệu mẫu được thiết kế để phủ được các tình huống nghiệp vụ "
           "chứ không chỉ để bảng có dòng. Cụ thể: có ba vai trò; mười người "
           "dùng trong đó một quản trị, hai nhân viên và bảy khách, có khách "
           "bị khoá và khách chưa xác thực; mười sản phẩm thuộc ba thương "
           "hiệu và tám danh mục, trong đó có sản phẩm hai cấp danh mục; "
           "mười ba biến thể với bốn biến thể đang khuyến mại; mười đơn hàng "
           "trải đủ sáu trạng thái gồm một đơn huỷ; và hai mươi lăm dòng lịch "
           "sử trạng thái để mọi đơn đều có dòng thời gian đầy đủ.")

    # ------------------------------------------------------------------
    H(doc, "4.3. Tầng truy cập dữ liệu bằng Java", level=2)
    P(doc, "CSDL không tự chạy; nó chỉ có ích khi có tầng ứng dụng đọc và ghi "
           "đúng. Mục này trình bày những điểm cài đặt quan trọng nhất, tập "
           "trung vào nơi giao diện giữa mã Java và các ràng buộc đã thiết kế "
           "ở Chương 3.")
    P(doc, "Ánh xạ đối tượng - quan hệ được thực hiện bằng JPA. Mỗi bảng có "
           "một lớp entity tương ứng, đặt trong gói vn.olongtra.entity. Quy "
           "ước đặt tên tuân theo kiểu Java: cột snake_case trong CSDL thành "
           "thuộc tính camelCase trong Java. Các cột ENUM của MySQL được ánh "
           "xạ thành kiểu enum của Java với @Enumerated(EnumType.STRING), nhờ "
           "đó giá trị lưu trong CSDL vẫn là chuỗi đọc được chứ không phải số "
           "thứ tự – điều này quan trọng khi cần truy vấn trực tiếp bằng SQL.")
    CODE(doc, """@Entity
@Table(name = "bien_the_san_pham")
public class BienTheSanPham {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "san_pham_id", nullable = false)
    private SanPham sanPham;

    @Column(name = "ma_sku", nullable = false, unique = true, length = 30)
    private String maSku;

    @Column(name = "gia_ban", nullable = false, precision = 14, scale = 0)
    private BigDecimal giaBan;

    @Column(name = "so_luong_ton", nullable = false)
    private Integer soLuongTon;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiBienThe trangThai;

    /** Hibernate gọi trước khi INSERT: điền các cột NOT NULL
     *  không có giá trị mặc định ở mức CSDL. */
    @PrePersist
    void dienMacDinh() {
        if (soLuongTon == null) soLuongTon = 0;
        if (trangThai == null) trangThai = TrangThaiBienThe.DANG_BAN;
    }
}""", caption="Ánh xạ bảng bien_the_san_pham thành lớp entity", lang="java")

    P(doc, "Một vấn đề thực tế nảy sinh ở bước này. Các cột như ngay_tao, "
           "trang_thai, so_luong_ton đều là NOT NULL nhưng được khai báo kèm "
           "giá trị mặc định ở mức CSDL. Khi Hibernate chèn một dòng mới mà "
           "thuộc tính tương ứng trong Java là null, nó gửi thẳng NULL xuống "
           "và MySQL từ chối, bỏ qua giá trị mặc định đã khai báo. Cách xử lý "
           "là thêm phương thức @PrePersist để điền giá trị trước khi chèn. "
           "Đây là điểm khác biệt so với thao tác bằng tay trên công cụ quản "
           "trị, nơi giá trị mặc định vẫn được áp dụng.")

    H(doc, "4.3.1. Truy vấn tùy biến", level=3)
    P(doc, "Phần lớn truy vấn dùng được cơ chế đặt tên phương thức của Spring "
           "Data JPA. Nhưng ba loại truy vấn cần viết tay: tìm kiếm toàn văn, "
           "thống kê gộp theo tháng, và các truy vấn có xếp hạng.")
    CODE(doc, """public interface ChiTietDonHangRepository
        extends JpaRepository<ChiTietDonHang, Long> {

    /** Sản phẩm bán chạy: gộp theo SKU, chỉ tính đơn đã giao.
     *  Trả về [ma_sku, ten_san_pham, so_luong, doanh_thu]. */
    @Query("SELECT c.maSku, c.tenSanPham, SUM(c.soLuong), SUM(c.thanhTien) "
         + "FROM ChiTietDonHang c "
         + "WHERE c.donHang.trangThai = :trangThai "
         + "GROUP BY c.maSku, c.tenSanPham "
         + "ORDER BY SUM(c.soLuong) DESC")
    List<Object[]> sanPhamBanChay(@Param("trangThai") TrangThaiDonHang trangThai);

    /** Tìm kiếm toàn văn: dùng chỉ mục FULLTEXT đã tạo trong CSDL. */
    @Query(value = "SELECT * FROM san_pham "
                 + "WHERE MATCH(ten_san_pham, mo_ta_ngan) AGAINST (:q IN BOOLEAN MODE) "
                 + "AND trang_thai = 'DANG_BAN'",
           countQuery = "SELECT COUNT(*) FROM san_pham "
                      + "WHERE MATCH(ten_san_pham, mo_ta_ngan) AGAINST (:q IN BOOLEAN MODE) "
                      + "AND trang_thai = 'DANG_BAN'",
           nativeQuery = true)
    Page<SanPham> timKiemFullText(@Param("q") String q, Pageable pageable);
}""", caption="Hai truy vấn viết tay tiêu biểu", lang="java")

    P(doc, "Truy vấn thứ hai đáng chú ý ở chỗ nó dùng đúng chỉ mục FULLTEXT đã "
           "khai báo ở Chương 3 thay vì LIKE '%từ khoá%'. Với LIKE, MySQL phải "
           "quét toàn bảng vì không dùng được chỉ mục khi mẫu bắt đầu bằng ký "
           "tự đại diện. Với MATCH ... AGAINST, chỉ mục FULLTEXT được dùng và "
           "truy vấn còn xếp hạng được theo độ liên quan.")

    H(doc, "4.3.2. Giao dịch khi đặt hàng", level=3)
    P(doc, "Luồng đặt hàng là chỗ duy nhất trong hệ thống mà một yêu cầu của "
           "người dùng phải sửa nhiều bảng cùng lúc: trừ tồn kho ở "
           "bien_the_san_pham, tạo dòng ở don_hang, tạo các dòng ở "
           "chi_tiet_don_hang, tăng da_su_dung ở ma_giam_gia, ghi dòng đầu "
           "tiên vào lich_su_trang_thai_don_hang, và xoá giỏ ở gio_hang. Nếu "
           "bất kỳ bước nào lỗi, tất cả phải được cuộn lại.")
    CODE(doc, """@Service
public class DonHangService {

    /** Ngưỡng miễn phí vận chuyển và phí cố định. */
    public static final BigDecimal NGUONG_MIEN_PHI = new BigDecimal("500000");
    public static final BigDecimal PHI_CO_DINH    = new BigDecimal("30000");

    @Transactional
    public DonHang taoDonHang(Long gioHangId, Long nguoiDungId,
                              String tenNguoiNhan, String soDienThoaiNhan,
                              String diaChiGiao, String maGiamGiaStr,
                              PhuongThucThanhToan phuongThuc, String ghiChu) {

        GioHang gio = gioHangRepository.findById(gioHangId).orElseThrow();
        List<ChiTietGioHang> dong = chiTietGioHangRepository
                .findByGioHangIdOrderByIdAsc(gioHangId);
        if (dong.isEmpty()) throw new IllegalStateException("Giỏ hàng trống");

        DonHang dh = new DonHang();
        dh.setMaDonHang(sinhMaDonHangDuyNhat());
        dh.setTenNguoiNhan(tenNguoiNhan);
        dh.setSoDienThoaiNhan(soDienThoaiNhan);
        dh.setDiaChiGiao(diaChiGiao);
        dh.setPhuongThucThanhToan(phuongThuc);
        dh.setGhiChu(ghiChu);
        if (nguoiDungId != null) {
            dh.setNguoiDung(nguoiDungRepository.getReferenceById(nguoiDungId));
        }

        BigDecimal tongHang = BigDecimal.ZERO;
        for (ChiTietGioHang ct : dong) {
            BienTheSanPham bt = ct.getBienThe();
            if (bt.getSoLuongTon() < ct.getSoLuong()) {
                throw new IllegalStateException(
                        "Sản phẩm " + bt.getMaSku() + " không đủ hàng");
            }
            bt.setSoLuongTon(bt.getSoLuongTon() - ct.getSoLuong());
            bienTheSanPhamRepository.save(bt);

            ChiTietDonHang ctDon = new ChiTietDonHang();
            ctDon.setBienThe(bt);
            ctDon.setTenSanPham(bt.getSanPham().getTenSanPham());  // ảnh chụp
            ctDon.setTenBienThe(bt.getTenBienThe());
            ctDon.setMaSku(bt.getMaSku());
            ctDon.setSoLuong(ct.getSoLuong());
            ctDon.setDonGia(BienTheSanPhamNghiepVu.giaHienHanh(bt));
            DonHangNghiepVu.themChiTiet(dh, ctDon);
            tongHang = tongHang.add(ctDon.getThanhTien());
        }
        dh.setTongTienHang(tongHang);

        BigDecimal giam = BigDecimal.ZERO;
        if (maGiamGiaStr != null && !maGiamGiaStr.isBlank()) {
            MaGiamGia ma = maGiamGiaRepository
                    .timMaConHieuLuc(maGiamGiaStr.trim(), LocalDateTime.now())
                    .orElseThrow(() -> new IllegalStateException(
                            "Mã giảm giá không hợp lệ hoặc đã hết hạn"));
            giam = MaGiamGiaTinhToan.tinhGiamGia(ma, tongHang);
            ma.setDaSuDung(ma.getDaSuDung() + 1);
            maGiamGiaRepository.save(ma);
            dh.setMaGiamGia(ma);
        }
        dh.setTienGiamGia(giam);
        dh.setPhiVanChuyen(tongHang.compareTo(NGUONG_MIEN_PHI) >= 0
                ? BigDecimal.ZERO : PHI_CO_DINH);
        DonHangNghiepVu.tinhLaiTongTien(dh);   // khớp ràng buộc CHECK

        DonHang daLuu = donHangRepository.save(dh);
        DonHangNghiepVu.chuyenTrangThai(daLuu, TrangThaiDonHang.CHO_XAC_NHAN,
                null, "Khách đặt hàng");

        // Xoá giỏ sau khi đơn đã lưu thành công
        chiTietGioHangRepository.xoaTatCaTheoGioHang(gioHangId);
        gioHangRepository.delete(gio);

        return daLuu;
    }
}""", caption="Phương thức tạo đơn hàng - toàn bộ nằm trong một giao dịch",
         lang="java")

    P(doc, "Việc kiểm tra tồn kho và trừ tồn kho nằm sát nhau trong cùng một "
           "giao dịch, và bản thân cột có ràng buộc CHECK >= 0. Nếu hai giao "
           "dịch chạy song song, giao dịch thứ hai sẽ bị MySQL từ chối ở bước "
           "ghi chứ không âm kho. Tầng ứng dụng kiểm tra trước chỉ để có thông "
           "báo lỗi thân thiện; tính đúng đắn cuối cùng do CSDL bảo đảm.")

    # ------------------------------------------------------------------
    H(doc, "4.4. Kết quả kiểm thử ràng buộc", level=2)
    P(doc, "Phần này kiểm chứng rằng các ràng buộc khai báo ở Chương 3 thực "
           "sự có hiệu lực, chứ không chỉ tồn tại trên giấy. Mỗi ca kiểm thử "
           "là một câu lệnh INSERT cố tình vi phạm, chạy trực tiếp trên "
           "MySQL chứ không qua giao diện, để chứng minh ràng buộc nằm ở tầng "
           "CSDL.")
    TABLE(doc, ["Mã", "Ca kiểm thử", "Dữ liệu vi phạm", "Kết quả thực tế"],
          [["TC-01", "Tổng tiền sai công thức",
            "tong_tien_hang=100000, tien_giam_gia=0, "
            "phi_van_chuyen=30000, tong_thanh_toan=999999",
            "ERROR 3819: Check constraint 'ck_don_hang_cong_thuc' is violated."],
           ["TC-02", "Giá khuyến mại lớn hơn giá bán",
            "gia_ban=100000, gia_khuyen_mai=200000",
            "ERROR 3819: Check constraint 'ck_bien_the_gia_km' is violated."],
           ["TC-03", "Trùng mã SKU",
            "Chèn bản ghi có ma_sku='OL-001-H20' đã tồn tại",
            "ERROR 1062: Duplicate entry 'OL-001-H20' for key "
            "'bien_the_san_pham.uq_bien_the_sku'"],
           ["TC-04", "Mã giảm giá phần trăm vượt 100",
            "loai_giam='PHAN_TRAM', gia_tri=150",
            "ERROR 3819: Check constraint 'ck_mgg_phan_tram' is violated."],
           ["TC-05", "Số điện thoại sai định dạng ở bảng liên hệ",
            "so_dien_thoai='123'",
            "ERROR 3819: Check constraint 'ck_lien_he_sdt' is violated."],
           ["TC-06", "Số điện thoại người nhận sai định dạng",
            "so_dien_thoai_nhan='999'",
            "ERROR 3819: Check constraint 'ck_don_hang_sdt' is violated."],
           ["TC-07", "Xoá biến thể đã bán",
            "DELETE bien_the_san_pham WHERE id nằm trong chi_tiet_don_hang",
            "ERROR 1451: Cannot delete or update a parent row: a foreign key "
            "constraint fails"]],
          [1.4, 4.0, 4.6, 5.0], size=9,
          align_cols=["c", "l", "l", "l"],
          caption="Bảng 4.3. Kết quả kiểm thử các ràng buộc toàn vẹn")

    P(doc, "Hai ca TC-05 và TC-06 là kết quả của một phát hiện trong quá "
           "trình kiểm thử. Ban đầu chỉ ba bảng nguoi_dung, dia_chi_giao_hang "
           "và don_hang có ràng buộc định dạng số điện thoại, còn lien_he và "
           "nha_cung_cap thì không. Khi thử chèn số '123' vào bảng lien_he, "
           "câu lệnh thành công – tức dữ liệu rác vẫn lọt vào được. Hai ràng "
           "buộc ck_lien_he_sdt và ck_ncc_sdt đã được bổ sung sau phát hiện "
           "này, nâng tổng số CHECK từ 21 lên 24.")

    P(doc, "Với ca TC-01, đây là ràng buộc có giá trị thực tiễn cao nhất. "
           "Nếu chỉ kiểm tra ở tầng ứng dụng, một thao tác sửa tay trên công "
           "cụ quản trị CSDL hoặc một lỗi trong mã tính toán đều có thể tạo "
           "ra đơn hàng chênh lệch tiền mà không ai phát hiện cho tới khi đối "
           "soát. Việc đặt công thức vào CHECK khiến sai lệch trở thành bất "
           "khả thi về mặt kỹ thuật.")

    # ------------------------------------------------------------------
    H(doc, "4.5. Kết quả truy vấn thống kê", level=2)
    P(doc, "Phần này trình bày kết quả các truy vấn báo cáo chạy trên dữ liệu "
           "mẫu, kèm câu lệnh để người đọc kiểm chứng lại. Quy ước tính doanh "
           "thu được chọn là chỉ tính các đơn đã giao thành công, không tính "
           "đơn huỷ và đơn hoàn trả – đây là quy ước bảo thủ, tránh ghi nhận "
           "doanh thu cho hàng chưa tới tay khách.")

    H(doc, "4.5.1. Doanh thu theo tháng", level=3)
    CODE(doc, """SELECT DATE_FORMAT(ngay_dat, '%Y-%m') AS thang,
       COUNT(*)                AS so_don,
       SUM(tong_thanh_toan)    AS doanh_thu
FROM don_hang
WHERE trang_thai = 'DA_GIAO'
GROUP BY thang
ORDER BY thang;""", caption="Truy vấn doanh thu theo tháng", lang="sql")
    TABLE(doc, ["Tháng", "Số đơn đã giao", "Doanh thu (đồng)"],
          [["2026-11", "4", "2.553.200"],
           ["2026-12", "1", "1.149.000"],
           ["Tổng", "5", "3.702.200"]],
          [4.0, 4.4, 6.6], size=10,
          align_cols=["l", "c", "r"],
          caption="Bảng 4.4. Kết quả doanh thu theo tháng")

    H(doc, "4.5.2. Sản phẩm bán chạy", level=3)
    CODE(doc, """SELECT ct.ma_sku, ct.ten_san_pham,
       SUM(ct.so_luong)       AS da_ban,
       SUM(ct.thanh_tien)     AS doanh_thu
FROM chi_tiet_don_hang ct
JOIN don_hang dh ON dh.id = ct.don_hang_id
WHERE dh.trang_thai = 'DA_GIAO'
GROUP BY ct.ma_sku, ct.ten_san_pham
ORDER BY da_ban DESC;""", caption="Truy vấn sản phẩm bán chạy", lang="sql")
    TABLE(doc, ["Hạng", "Mã SKU", "Tên sản phẩm", "Đã bán", "Doanh thu"],
          [["1", "OL-008-HQ", "Hộp Quà Tết Trà Olong Cao Cấp", "2", "2.500.000"],
           ["2", "OL-001-H40", "Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói",
            "2", "530.000"],
           ["3", "OL-001-H20", "Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói",
            "1", "129.000"],
           ["4", "OL-006-H20", "Trà Ô Long Ướp Hương Sen Túi Lọc", "1",
            "169.000"],
           ["5", "OL-003-T100", "Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói", "1",
            "430.000"]],
          [1.2, 2.8, 6.2, 1.6, 3.2], size=9.5,
          align_cols=["c", "l", "l", "c", "r"],
          caption="Bảng 4.5. Năm sản phẩm bán chạy nhất")

    P(doc, "Bảng 4.5 cho thấy một đặc điểm của dữ liệu mẫu: sản phẩm bán nhiều "
           "nhất theo số lượng không phải sản phẩm mang lại doanh thu cao "
           "nhất. Hộp quà Tết chỉ bán hai chiếc nhưng đóng góp 2,5 triệu "
           "đồng, gấp gần năm lần hai dòng tiếp theo. Đây chính là lý do "
           "không nên đánh giá sản phẩm chỉ bằng số lượng bán – một kết luận "
           "chỉ thấy được khi có cả hai cột trong cùng báo cáo.")

    H(doc, "4.5.3. Doanh thu theo danh mục", level=3)
    CODE(doc, """SELECT dm.ten_danh_muc,
       SUM(ct.so_luong)   AS da_ban,
       SUM(ct.thanh_tien) AS doanh_thu
FROM chi_tiet_don_hang ct
JOIN don_hang dh        ON dh.id = ct.don_hang_id
JOIN bien_the_san_pham bt ON bt.id = ct.bien_the_id
JOIN san_pham sp        ON sp.id = bt.san_pham_id
JOIN danh_muc dm        ON dm.id = sp.danh_muc_id
WHERE dh.trang_thai = 'DA_GIAO'
GROUP BY dm.ten_danh_muc
ORDER BY doanh_thu DESC;""", caption="Truy vấn doanh thu theo danh mục",
         lang="sql")
    TABLE(doc, ["Danh mục", "Đã bán", "Doanh thu (đồng)"],
          [["Hộp quà Tết", "2", "2.500.000"],
           ["Trà Ô Long túi lọc", "4", "1.089.000"],
           ["Phụ kiện trà", "1", "520.000"],
           ["Trà Ô Long lá rời", "1", "299.000"],
           ["Trà Ô Long ướp hương", "1", "169.000"]],
          [6.4, 2.6, 6.0], size=10,
          align_cols=["l", "c", "r"],
          caption="Bảng 4.6. Doanh thu theo danh mục sản phẩm")

    P(doc, "Truy vấn này đi qua bốn phép nối: từ chi tiết đơn hàng sang biến "
           "thể, sang sản phẩm, sang danh mục. Đây là minh chứng cho lý do "
           "phải chuẩn hoá: nếu danh mục được lưu lặp trong từng dòng chi "
           "tiết đơn hàng, việc gộp theo danh mục sẽ phải xử lý các biến thể "
           "chính tả của cùng một tên danh mục.")

    # ------------------------------------------------------------------
    H(doc, "4.6. Kiến trúc triển khai và phân quyền", level=2)
    P(doc, "Hình 4.1 trình bày cách các thành phần được bố trí khi hệ thống "
           "chạy. Trình duyệt của người dùng chỉ nói chuyện với tầng ứng dụng "
           "qua giao thức HTTP; tầng ứng dụng là nơi duy nhất mở kết nối tới "
           "MySQL. Cách bố trí này có một hệ quả bảo mật cụ thể: cổng 3399 của "
           "MySQL không cần mở ra ngoài, và mọi thao tác ghi đều đi qua tầng "
           "ứng dụng – nơi có thể ghi nhật ký và kiểm tra quyền.")
    FIGURE(doc, "figures/hinh_5_1_trien_khai.png",
           "Hình 4.1. Kiến trúc triển khai hệ thống", width_cm=15.4)
    P(doc, "Một điểm đáng chú ý ở tầng CSDL: cả bốn tệp SQL đều được nạp một "
           "lần và không có cơ chế tự động cập nhật lược đồ khi khởi động. "
           "Tham số ddl-auto được đặt bằng none đúng vì lý do này – Hibernate "
           "không được phép tự sửa cấu trúc bảng. Trong một đề tài về thiết kế "
           "CSDL, để công cụ tự sinh lược đồ sẽ làm mất chính đối tượng mà đề "
           "tài cần chứng minh.")

    H(doc, "4.6.1. Xác thực và phân quyền", level=3)
    P(doc, "Hình 4.2 mô tả trình tự xử lý một lần đăng nhập. Điểm cần lưu ý "
           "nằm ở bước kiểm tra trạng thái tài khoản: người dùng bị khoá hoặc "
           "chưa xác thực bị chặn ngay tại bước nạp thông tin, trước khi mật "
           "khẩu được đối chiếu. Nhờ vậy, một tài khoản đã bị khoá không thể "
           "dùng mật khẩu đúng để đăng nhập, và thông báo trả về cũng không "
           "tiết lộ mật khẩu có đúng hay không.")
    FIGURE(doc, "figures/hinh_4_1_tuan_tu_dang_nhap.png",
           "Hình 4.2. Trình tự xử lý đăng nhập và phân quyền", width_cm=15.2)
    P(doc, "Ba vai trò trong bảng vai_tro được ánh xạ thành ba quyền của "
           "Spring Security: ROLE_ADMIN, ROLE_NHANVIEN và ROLE_KHACHHANG. Khu "
           "vực /quan-tri/** yêu cầu một trong hai quyền đầu; khu vực "
           "/tai-khoan/** và /thanh-toan/** yêu cầu đã đăng nhập; phần còn "
           "lại mở công khai. Việc phân quyền dựa trên mã vai trò chứ không "
           "dựa trên tên người dùng, nên thêm một nhân viên mới chỉ là thêm "
           "một dòng trong bảng nguoi_dung, không phải sửa cấu hình.")

    # ------------------------------------------------------------------
    H(doc, "4.7. Kết quả giao diện", level=2)
    P(doc, "Để chứng minh CSDL không chỉ tồn tại mà còn phục vụ được một ứng "
           "dụng thật, một website hoàn chỉnh đã được xây dựng trên schema "
           "này. Website có hai phần: khu vực khách hàng gồm mười hai trang và "
           "khu vực quản trị gồm mười hai trang. Toàn bộ ảnh dưới đây chụp trực "
           "tiếp từ ứng dụng đang chạy, không phải ảnh dựng.")
    P(doc, "Phần mã nguồn gồm 97 tệp Java với 10.270 dòng, 34 tệp khuôn mẫu "
           "Thymeleaf với 3.720 dòng, 1.938 dòng CSS và JavaScript, cùng "
           "1.154 dòng mã SQL. Tỷ lệ này phản ánh đúng trọng tâm của đề tài: "
           "phần CSDL chiếm khoảng một phần tám khối lượng mã nhưng là phần "
           "quyết định tính đúng đắn của toàn hệ thống.")

    H(doc, "4.7.1. Khu vực khách hàng", level=3)
    FIGURE(doc, "figures/giao-dien/01-trang-chu.png",
           "Hình 4.3. Trang chủ - giới thiệu thương hiệu và sản phẩm nổi bật",
           width_cm=15.0)
    P(doc, "Trang chủ là nơi thể hiện rõ nhất yêu cầu “vừa giới thiệu vừa bán "
           "hàng”. Khối đầu trang đặt câu chuyện thương hiệu cạnh nút mua "
           "hàng, không tách rời hai mục đích. Bên dưới là bốn khối dữ liệu "
           "đều đọc từ CSDL: sản phẩm nổi bật lấy theo cờ noi_bat, thương "
           "hiệu lấy từ bảng thuong_hieu, sản phẩm xem nhiều sắp theo luot_xem, "
           "và bài viết mới lấy theo ngay_dang.")

    FIGURE(doc, "figures/giao-dien/02-danh-sach-san-pham.png",
           "Hình 4.4. Trang danh sách sản phẩm với bộ lọc và sắp xếp",
           width_cm=15.0)
    P(doc, "Trang danh sách là nơi các chỉ mục ở mục 3.7.3 phát huy tác dụng. "
           "Bộ lọc bên trái gồm danh mục, thương hiệu và khoảng giá; thanh "
           "sắp xếp cho phép chọn giá tăng, giá giảm, bán chạy, đánh giá cao "
           "hoặc tên. Mỗi lựa chọn tương ứng một truy vấn khác nhau, và mỗi "
           "truy vấn đều có chỉ mục đi kèm.")

    FIGURE(doc, "figures/giao-dien/03-chi-tiet-san-pham.png",
           "Hình 4.5. Trang chi tiết sản phẩm - thư viện ảnh, quy cách, đánh giá",
           width_cm=15.0)
    P(doc, "Trang chi tiết minh hoạ trực tiếp việc tách sản phẩm thành hai "
           "bảng. Phần thông tin chung (tên, mô tả, xuất xứ, thành phần, hướng "
           "dẫn pha) đọc từ san_pham. Khối chọn quy cách bên phải đọc từ "
           "bien_the_san_pham, mỗi lựa chọn kèm giá riêng và tình trạng còn "
           "hàng riêng. Nhờ tách như vậy, cùng một sản phẩm hiển thị được ba "
           "quy cách mà không phải nhân bản phần mô tả ba lần.")

    FIGURE(doc, "figures/giao-dien/04-gio-hang.png",
           "Hình 4.6. Trang giỏ hàng", width_cm=14.4)
    P(doc, "Giỏ hàng hoạt động được cả với khách chưa đăng nhập, nhờ cột "
           "ma_phien trong bảng gio_hang. Khi khách đăng nhập, giỏ của phiên "
           "được gộp vào giỏ tài khoản thay vì bị bỏ đi – đây là chi tiết nhỏ "
           "nhưng ảnh hưởng trực tiếp tới trải nghiệm, vì người dùng thường "
           "chọn hàng trước rồi mới đăng nhập khi thanh toán.")

    FIGURE(doc, "figures/giao-dien/05-thanh-toan.png",
           "Hình 4.7. Trang thanh toán", width_cm=13.6)
    P(doc, "Trang thanh toán hiển thị đầy đủ bốn thành phần của công thức tính "
           "tiền: tạm tính, tiền giảm giá, phí vận chuyển và tổng thanh toán. "
           "Bốn con số này chính là bốn cột trong bảng don_hang, và ràng buộc "
           "ck_don_hang_cong_thuc bảo đảm chúng luôn khớp với nhau.")

    FIGURE(doc, "figures/giao-dien/10-tra-cuu-don.png",
           "Hình 4.8. Trang tra cứu đơn hàng theo mã", width_cm=14.0)
    P(doc, "Trang tra cứu cho phép tìm đơn bằng mã mà không cần đăng nhập, "
           "phục vụ khách vãng lai. Phần dòng thời gian bên dưới đọc từ bảng "
           "lich_su_trang_thai_don_hang – mỗi mốc là một dòng riêng, không "
           "phải một cột bị ghi đè. Đây là điểm khác biệt căn bản so với cách "
           "quản lý bằng bảng tính đã nêu ở mục 3.1.")

    FIGURE(doc, "figures/giao-dien/06-bai-viet.png",
           "Hình 4.9. Trang danh sách bài viết giới thiệu", width_cm=14.2)
    P(doc, "Phần nội dung giới thiệu gồm tám bài chia ba danh mục: câu chuyện "
           "thương hiệu, kiến thức về trà và tin tức ưu đãi. Bài viết lưu nội "
           "dung dưới dạng HTML trong cột noi_dung, cho phép định dạng tiêu "
           "đề phụ, danh sách và ảnh minh hoạ mà không cần thêm cột.")

    FIGURE(doc, "figures/giao-dien/09-lien-he.png",
           "Hình 4.10. Trang liên hệ", width_cm=14.2)
    P(doc, "Biểu mẫu liên hệ ghi vào bảng lien_he với trạng thái MOI, để nhân "
           "viên theo dõi được những liên hệ chưa xử lý. Số điện thoại ở đây "
           "chịu ràng buộc định dạng vừa bổ sung sau ca kiểm thử TC-05.")

    H(doc, "4.7.2. Khu vực quản trị", level=3)
    FIGURE(doc, "figures/giao-dien/13-quan-tri-tong-quan.png",
           "Hình 4.11. Trang tổng quan quản trị", width_cm=15.2)
    P(doc, "Trang tổng quan gộp bốn nhóm số liệu đều lấy từ các truy vấn gộp: "
           "doanh thu tháng, số đơn hôm nay, số đơn chờ xác nhận và số sản "
           "phẩm đang bán. Biểu đồ cột bên trái dựng bằng CSS thuần, không "
           "dùng thư viện đồ hoạ, nhờ đó trang tải nhanh và không phụ thuộc "
           "mạng. Khối cảnh báo tồn kho dùng chỉ mục idx_bt_ton để tìm nhanh "
           "các biến thể có số lượng tồn dưới ngưỡng.")

    FIGURE(doc, "figures/giao-dien/14-quan-tri-don-hang.png",
           "Hình 4.12. Trang quản lý đơn hàng", width_cm=15.2)
    P(doc, "Danh sách đơn có chip lọc theo từng trạng thái kèm số đếm, giúp "
           "nhân viên thấy ngay còn bao nhiêu đơn đang chờ. Nhãn trạng thái "
           "được tô màu theo một hàm ánh xạ khai báo trong enum, nên màu sắc "
           "luôn khớp với giá trị lưu trong CSDL thay vì phải cập nhật thủ "
           "công ở nhiều chỗ.")

    FIGURE(doc, "figures/giao-dien/15-quan-tri-chi-tiet-don.png",
           "Hình 4.13. Trang chi tiết đơn hàng và đổi trạng thái",
           width_cm=15.0)
    P(doc, "Trang chi tiết là nơi nghiệp vụ trạng thái được thực thi. Ô chọn "
           "chỉ liệt kê những trạng thái kế tiếp hợp lệ theo luồng đã định, "
           "nên nhân viên không thể nhảy cóc từ “chờ xác nhận” sang “đã giao”. "
           "Mỗi lần đổi đều ghi thêm một dòng vào bảng lịch sử, kèm người "
           "thực hiện và thời điểm.")

    FIGURE(doc, "figures/giao-dien/16-quan-tri-san-pham.png",
           "Hình 4.14. Trang quản lý sản phẩm", width_cm=15.2)
    P(doc, "Danh sách sản phẩm hiển thị ảnh đại diện, mã sản phẩm, danh mục, "
           "giá niêm yết, số biến thể và điểm đánh giá trung bình. Cột điểm "
           "đánh giá đọc từ san_pham.diem_danh_gia – giá trị đã tính sẵn thay "
           "vì tính lại bằng phép gộp mỗi lần tải trang.")

    FIGURE(doc, "figures/giao-dien/17-quan-tri-sua-san-pham.png",
           "Hình 4.15. Trang sửa sản phẩm và danh sách biến thể",
           width_cm=15.2)
    P(doc, "Trang sửa cho thấy quan hệ một-nhiều giữa sản phẩm và biến thể "
           "trong thực tế vận hành: phần trên sửa thông tin chung, phần dưới "
           "liệt kê từng quy cách kèm mã SKU, giá bán, giá khuyến mại và tồn "
           "kho. Đây chính là phần dữ liệu mà cách quản lý bằng bảng tính "
           "phải nhân bản nhiều lần.")

    FIGURE(doc, "figures/giao-dien/18-quan-tri-danh-gia.png",
           "Hình 4.16. Trang duyệt đánh giá", width_cm=15.2)
    P(doc, "Đánh giá mới ở trạng thái chờ duyệt và chưa hiển thị ra ngoài. "
           "Khi nhân viên duyệt, trạng thái đổi và điểm trung bình của sản "
           "phẩm được tính lại ngay trong cùng thao tác, nhờ đó hai nơi dữ "
           "liệu không bao giờ lệch nhau.")

    FIGURE(doc, "figures/giao-dien/20-quan-tri-nguoi-dung.png",
           "Hình 4.17. Trang quản lý người dùng", width_cm=15.2)
    P(doc, "Trang người dùng hiển thị vai trò và trạng thái tài khoản. Ba giá "
           "trị trạng thái HOAT_DONG, BI_KHOA, CHO_XAC_THUC quyết định việc "
           "đăng nhập có được phép hay không; tài khoản bị khoá bị chặn ngay "
           "ở bước xác thực chứ không chỉ ẩn giao diện.")

    FIGURE(doc, "figures/giao-dien/22-quan-tri-hinh-anh.png",
           "Hình 4.18. Trang quản lý hình ảnh", width_cm=15.2)
    P(doc, "Trang quản lý hình ảnh gom mọi chỗ dùng ảnh của hệ thống về một "
           "nơi, chia thành năm nhóm: ảnh sản phẩm, ảnh đại diện bài viết, "
           "logo thương hiệu, ảnh người dùng và ảnh giao diện. Ảnh sản phẩm "
           "được quản lý theo quan hệ một-nhiều đã thiết kế ở Chương 3: một "
           "sản phẩm giữ nhiều ảnh, đúng một ảnh được đánh dấu là ảnh chính "
           "và luôn đứng đầu danh sách nhờ chỉ thị sắp xếp khai báo trên "
           "quan hệ. Khi xoá ảnh chính, hệ thống tự đôn ảnh kế tiếp lên "
           "thay vì để sản phẩm không còn ảnh đại diện.")
    P(doc, "Nhóm ảnh giao diện giải quyết một điểm yếu của bản trước: ảnh "
           "bìa trang chủ, bản đồ showroom hay ảnh cột trái trang đăng nhập "
           "từng được ghi cứng trong mã nguồn, muốn thay phải sửa tệp khuôn "
           "mẫu rồi dựng lại ứng dụng. Nay mỗi vị trí ảnh là một dòng trong "
           "bảng anh_giao_dien, tra theo khoá kỹ thuật; cột duong_dan để "
           "trống nghĩa là dùng ảnh mặc định đóng gói sẵn, nên giao diện "
           "không bao giờ hiện ảnh hỏng kể cả khi quản trị viên gỡ ảnh.")
    P(doc, "Mọi ảnh tải lên đều đi qua một lớp kiểm tra duy nhất dùng chung "
           "cho cả năm nhóm: giới hạn 5 MB mỗi tệp, chỉ nhận bốn định dạng "
           "JPG, PNG, WEBP và GIF, đối chiếu phần mở rộng với kiểu nội dung, "
           "kiểm chữ ký số ở đầu tệp và buộc thư viện ảnh giải mã được để "
           "đọc kích thước. Bước cuối này chặn được thủ thuật đổi tên một "
           "tệp văn bản thành .png, vì tệp tuy có chữ ký đúng nhưng không "
           "giải mã thành ảnh. Tên tệp luôn được sinh lại bằng UUID nên "
           "không thể ghi đè tệp có sẵn hay dùng đường dẫn ../ để thoát ra "
           "ngoài thư mục tải lên.")

    FIGURE(doc, "figures/giao-dien/23-quan-tri-tao-san-pham.png",
           "Hình 4.19. Trang thêm sản phẩm mới", width_cm=13.4)
    P(doc, "Bản trước chỉ cho sửa những bản ghi đã có, muốn thêm sản phẩm "
           "phải nạp thẳng vào CSDL. Trang thêm sản phẩm khép kín vòng đời "
           "dữ liệu ngay trong giao diện quản trị: nhập thông tin, chọn danh "
           "mục và thương hiệu, tải ảnh, khai báo biến thể đầu tiên. Ba "
           "trường sinh tự động là mã sản phẩm, đường dẫn và ngày tạo, nhờ "
           "vậy người dùng không phải ghi nhớ quy ước đặt mã.")
    P(doc, "Mã sản phẩm được gợi ý theo dãy OL-001, OL-002 … bằng cách đọc "
           "mã lớn nhất hiện có rồi cộng một, có kiểm tra trùng trước khi "
           "dùng. Đường dẫn thân thiện sinh từ tên sản phẩm qua một hàm bỏ "
           "dấu tiếng Việt dùng chuẩn phân rã Unicode, thêm hậu tố số nếu đã "
           "có bài viết hay sản phẩm trùng đường dẫn. Biểu mẫu bắt buộc phải "
           "có biến thể, vì sản phẩm không có biến thể thì trang chi tiết "
           "khoá nút thêm vào giỏ và khách không thể mua.")
    P(doc, "Biểu mẫu được dùng chung cho hai chế độ thêm và sửa, phân biệt "
           "bằng một cờ trạng thái. Cách này tránh hai tệp khuôn mẫu gần "
           "giống nhau phải sửa song song mỗi khi thêm trường, đổi lại phần "
           "kiểm tra dữ liệu phải đặt ở tầng nghiệp vụ để cả hai đường đi "
           "đều được bảo vệ như nhau.")

    FIGURE(doc, "figures/giao-dien/24-quan-tri-tao-bai-viet.png",
           "Hình 4.20. Trang thêm bài viết mới", width_cm=15.2)
    P(doc, "Bài viết dùng chung cơ chế với sản phẩm nhưng có thêm hai điểm "
           "riêng. Thứ nhất, ngày đăng không do người dùng nhập mà do hệ "
           "thống đặt đúng lúc chuyển trạng thái sang “Đã đăng”, và bị xoá "
           "khi bài quay về “Nháp”, nhờ đó ngày đăng luôn phản ánh lần công "
           "khai gần nhất. Thứ hai, tác giả lấy từ phiên đăng nhập chứ không "
           "từ trường ẩn trong biểu mẫu, nên người dùng không thể mạo danh "
           "người khác khi tạo bài.")
    P(doc, "Khi xoá một bài viết, tệp ảnh đại diện của nó cũng bị xoá khỏi "
           "đĩa, tránh tích tụ tệp mồ côi theo thời gian. Với sản phẩm thì "
           "việc xoá bị chặn nếu đã phát sinh đơn hàng hoặc phiếu nhập kho: "
           "khoá ngoại trong CSDL đặt chế độ hạn chế đúng cho hai bảng này, "
           "và tầng nghiệp vụ kiểm tra trước để trả về thông báo tiếng Việt "
           "thay vì để CSDL báo lỗi kỹ thuật. Người dùng được hướng dẫn "
           "chuyển trạng thái sang “Ngừng bán”, cách này giữ nguyên lịch sử "
           "bán hàng và các báo cáo doanh thu về sau.")

    # ------------------------------------------------------------------
    H(doc, "4.8. Đánh giá kết quả đạt được", level=2)
    P(doc, "Đối chiếu với mục tiêu đặt ra ở Chương 1, đề tài đã hoàn thành "
           "các nội dung sau.")
    BULLETS(doc, [
        [("Thiết kế và tạo lập được CSDL 23 bảng", True, False),
         (" đúng yêu cầu nghiệp vụ của một website vừa giới thiệu vừa bán "
          "trà, có đủ phần danh mục, sản phẩm, kho, bán hàng và nội dung.",
          False, False)],
        [("Khai báo được 26 khoá ngoại, 24 ràng buộc CHECK và 76 chỉ mục",
         True, False),
         (", trong đó có những ràng buộc biểu thức ở mức bảng như công thức "
          "tổng tiền đơn hàng và cột sinh tự động cho thành tiền.", False,
          False)],
        [("Kiểm chứng ràng buộc bằng bảy ca thử trực tiếp trên MySQL", True,
         False),
         (", tất cả đều bị từ chối đúng như thiết kế, bao gồm hai ca dẫn tới "
          "việc bổ sung ràng buộc còn thiếu.", False, False)],
        [("Xây dựng được tầng truy cập dữ liệu bằng Java", True, False),
         (" với 85 tệp, áp dụng Spring Data JPA, tách quy tắc nghiệp vụ khỏi "
          "lớp thực thể và bao toàn bộ luồng đặt hàng trong một giao dịch.",
          False, False)],
        [("Xây dựng được website hoàn chỉnh 21 trang", True, False),
         (" chạy trên schema này, chứng minh CSDL không chỉ đúng về lý thuyết "
          "mà vận hành được trong thực tế.", False, False)],
        [("Nạp được bộ dữ liệu mẫu có ý nghĩa", True, False),
         (" phủ đủ các trạng thái nghiệp vụ, để các truy vấn thống kê và các "
          "ca kiểm thử đều có dữ liệu thật mà chạy.", False, False)],
    ])


def chuong_5(doc):
    H(doc, "CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", level=1,
      page_break_before=True)

    H(doc, "5.1. Kết luận", level=2)
    P(doc, "Đề tài đặt ra một bài toán hẹp và cụ thể: xây dựng cơ sở dữ liệu "
           "cho website giới thiệu và bán các sản phẩm trà thương hiệu Trà "
           "Olong. Kết quả là một schema 23 bảng, chạy trên MySQL 8.4, kèm "
           "một ứng dụng Spring Boot hoàn chỉnh để chứng minh schema vận hành "
           "được.")
    P(doc, "Điều đáng nói nhất không nằm ở số lượng bảng mà ở chỗ các ràng "
           "buộc nghiệp vụ đã được đẩy xuống tầng CSDL. Công thức tính tổng "
           "tiền đơn hàng, giới hạn giá khuyến mại phải nhỏ hơn giá bán, định "
           "dạng số điện thoại, số lượt dùng mã giảm giá không vượt số lượt "
           "phát hành – tất cả đều là ràng buộc khai báo, có hiệu lực với mọi "
           "đường ghi dữ liệu. Cách làm này khác về bản chất so với việc kiểm "
           "tra trong mã ứng dụng: mã ứng dụng có thể bị bỏ qua bởi một "
           "script sửa dữ liệu, còn ràng buộc CSDL thì không.")
    P(doc, "Ba quyết định thiết kế có ảnh hưởng lớn nhất tới chất lượng kết "
           "quả. Thứ nhất là tách sản phẩm thành hai bảng san_pham và "
           "bien_the_san_pham, cho phép một sản phẩm có nhiều quy cách với "
           "giá và tồn kho riêng mà không lặp phần mô tả. Thứ hai là đưa lịch "
           "sử trạng thái đơn hàng thành bảng riêng thay vì một cột bị ghi "
           "đè, đổi lấy việc phải nối thêm một bảng khi truy vấn nhưng giữ "
           "được toàn bộ dấu vết xử lý. Thứ ba là chép lại tên sản phẩm và "
           "đơn giá vào chi tiết đơn hàng – một vi phạm dạng chuẩn ba có chủ "
           "ý, để hoá đơn cũ không bị thay đổi khi cửa hàng cập nhật giá.")
    P(doc, "Về phía hạn chế, cần nói rõ ba điểm. Thứ nhất, CSDL chưa có cơ "
           "chế phân vùng hay lưu trữ lạnh, nên khi số đơn lên tới hàng trăm "
           "nghìn, các bảng chi_tiet_don_hang và lich_su_trang_thai_don_hang "
           "sẽ phình ra và làm chậm truy vấn báo cáo. Thứ hai, việc tính "
           "doanh thu hiện thực hiện bằng truy vấn trực tiếp trên bảng gốc "
           "mỗi lần mở trang quản trị, chưa có bảng tổng hợp theo ngày. Thứ "
           "ba, phần kiểm thử mới dừng ở mức kiểm thử ràng buộc và kiểm thử "
           "thủ công qua giao diện, chưa có bộ kiểm thử tự động cho tầng "
           "nghiệp vụ.")

    H(doc, "5.2. Hướng phát triển", level=2)
    P(doc, "Sáu hướng dưới đây được sắp theo tỷ lệ giữa giá trị mang lại và "
           "công sức bỏ ra, từ cao xuống thấp.")
    TABLE(doc, ["Hướng phát triển", "Nội dung", "Lợi ích"],
          [["Bảng tổng hợp doanh thu theo ngày",
            "Thêm bảng thong_ke_ngay (ngay, so_don, doanh_thu, so_luong_ban) "
            "và một tác vụ định kỳ tổng hợp lại mỗi đêm từ bảng gốc",
            "Trang quản trị không phải gộp trên toàn bộ chi_tiet_don_hang; "
            "thời gian tải giữ nguyên khi dữ liệu tăng"],
           ["Kiểm thử tự động tầng nghiệp vụ",
            "Viết bộ kiểm thử bằng JUnit và một CSDL nhúng cho các luồng đặt "
            "hàng, huỷ đơn, hoàn kho, áp mã giảm giá",
            "Phát hiện hồi quy khi sửa mã; các ca kiểm thử ở mục 4.4 được "
            "chạy lại tự động thay vì thủ công"],
           ["Phân vùng bảng chi tiết",
            "Phân vùng chi_tiet_don_hang và lich_su_trang_thai_don_hang theo "
            "năm của ngay_dat bằng PARTITION BY RANGE",
            "Truy vấn báo cáo theo kỳ chỉ quét phân vùng liên quan; xoá dữ "
            "liệu cũ bằng DROP PARTITION thay vì DELETE"],
           ["Đánh giá có xác thực người mua",
            "Bổ sung ràng buộc nghiệp vụ kiểm tra người đánh giá đã có đơn đã "
            "giao chứa sản phẩm đó; hiện chỉ kiểm tra ở tầng ứng dụng",
            "Ngăn đánh giá không từ người mua thật; nếu làm được bằng trigger "
            "hoặc ràng buộc thì hiệu lực sẽ ở mức CSDL"],
           ["Tìm kiếm có xếp hạng và gợi ý",
            "Khai thác điểm số của MATCH ... AGAINST để xếp hạng kết quả; bổ "
            "sung bảng lưu từ khoá tìm kiếm để gợi ý",
            "Kết quả tìm kiếm liên quan hơn; có dữ liệu để cải thiện dần"],
           ["Nhật ký hệ thống có cấu trúc",
            "Hiện du_lieu_cu và du_lieu_moi lưu dạng JSON tự do; chuyển sang "
            "lược đồ cố định kèm chỉ mục theo bảng tác động và thời gian",
            "Truy vết được theo thời gian và theo đối tượng; phục vụ kiểm "
            "toán khi cần"]],
          [3.6, 7.0, 4.4], size=9.5,
          align_cols=["l", "l", "l"],
          caption="Bảng 5.1. Các hướng phát triển đề xuất")

    P(doc, "Trong sáu hướng trên, hai hướng đầu nên làm trước vì chúng giải "
           "quyết những hạn chế đã nêu ở mục 5.1 bằng chi phí thấp. Bốn hướng "
           "còn lại chỉ thực sự cần khi hệ thống được đưa vào vận hành với "
           "lưu lượng thật.")
    P(doc, "Một bài học phương pháp rút ra từ quá trình làm đề tài: phần khó "
           "nhất của việc thiết kế CSDL không phải là liệt kê đủ bảng, mà là "
           "quyết định chỗ nào được phép phi chuẩn hoá và chỗ nào không. Mọi "
           "trường hợp phi chuẩn hoá trong đề tài này đều xuất phát từ một "
           "yêu cầu cụ thể và đều đi kèm một cơ chế kiểm soát. Khi thiếu cơ "
           "chế kiểm soát, phi chuẩn hoá không còn là quyết định thiết kế mà "
           "trở thành lỗi.")
