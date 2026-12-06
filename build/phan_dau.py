# -*- coding: utf-8 -*-
"""Phần đầu báo cáo: bìa, phiếu nhận xét, mục lục, danh mục, lời mở đầu."""
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx_lib import (P, RICH, BULLETS, H, TABLE, FIGURE, CAPTION, CODE,
                      TOC, TOC_TINH, DS_TINH, NOTE_BOX, para_borders, FONT)


def trang_bia(doc):
    """Trang bìa chính."""
    P(doc, "BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=True, size=13,
      align="center", indent=0, space_after=2)
    P(doc, "TRƯỜNG ĐẠI HỌC .................................", bold=True, size=14,
      align="center", indent=0, space_after=2)
    P(doc, "KHOA CÔNG NGHỆ THÔNG TIN", bold=True, size=13,
      align="center", indent=0, space_after=0)
    P(doc, "───────────────", align="center", indent=0, space_after=40)

    P(doc, "BÁO CÁO ĐỒ ÁN MÔN HỌC", bold=True, size=20,
      align="center", indent=0, space_after=4)
    P(doc, "CÔNG NGHỆ JAVA", bold=True, size=26, align="center",
      indent=0, space_after=54)

    P(doc, "ĐỀ TÀI SỐ 24", bold=True, size=14, align="center",
      indent=0, space_after=8)
    P(doc, "XÂY DỰNG CƠ SỞ DỮ LIỆU HỆ THỐNG WEBSITE GIỚI THIỆU VÀ "
           "BÁN CÁC SẢN PHẨM TRÀ THƯƠNG HIỆU TRÀ OLONG",
      bold=True, size=15, align="center", indent=0, space_after=44,
      spacing=1.3)

    tbl = doc.add_table(rows=0, cols=2)
    tbl.alignment = 1
    rows = [("Giảng viên hướng dẫn:", "................................."),
            ("Sinh viên thực hiện:", "................................."),
            ("Mã số sinh viên:", "................................."),
            ("Lớp:", "................................."),
            ("Nhóm học phần:", ".................................")]
    for a, b in rows:
        cells = tbl.add_row().cells
        cells[0].width = Cm(5.6)
        cells[1].width = Cm(8.4)
        p0 = cells[0].paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p0.paragraph_format.space_after = Pt(6)
        p0.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        r0 = p0.add_run(a)
        r0.bold = True
        r0.font.size = Pt(13)
        r0.font.name = FONT
        p1 = cells[1].paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.space_after = Pt(6)
        p1.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p1.paragraph_format.left_indent = Cm(0.3)
        r1 = p1.add_run(b)
        r1.font.size = Pt(13)
        r1.font.name = FONT

    P(doc, "", space_after=40)
    P(doc, "Hà Nội, tháng 12 năm 2026", bold=True, size=13,
      align="center", indent=0, space_after=0)


_KE_DEM = [0]


def _dong_ke(doc):
    """Một dòng kẻ chấm để giảng viên viết nhận xét.

    Word và LibreOffice gộp các đoạn liền nhau có cùng kiểu viền thành một
    khối và chỉ vẽ viền ở khối, nên mỗi dòng được cho độ dày nét khác nhau
    một chút (6, 7, 8) để chúng không bị gộp.
    """
    from docx_lib import _el
    _KE_DEM[0] += 1
    net = 6 + (_KE_DEM[0] % 3)
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(7)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.line_spacing = Pt(22)
    pPr = p._p.get_or_add_pPr()
    bdr = _el("w:pBdr")
    bdr.append(_el("w:bottom", **{"w:val": "dotted", "w:sz": net,
                                  "w:space": 1, "w:color": "666666"}))
    pPr.append(bdr)
    return p


