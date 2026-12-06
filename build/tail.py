# -*- coding: utf-8 -*-
"""Tài liệu tham khảo và phần phụ lục."""
import json
import os

from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_lib import (P, RICH, BULLETS, H, TABLE, FIGURE, CAPTION, CODE,
                      NOTE_BOX, FONT)


def tai_lieu_tham_khao(doc):
    doc.add_page_break()
    P(doc, "TÀI LIỆU THAM KHẢO", bold=True, size=16, align="center",
      indent=0, space_after=14)

    nguon = [
        ("[1]", "Bộ Giáo dục và Đào tạo (2021). ",
         "Thông tư số 08/2021/TT-BGDĐT quy định về quản lý hoạt động "
         "thương mại điện tử trong cơ sở giáo dục đại học."),
        ("[2]", "Raghu Ramakrishnan, Johannes Gehrke (2003). ",
         "Database Management Systems, 3rd Edition. ",
         "McGraw-Hill. Chương 3 (mô hình quan hệ) và Chương 19 (chuẩn hoá)."),
        ("[3]", "Abraham Silberschatz, Henry F. Korth, S. Sudarshan (2019). ",
         "Database System Concepts, 7th Edition. ",
         "McGraw-Hill. Chương 2-4 (mô hình dữ liệu quan hệ) và Chương 7 "
         "(thiết kế lược đồ)."),
        ("[4]", "Oracle Corporation (2024). ",
         "MySQL 8.4 Reference Manual. ",
         "https://dev.mysql.com/doc/refman/8.4/en/ — tra cứu phần "
         "CREATE TABLE, CHECK constraints, InnoDB, Full-Text Search."),
        ("[5]", "Spring Team (2024). ",
         "Spring Framework Reference Documentation (6.1.x) và "
         "Spring Data JPA Reference (3.2.x). ",
         "https://docs.spring.io/ — tra cứu phần Spring MVC, Spring Security "
         "và Repository abstraction."),
        ("[6]", "Red Hat / Jakarta EE (2023). ",
         "Jakarta Persistence 3.1 Specification (JSR 338). ",
         "https://jakarta.ee/specifications/persistence/ — quy định về ánh xạ "
         "đối tượng - quan hệ, vòng đời thực thể và callback."),
        ("[7]", "Martin Fowler (2002). ",
         "Patterns of Enterprise Application Architecture. ",
         "Addison-Wesley. Phần Model-View-Controller và Data Transfer "
         "Object."),
        ("[8]", "Bộ môn Công nghệ phần mềm, Trường Đại học Công nghệ "
         "(2020). ", "Hướng dẫn viết và trình bày khóa luận tốt nghiệp. ",
         "Tài liệu lưu hành nội bộ. Dùng để tham khảo quy cách trình bày "
         "báo cáo, đánh số bảng biểu và hình vẽ."),
    ]
    for muc in nguon:
        so, tac_gia, ten = muc[0], muc[1], muc[2]
        phu = muc[3] if len(muc) > 3 else ""
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(1.2)
        p.paragraph_format.first_line_indent = Cm(-1.2)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 1.3
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p.add_run(so + " ")
        r.font.name = FONT
        r.font.size = Pt(13)
        r.bold = True
        r2 = p.add_run(tac_gia + ten)
        r2.font.name = FONT
        r2.font.size = Pt(13)
        r2.italic = True
        r3 = p.add_run(phu)
        r3.font.name = FONT
        r3.font.size = Pt(13)

    P(doc, "")
    NOTE_BOX(
        doc, "Ghi chú về tài liệu tham khảo",
        "Báo cáo tham khảo hai nhóm nguồn: giáo trình và tiêu chuẩn kỹ thuật "
        "(mục 2-7) để hình thành phương pháp thiết kế, và tài liệu tra cứu "
        "trực tuyến (mục 4-5) để bám đúng cú pháp của phiên bản phần mềm "
        "đang dùng. Mọi câu lệnh SQL trong Chương 4 đều đã được chạy thực tế "
        "trên MySQL 8.4 chứ không chỉ chép từ tài liệu.")