def phieu_nhan_xet(doc, dau_trang=True):
    """Trang nhận xét của giảng viên."""
    if dau_trang:
            P(doc, "PHIẾU NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN", bold=True, size=16, page_break=True,
      align="center", indent=0, space_after=18)

    info = [("Họ và tên sinh viên:", "..................................................."),
            ("Mã số sinh viên:", "..................................................."),
            ("Lớp:", "..................................................."),
            ("Tên đề tài:", "Xây dựng cơ sở dữ liệu hệ thống website giới thiệu "
                            "và bán các sản phẩm trà thương hiệu Trà Olong")]
    for a, b in info:
        RICH(doc, [(a + " ", True, False), (b, False, False)],
             align="justify", indent=0, space_after=6)

    P(doc, "", space_after=6)
    P(doc, "NỘI DUNG NHẬN XÉT", bold=True, size=13, align="center",
      indent=0, space_after=8)

    items = [
        "Mức độ đáp ứng yêu cầu của đề tài:",
        "Tính đầy đủ và đúng đắn của thiết kế cơ sở dữ liệu:",
        "Chất lượng mã nguồn và mức độ hoàn thiện của sản phẩm:",
        "Hình thức trình bày báo cáo:",
        "Tinh thần, thái độ làm việc trong quá trình thực hiện:",
        "Ý kiến khác:",
    ]
    for it in items:
        RICH(doc, [(it, True, False)], align="justify", indent=0, space_after=4)
        for _ in range(3):
            _dong_ke(doc)
        P(doc, "", space_after=2)

    P(doc, "", space_after=12)
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = 1
    c = tbl.rows[0].cells
    # cột phải rộng hơn để dòng "Hà Nội, ngày … tháng … năm 2026" không bị ngắt
    c[0].width = Cm(7.2)
    c[1].width = Cm(8.8)
    p = c[0].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("ĐIỂM ĐÁNH GIÁ\n\n………… / 10")
    r.bold = True
    r.font.size = Pt(13)
    r.font.name = FONT
    p = c[1].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Hà Nội, ngày …… tháng …… năm 2026\n"
                  "GIẢNG VIÊN HƯỚNG DẪN\n\n\n\n"
                  "………………………………")
    r.font.size = Pt(12)
    r.font.size = Pt(12)
    r.font.name = FONT


def loi_cam_on(doc):
    P(doc, "LỜI CẢM ƠN", bold=True, size=16, page_break=True, align="center",
      indent=0, space_after=16)
    P(doc, "Trước tiên, em xin gửi lời cảm ơn chân thành tới Ban Giám hiệu "
           "Trường Đại học ................, Ban Chủ nhiệm Khoa Công nghệ "
           "Thông tin cùng toàn thể các thầy cô giáo đã tận tình giảng dạy, "
           "truyền đạt những kiến thức nền tảng về lập trình hướng đối tượng, "
           "cơ sở dữ liệu và phát triển ứng dụng web trong suốt thời gian "
           "em học tập tại trường.")
    P(doc, "Em xin bày tỏ lòng biết ơn sâu sắc tới thầy/cô ................, "
           "giảng viên hướng dẫn của học phần Công nghệ Java, người đã định "
           "hướng đề tài, góp ý về cách tổ chức cơ sở dữ liệu và chỉ ra những "
           "điểm chưa hợp lý trong từng giai đoạn thực hiện. Những nhận xét "
           "của thầy/cô là cơ sở để em hoàn thiện đề tài này.")
    P(doc, "Em cũng xin cảm ơn các bạn trong nhóm học phần đã cùng trao đổi, "
           "kiểm thử và góp ý cho phần thiết kế cơ sở dữ liệu cũng như giao "
           "diện của website.")
    P(doc, "Do thời gian thực hiện có hạn và kiến thức của bản thân còn nhiều "
           "hạn chế, báo cáo khó tránh khỏi những thiếu sót. Em rất mong nhận "
           "được sự chỉ bảo, góp ý của quý thầy cô để đề tài được hoàn thiện "
           "hơn và để em rút ra được những bài học kinh nghiệm cho các đồ án "
           "tiếp theo.")
    P(doc, "Em xin chân thành cảm ơn!", align="right", indent=0, space_before=12)
    P(doc, "Sinh viên thực hiện", align="right", indent=0, space_after=0)
    P(doc, ".................................", align="right", indent=0)


def muc_luc(doc, muc=None):
    """muc: list dict {"cap", "ten", "trang"}; rỗng thì in trường TOC."""
    P(doc, "MỤC LỤC", bold=True, size=16, page_break=True, align="center", indent=0,
      space_after=14)
    if muc:
        TOC_TINH(doc, muc, tab_cm=15.4)
        NOTE_BOX(doc, "Ghi chú khi in",
                 "Số trang trong mục lục được đo trên bản dựng thử ở khổ A4, "
                 "phông Times New Roman 13, giãn dòng 1,5. Nếu máy in của bạn "
                 "đặt lề hoặc phông chữ khác, số trang có thể xê dịch vài "
                 "trang; khi đó chỉ cần đối chiếu lại với số trang in ở chân "
                 "trang.")
    else:
        TOC(doc, "1-3")
        P(doc, "", space_after=8)
        NOTE_BOX(doc, "Ghi chú khi mở tệp",
                 "Mục lục trong tệp này là một trường tự động của Word. Khi "
                 "mở báo cáo, hãy bấm chuột phải vào mục lục và chọn Update "
                 "Field (hoặc chọn toàn bộ văn bản bằng Ctrl+A rồi nhấn F9) "
                 "để Word tính lại số trang chính xác theo máy in của bạn.")