def phu_luc(doc):
    doc.add_page_break()
    P(doc, "PHỤ LỤC", bold=True, size=16, align="center", indent=0,
      space_after=6)
    P(doc, "Phụ lục gồm ba phần: toàn bộ mã định nghĩa dữ liệu của CSDL, mã "
           "nguồn tầng truy cập, và hướng dẫn chạy lại đề tài. Toàn bộ mã "
           "nguồn đầy đủ được nộp kèm báo cáo dưới dạng tệp nén.",
      space_after=14)

    # ------------------------------------------------------------------
    P(doc, "PHỤ LỤC A. TOÀN BỘ MÃ ĐỊNH NGHĨA DỮ LIỆU", bold=True, size=14,
      align="left", indent=0, space_after=10)
    P(doc, "Tệp 01_tao_csdl.sql dài 654 dòng, gồm 22 lệnh CREATE TABLE, 26 "
           "khoá ngoại, 24 ràng buộc CHECK và 76 chỉ mục. Dưới đây in nguyên "
           "văn phần định nghĩa của ba bảng then chốt nhất: bảng biến thể sản "
           "phẩm (nơi tập trung giá và tồn kho), bảng đơn hàng (nơi có ràng "
           "buộc công thức tiền) và bảng chi tiết đơn hàng (nơi có cột sinh "
           "tự động). Ba bảng này cũng là ba bảng được tham chiếu nhiều nhất "
           "trong Chương 3 và Chương 4.")
    P(doc, "")

    duong_dan = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "ddl_blocks.json")
    with open(duong_dan, encoding="utf-8") as f:
        khoi = json.load(f)

    for ten_bang, nhan in (("bien_the_san_pham",
                            "A.1. Bảng bien_the_san_pham"),
                           ("don_hang", "A.2. Bảng don_hang"),
                           ("chi_tiet_don_hang",
                            "A.3. Bảng chi_tiet_don_hang")):
        if ten_bang not in khoi:
            continue
        P(doc, nhan, bold=True, size=12.5, align="left", indent=0,
          space_before=10, space_after=6)
        CODE(doc, khoi[ten_bang], size=7.6, width_cm=15.6)

    # ------------------------------------------------------------------
    doc.add_page_break()
    P(doc, "PHỤ LỤC B. MÃ NGUỒN TẦNG TRUY CẬP DỮ LIỆU", bold=True, size=14,
      align="left", indent=0, space_after=10)
    P(doc, "Phần này in một lớp thực thể và một lớp nghiệp vụ tiêu biểu, để "
           "người đọc thấy được cách các ràng buộc ở Chương 3 được phản ánh "
           "vào mã Java. Lớp DonHangNghiepVu tách riêng khỏi lớp thực thể "
           "DonHang vì lớp thực thể chỉ nên chứa dữ liệu, còn các quy tắc "
           "tính toán nên nằm ở nơi có thể kiểm thử độc lập.")

    P(doc, "B.1. Lớp thực thể DonHang", bold=True, size=12.5, align="left",
      indent=0, space_before=10, space_after=6)
    CODE(doc, """@Entity
@Table(name = "don_hang")
public class DonHang {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "ma_don_hang", nullable = false,
            unique = true, length = 20)
    private String maDonHang;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "nguoi_dung_id")
    private NguoiDung nguoiDung;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "ma_giam_gia_id")
    private MaGiamGia maGiamGia;

    @Column(name = "ten_nguoi_nhan", nullable = false, length = 100)
    private String tenNguoiNhan;

    @Column(name = "so_dien_thoai_nhan", nullable = false, length = 11)
    private String soDienThoaiNhan;

    @Column(name = "dia_chi_giao", nullable = false)
    private String diaChiGiao;

    @Column(name = "tong_tien_hang", nullable = false,
            precision = 14, scale = 0)
    private BigDecimal tongTienHang;

    @Column(name = "tien_giam_gia", nullable = false,
            precision = 14, scale = 0)
    private BigDecimal tienGiamGia;

    @Column(name = "phi_van_chuyen", nullable = false,
            precision = 14, scale = 0)
    private BigDecimal phiVanChuyen;

    @Column(name = "tong_thanh_toan", nullable = false,
            precision = 14, scale = 0)
    private BigDecimal tongThanhToan;

    @Enumerated(EnumType.STRING)
    @Column(name = "phuong_thuc_thanh_toan", nullable = false)
    private PhuongThucThanhToan phuongThucThanhToan;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai", nullable = false)
    private TrangThaiDonHang trangThai;

    @Enumerated(EnumType.STRING)
    @Column(name = "trang_thai_thanh_toan", nullable = false)
    private TrangThaiThanhToan trangThaiThanhToan;

    /** Quan hệ tổng hợp: chi tiết đơn thuộc về đơn hàng. */
    @OneToMany(mappedBy = "donHang", cascade = CascadeType.ALL,
               orphanRemoval = true)
    private List<ChiTietDonHang> chiTiet = new ArrayList<>();

    @OneToMany(mappedBy = "donHang", cascade = CascadeType.ALL,
               orphanRemoval = true)
    private List<LichSuTrangThaiDonHang> lichSu = new ArrayList<>();

    // getter / setter ...
}""", size=7.4, width_cm=15.6)

    P(doc, "B.2. Lớp nghiệp vụ DonHangNghiepVu", bold=True, size=12.5,
      align="left", indent=0, space_before=10, space_after=6)
    CODE(doc, """public final class DonHangNghiepVu {

    private DonHangNghiepVu() { }

    /** Tính lại các cột tiền theo đúng công thức của ràng buộc
     *  ck_don_hang_cong_thuc để không bao giờ gửi xuống
     *  một dòng vi phạm CHECK. */
    public static void tinhLaiTongTien(DonHang dh) {
        BigDecimal hang = dh.getTongTienHang() == null
                ? BigDecimal.ZERO : dh.getTongTienHang();
        BigDecimal giam = dh.getTienGiamGia() == null
                ? BigDecimal.ZERO : dh.getTienGiamGia();
        BigDecimal phi  = dh.getPhiVanChuyen() == null
                ? BigDecimal.ZERO : dh.getPhiVanChuyen();

        if (giam.signum() < 0) giam = BigDecimal.ZERO;
        if (giam.compareTo(hang) > 0) giam = hang;   // không giảm quá

        dh.setTienGiamGia(giam);
        dh.setTongThanhToan(hang.subtract(giam).add(phi));
    }

    public static void themChiTiet(DonHang dh, ChiTietDonHang ct) {
        ct.setDonHang(dh);
        dh.getChiTiet().add(ct);
    }

    /** Chỉ cho huỷ khi đơn chưa ra khỏi kho. */
    public static boolean coTheHuy(DonHang dh) {
        return dh.getTrangThai() == TrangThaiDonHang.CHO_XAC_NHAN
            || dh.getTrangThai() == TrangThaiDonHang.DA_XAC_NHAN;
    }

    public static void chuyenTrangThai(DonHang dh, TrangThaiDonHang moi,
                                       NguoiDung nguoi, String ghiChu) {
        String cu = dh.getTrangThai() == null
                ? null : dh.getTrangThai().name();
        dh.setTrangThai(moi);

        LichSuTrangThaiDonHang ls = new LichSuTrangThaiDonHang();
        ls.setDonHang(dh);
        ls.setTrangThaiCu(cu);
        ls.setTrangThaiMoi(moi.name());
        ls.setGhiChu(ghiChu);
        ls.setNguoiDung(nguoi);
        dh.getLichSu().add(ls);
    }
}""", size=7.4, width_cm=15.6)

    # ------------------------------------------------------------------
    doc.add_page_break()
    P(doc, "PHỤ LỤC C. HƯỚNG DẪN CHẠY LẠI ĐỀ TÀI", bold=True, size=14,
      align="left", indent=0, space_after=10)
    P(doc, "Toàn bộ mã nguồn và bốn tệp SQL được nộp kèm báo cáo. Để chạy "
           "lại trên một máy khác, thực hiện theo đúng thứ tự sau.")
    BULLETS(doc, [
        [("Bước 1.", True, False),
         (" Cài JDK 17 và Maven 3.9 trở lên. Kiểm tra bằng "
          "java -version và mvn -v.", False, False)],
        [("Bước 2.", True, False),
         (" Khởi động MySQL 8.4 bằng Docker theo lệnh ở mục 4.1.1, hoặc "
          "dùng một máy chủ MySQL sẵn có và sửa lại "
          "spring.datasource.url trong tệp application.properties.", False,
          False)],
        [("Bước 3.", True, False),
         (" Nạp bốn tệp SQL theo thứ tự 01, 02, 03, 04. Không bỏ tham số "
          "--default-character-set=utf8mb4.", False, False)],
        [("Bước 4.", True, False),
         (" Chạy mvn spring-boot:run trong thư mục gốc, sau đó mở "
          "http://localhost:8080.", False, False)],
        [("Bước 5.", True, False),
         (" Đăng nhập bằng tài khoản quản trị admin@olongtra.vn, mật khẩu "
          "Olong@2025 để vào khu vực /quan-tri. Các tài khoản khách và nhân "
          "viên dùng chung mật khẩu này.", False, False)],
    ])

    TABLE(doc, ["Tài khoản", "Vai trò", "Trạng thái", "Dùng để thử"],
          [["admin@olongtra.vn", "Quản trị viên", "Hoạt động",
            "Toàn bộ khu quản trị, duyệt đánh giá, đổi trạng thái đơn"],
           ["hong.tt@olongtra.vn", "Nhân viên", "Hoạt động",
            "Xử lý đơn hàng, duyệt đánh giá, trả lời liên hệ"],
           ["longvu@gmail.com", "Khách hàng", "Hoạt động",
            "Đặt hàng, huỷ đơn, đánh giá, sổ địa chỉ"],
           ["ha.pham@gmail.com", "Khách hàng", "Hoạt động",
            "Đặt hàng có áp mã giảm giá"],
           ["tamnt@gmail.com", "Khách hàng", "Bị khoá",
            "Kiểm tra việc chặn đăng nhập"],
           ["ngandk@gmail.com", "Khách hàng", "Chưa xác thực",
            "Kiểm tra việc chặn đăng nhập"]],
          [4.6, 3.0, 2.6, 5.4], size=9.0,
          align_cols=["l", "l", "l", "l"],
          caption="Bảng C.1. Tài khoản dùng thử trong dữ liệu mẫu",
          space_after=8)

    P(doc, "Ba tình huống nên thử theo thứ tự để thấy rõ nhất các ràng buộc "
           "đã thiết kế. Thứ nhất, đặt một đơn có tổng hàng dưới 500.000 "
           "đồng rồi kiểm tra phí vận chuyển được cộng thêm, sau đó đặt một "
           "đơn vượt ngưỡng để thấy phí về không. Thứ hai, dùng mã OLONG10 "
           "cho một đơn đủ điều kiện, rồi thử lại lần nữa cho tới khi vượt số "
           "lượt phát hành để thấy mã bị từ chối. Thứ ba, mở một đơn đã giao "
           "và thử huỷ – thao tác này phải bị chặn cả ở giao diện lẫn ở tầng "
           "nghiệp vụ.")