def danh_muc_bang(doc, bang, trang_map=None):
    """bang: list (số, tiêu đề)."""
    P(doc, "DANH MỤC BẢNG BIỂU", bold=True, size=16, page_break=True, align="center",
      indent=0, space_after=14)
    tm = trang_map or {}
    DS_TINH(doc, [(so, ten, str(tm.get("Bảng %s" % so, ""))) for so, ten in bang],
            "Bảng", tab_cm=15.2, size=13)


def danh_muc_hinh(doc, hinh, trang_map=None):
    P(doc, "DANH MỤC HÌNH VẼ", bold=True, size=16, page_break=True, align="center",
      indent=0, space_after=14)
    tm = trang_map or {}
    DS_TINH(doc, [(so, ten, str(tm.get("Hình %s" % so, ""))) for so, ten in hinh],
            "Hình", tab_cm=15.2, size=13)


def danh_muc_tu_viet_tat(doc):
    P(doc, "DANH MỤC TỪ VIẾT TẮT", bold=True, size=16, page_break=True, align="center",
      indent=0, space_after=6)
    rows = [
        ("API", "Application Programming Interface", "Giao diện lập trình ứng dụng"),
        ("BCrypt", "Blowfish Crypt", "Thuật toán băm mật khẩu có muối"),
        ("CHECK", "Check Constraint", "Ràng buộc kiểm tra điều kiện trong CSDL"),
        ("CSDL", "Cơ sở dữ liệu", "Database"),
        ("CRUD", "Create - Read - Update - Delete", "Bốn thao tác cơ bản trên dữ liệu"),
        ("DDL", "Data Definition Language", "Ngôn ngữ định nghĩa dữ liệu (CREATE, ALTER, DROP)"),
        ("DML", "Data Manipulation Language", "Ngôn ngữ thao tác dữ liệu (INSERT, UPDATE, DELETE)"),
        ("DTO", "Data Transfer Object", "Đối tượng truyền dữ liệu giữa các tầng"),
        ("ERD", "Entity Relationship Diagram", "Sơ đồ thực thể - liên kết"),
        ("FK", "Foreign Key", "Khoá ngoại"),
        ("FULLTEXT", "Full-text index", "Chỉ mục tìm kiếm toàn văn"),
        ("HTML", "HyperText Markup Language", "Ngôn ngữ đánh dấu siêu văn bản"),
        ("HTTP", "HyperText Transfer Protocol", "Giao thức truyền tải siêu văn bản"),
        ("InnoDB", "InnoDB Storage Engine", "Bộ máy lưu trữ mặc định của MySQL, hỗ trợ giao dịch"),
        ("JPA", "Jakarta Persistence API", "Chuẩn ánh xạ đối tượng - quan hệ của Java"),
        ("JDBC", "Java Database Connectivity", "Chuẩn kết nối Java với CSDL"),
        ("JPQL", "Java Persistence Query Language", "Ngôn ngữ truy vấn hướng đối tượng của JPA"),
        ("JSON", "JavaScript Object Notation", "Định dạng trao đổi dữ liệu dạng văn bản"),
        ("MVC", "Model - View - Controller", "Mẫu kiến trúc phân tách giao diện và nghiệp vụ"),
        ("ORM", "Object-Relational Mapping", "Ánh xạ đối tượng - quan hệ"),
        ("PK", "Primary Key", "Khoá chính"),
        ("SKU", "Stock Keeping Unit", "Đơn vị lưu kho, mã định danh một biến thể hàng hoá"),
        ("SQL", "Structured Query Language", "Ngôn ngữ truy vấn có cấu trúc"),
        ("UI", "User Interface", "Giao diện người dùng"),
        ("UQ", "Unique Key", "Ràng buộc duy nhất"),
        ("UTF-8", "Unicode Transformation Format 8-bit", "Bảng mã Unicode 8 bit"),
        ("XAMPP", "Cross-Platform Apache MariaDB PHP Perl", "Bộ công cụ máy chủ cục bộ"),
    ]
    TABLE(doc, ["Viết tắt", "Dạng đầy đủ", "Ý nghĩa"],
          rows, [2.6, 6.4, 6.0], size=10.0,
          align_cols=["c", "l", "l"],
          caption="Bảng 0.1. Danh mục từ viết tắt dùng trong báo cáo",
          header_fill="1F3B57", space_after=0)


def loi_mo_dau(doc):
    P(doc, "LỜI MỞ ĐẦU", bold=True, size=16, page_break=True, align="center", indent=0,
      space_after=16)
    P(doc, "Trong những năm gần đây, thương mại điện tử tại Việt Nam tăng "
           "trưởng mạnh và trở thành một kênh bán hàng không thể thiếu của "
           "hầu hết doanh nghiệp. Với các doanh nghiệp kinh doanh nông sản và "
           "đặc sản vùng miền, một website vừa giới thiệu được câu chuyện "
           "thương hiệu, vùng nguyên liệu, quy trình chế biến, vừa cho phép "
           "đặt hàng trực tuyến, là công cụ vừa xây dựng niềm tin vừa bán "
           "được hàng.")
    P(doc, "Trà Ô Long là nhóm sản phẩm trà đặc biệt: giữa trà xanh (không "
           "oxy hoá) và trà đen (oxy hoá hoàn toàn), Ô Long có mức oxy hoá "
           "trung bình nên cho hương hoa rõ và hậu vị ngọt kéo dài. Trên thị "
           "trường, cùng một dòng trà nhưng được đóng gói theo nhiều quy cách "
           "khác nhau, mỗi quy cách có khối lượng và giá bán riêng; kèm theo "
           "đó là hộp quà cho dịp lễ Tết, phụ kiện pha trà, các chương trình "
           "mã giảm giá theo mùa. Chính đặc điểm kinh doanh này đặt ra yêu cầu "
           "về một cơ sở dữ liệu đủ linh hoạt để mô tả sản phẩm - biến thể - "
           "tồn kho, thay vì chỉ một bảng sản phẩm phẳng.")
    P(doc, "Đề tài số 24 mà em được giao là “Xây dựng cơ sở dữ liệu hệ thống "
           "website giới thiệu và bán các sản phẩm trà thương hiệu Trà Olong”. "
           "Trọng tâm của đề tài là phần cơ sở dữ liệu: từ khảo sát nghiệp vụ, "
           "phân tích yêu cầu, xây dựng mô hình thực thể - liên kết, chuyển "
           "sang mô hình quan hệ chuẩn hoá, thiết kế các ràng buộc toàn vẹn, "
           "chỉ mục và tầng truy cập dữ liệu bằng Java, cho tới việc cài đặt "
           "thử trên MySQL và kiểm chứng bằng dữ liệu mẫu.")
    P(doc, "Báo cáo được trình bày trong 5 chương:")
    BULLETS(doc, [
        [("Chương 1 – Giới thiệu đề tài: ", True, False),
         ("lý do chọn đề tài, mục tiêu, đối tượng và phạm vi nghiên cứu, "
          "phương pháp thực hiện và bố cục báo cáo.", False, False)],
        [("Chương 2 – Cơ sở lý thuyết và công nghệ sử dụng: ", True, False),
         ("các khái niệm về cơ sở dữ liệu quan hệ, chuẩn hoá, ràng buộc toàn "
          "vẹn; kiến trúc MVC, Spring Boot, JPA/Hibernate, MySQL và các công "
          "cụ hỗ trợ.", False, False)],
        [("Chương 3 – Phân tích và thiết kế hệ thống: ", True, False),
         ("khảo sát hiện trạng, xác định tác nhân và yêu cầu chức năng, biểu "
          "đồ use case, sơ đồ phân cấp chức năng, thiết kế cơ sở dữ liệu gồm "
          "23 bảng, từ điển dữ liệu và các quy tắc nghiệp vụ.", False, False)],
        [("Chương 4 – Cài đặt và kết quả: ", True, False),
         ("môi trường cài đặt, mã nguồn tạo lập CSDL, tầng entity/repository/"
          "service bằng Java, dữ liệu mẫu và kết quả kiểm thử các ràng buộc, "
          "các truy vấn thống kê.", False, False)],
        [("Chương 5 – Kết luận và hướng phát triển: ", True, False),
         ("những kết quả đạt được, hạn chế còn tồn tại và các hướng mở rộng "
          "trong tương lai.", False, False)],
    ])
    P(doc, "Toàn bộ mã nguồn SQL và mã nguồn Java của đề tài được đính kèm "
           "trong phần Phụ lục ở cuối báo cáo để tiện đối chiếu.",
      space_before=6)
