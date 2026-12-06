# -*- coding: utf-8 -*-
"""Khuôn mẫu trình bày theo MAU-BAO-CAO-CONG-NGHE-JAVA.pdf.

Khác biệt so với bản cũ:
  * bìa có khung viền và logo trường, bảng thông tin hai cột;
  * trang NHIỆM VỤ THIẾT KẾ bố cục hai cột kiểu văn bản hành chính;
  * phần đầu đánh số La Mã, phần thân đánh số Ả Rập từ 1;
  * hình và bảng đánh số TUẦN TỰ toàn báo cáo ("Hình 1:", "Bảng 1:")
    thay vì theo chương.
"""
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import (WD_ALIGN_PARAGRAPH, WD_LINE_SPACING,
                            WD_TAB_ALIGNMENT, WD_TAB_LEADER)
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx_lib import (P, RICH, BULLETS, H, TABLE, FIGURE, CAPTION, NOTE_BOX,
                      FONT, _el, keep_with_next, shade_cell, set_cell_margins,
                      cell_vertical_center, add_field, new_document,
                      footer_page_number, header_text)

# ------------------------------------------------------------------ đánh số
# Hai danh sách này là nguồn duy nhất cho mục lục hình/bảng, nhờ vậy số
# hiệu trong thân bài và trong danh mục không bao giờ lệch nhau.
HINH = []
BANG = []


def dat_lai():
    """Xoá bộ đếm — gọi trước mỗi lần dựng."""
    del HINH[:]
    del BANG[:]


def HINH_VE(doc, path, ten, width_cm=15.0, max_h_cm=17.4):
    so = len(HINH) + 1
    HINH.append((so, ten))
    return FIGURE(doc, path, "Hình %d: %s" % (so, ten),
                  width_cm=width_cm, max_h_cm=max_h_cm,
                  space_after_caption=12)


def BANG_VE(doc, headers, rows, widths, ten, size=13, align_cols=None,
            space_after=10, row_h=None):
    so = len(BANG) + 1
    BANG.append((so, ten))
    return TABLE(doc, headers, rows, widths, caption="Bảng %d: %s" % (so, ten),
                 size=size, align_cols=align_cols, space_after=space_after,
                 row_h=row_h)


# ------------------------------------------------------------------ trang
# Thứ tự các phần tử con của w:sectPr theo chuẩn OOXML. Chèn sai thứ tự thì
# Word (và cả các bộ dựng khác) bỏ qua phần tử đó mà không báo lỗi.
_SECTPR_THU_TU = [
    "headerReference", "footerReference", "footnotePr", "endnotePr", "type",
    "pgSz", "pgMar", "paperSrc", "pgBorders", "lnNumType", "pgNumType",
    "cols", "formProt", "vAlign", "noEndnote", "titlePg", "textDirection",
    "bidi", "rtlGutter", "docGrid", "printerSettings", "sectPrChange",
]
_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def chen_sectpr(sectPr, el):
    """Chèn `el` vào sectPr đúng vị trí theo chuẩn, thay phần tử cùng loại."""
    ten = el.tag.split("}")[-1]
    for cu in sectPr.findall(_W + ten):
        if ten not in ("headerReference", "footerReference"):
            sectPr.remove(cu)
    hang = _SECTPR_THU_TU.index(ten) if ten in _SECTPR_THU_TU else len(_SECTPR_THU_TU)
    for con in sectPr:
        con_ten = con.tag.split("}")[-1]
        if con_ten in _SECTPR_THU_TU and _SECTPR_THU_TU.index(con_ten) > hang:
            con.addprevious(el)
            return el
    sectPr.append(el)
    return el


def bo_sectpr(sectPr, ten):
    """Gỡ mọi phần tử `ten` khỏi sectPr."""
    for cu in sectPr.findall(_W + ten):
        sectPr.remove(cu)


def khung_vien(sec, sz=8, color="000000"):
    """Khung viền bao quanh trang bìa."""
    sectPr = sec._sectPr
    bdr = _el("w:pgBorders", **{"w:offsetFrom": "page"})
    for edge in ("top", "left", "bottom", "right"):
        bdr.append(_el("w:" + edge, **{"w:val": "single", "w:sz": sz,
                                       "w:space": 24, "w:color": color}))
    chen_sectpr(sectPr, bdr)


def so_la_ma(sec, bat_dau=1):
    chen_sectpr(sec._sectPr,
                _el("w:pgNumType", **{"w:start": bat_dau,
                                      "w:fmt": "lowerRoman"}))


def so_a_rap(sec, bat_dau=1):
    chen_sectpr(sec._sectPr,
                _el("w:pgNumType", **{"w:start": bat_dau, "w:fmt": "decimal"}))


def chan_trang(sec, co_so=True, trai=False):
    """Đặt chân trang; co_so=False thì bỏ hẳn số trang (trang bìa)."""
    sec.footer.is_linked_to_previous = False
    f = sec.footer
    for pr in list(f.paragraphs):
        pr._element.getparent().remove(pr._element)
    p = f.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if trai is False else WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if co_so:
        r = add_field(p, " PAGE ", "1")
        r.font.name = FONT
        r.font.size = Pt(13)
    return p


def bo_chan_trang(sec):
    sec.footer.is_linked_to_previous = False
    f = sec.footer
    for pr in list(f.paragraphs):
        pr._element.getparent().remove(pr._element)
    f.add_paragraph()


# ------------------------------------------------------------------ bìa
_LOGO = "figures/logo_truong.png"


def bia(doc, de_tai, giang_vien="NGUYỄN VĂN DŨ",
        sinh_vien=None, ma_hoc_phan="IT1.113.3",
        noi="Hà Nội", ngay="tháng 12 năm 2025"):
    """Trang bìa theo mẫu: khung viền, logo, bảng thông tin hai cột."""
    if sinh_vien is None:
        sinh_vien = [("Nguyễn Phạm Phú Huy", "6251071038")]

    P(doc, "TRƯỜNG ĐẠI HỌC GIAO THÔNG VẬN TẢI", bold=True, size=14,
      align="center", indent=0, space_after=1, spacing=1.0)
    P(doc, "KHOA CÔNG NGHỆ THÔNG TIN", bold=True, size=13,
      align="center", indent=0, space_after=1, spacing=1.0)
    P(doc, "BỘ MÔN CÔNG NGHỆ THÔNG TIN", bold=True, size=13,
      align="center", indent=0, space_after=2, spacing=1.0)
    P(doc, "---&---", bold=False, size=13, align="center", indent=0,
      space_after=10, spacing=1.0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.add_run().add_picture(_LOGO, width=Cm(4.0))

    P(doc, "BÁO CÁO MÔN HỌC", bold=True, size=20, align="center",
      indent=0, space_after=2, spacing=1.0)
    P(doc, "CÔNG NGHỆ JAVA", bold=True, size=24, align="center",
      indent=0, space_after=10, spacing=1.0)
    P(doc, "ĐỀ TÀI: " + de_tai.upper(), bold=True, size=14,
      align="center", indent=0, space_after=16, spacing=1.15)

    hang = [("NHÓM SINH VIÊN THỰC HIỆN:", "", True)]
    for ten, mssv in sinh_vien:
        hang.append((ten, mssv, False))

    tbl = doc.add_table(rows=0, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    for a, b, dam in hang:
        cells = tbl.add_row().cells
        cells[0].width = Cm(8.2)
        cells[1].width = Cm(5.4)
        p0 = cells[0].paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.space_after = Pt(3)
        p0.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        r0 = p0.add_run(a)
        r0.bold = dam
        r0.font.size = Pt(13)
        r0.font.name = FONT
        p1 = cells[1].paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.space_after = Pt(3)
        p1.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        r1 = p1.add_run(b)
        r1.font.size = Pt(13)
        r1.font.name = FONT

    _p = P(doc, "", space_after=54, spacing=1.0)
    P(doc, "%s, ngày %s" % (noi, ngay), bold=True, size=13, align="center",
      indent=0, space_after=0, spacing=1.0)


# ------------------------------------------------------------------ nhiệm vụ
def nhiem_vu(doc, de_tai, muc_dich, yeu_cau_cong_nghe, yeu_cau_chuc_nang,
             noi_dung, pham_vi, cong_cu, giang_vien="NGUYỄN VĂN DŨ",
             don_vi="Trường Đại Học Nông Lâm",
             email="dunv@utc.edu.vn",
             sinh_vien=None, lop="CQ.62.CNTT",
             noi="Hà Nội", nam="2025", truong_bm="TS. Nguyễn Văn Dũ"):
    if sinh_vien is None:
        sinh_vien = []

    # Ngắt trang bằng một đoạn rỗng để khối đầu trang nằm trên cùng,
    # đúng thứ tự của mẫu: khối hành chính trước, tiêu đề sau.
    P(doc, "", page_break=True, indent=0, space_after=0, spacing=1.0)

    # Khối đầu trang kiểu văn bản hành chính: trường bên trái, quốc hiệu bên phải.
    tbl = doc.add_table(rows=1, cols=2)
    tbl.autofit = False
    tbl.columns[0].width = Cm(7.8)
    tbl.columns[1].width = Cm(7.6)
    c = tbl.rows[0].cells
    c[0].width = Cm(7.8)
    c[1].width = Cm(7.6)
    # bỏ lề trong ô để chữ trong ô hẹp không bị ngắt dòng sớm
    for cell in c:
        tcPr = cell._tc.get_or_add_tcPr()
        for edge in ("left", "right"):
            el = tcPr.find(qn("w:tcMar"))
            if el is None:
                el = _el("w:tcMar")
                tcPr.append(el)
            el.append(_el("w:" + edge, **{"w:w": 0, "w:type": "dxa"}))
    for cell, lines in (
            (c[0], [("TRƯỜNG ĐẠI HỌC GIAO THÔNG VẬN TẢI", True, 10),
                    ("KHOA CÔNG NGHỆ THÔNG TIN", True, 10)]),
            (c[1], [("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", True, 10),
                    ("Độc lập – Tự do – Hạnh phúc", True, 10)])):
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        first = True
        for text, bold, size in lines:
            if not first:
                p = cell.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            r = p.add_run(text)
            r.bold = bold
            r.font.size = Pt(size)
            r.font.name = FONT
            first = False

    P(doc, "NHIỆM VỤ THIẾT KẾ", bold=True, size=15, align="center",
      indent=0, space_before=14, space_after=6, spacing=1.0)
    P(doc, "BỘ MÔN: CÔNG NGHỆ THÔNG TIN", bold=True, size=12.5,
      align="center", indent=0, space_after=2, spacing=1.0)
    P(doc, "---------***---------", size=11, align="center", indent=0,
      space_after=6, spacing=1.0)

    # Dòng đầu mang cả nhãn, các dòng sau thụt vào cho thẳng cột.
    if sinh_vien:
        ten0, mssv0 = sinh_vien[0]
        RICH(doc, [("Họ tên SV- Mã sinh viên : ", True, False),
                   ("%s - %s" % (ten0, mssv0), False, False)],
             align="left", indent=0, space_after=1, spacing=1.05)
        for ten, mssv in sinh_vien[1:]:
            RICH(doc, [("%s - %s" % (ten, mssv), True, False)],
                 align="left", indent=0, space_after=1, spacing=1.05)
            doc.paragraphs[-1].paragraph_format.left_indent = Cm(5.2)
    RICH(doc, [("Lớp: ", True, False), (lop, True, False)],
         align="left", indent=0, space_after=8, spacing=1.05)

    P(doc, "1. Tên đề tài:", bold=True, size=12.5, align="left", indent=0,
      space_after=2, spacing=1.05)
    P(doc, "- " + de_tai, align="justify", indent=0.6, space_after=8,
      spacing=1.05)

    P(doc, "2. Mục đích, yêu cầu", bold=True, size=12.5, align="left",
      indent=0, space_after=2, spacing=1.05)
    P(doc, "a. Mục đích:", bold=True, size=12, align="left", indent=0,
      space_after=2, spacing=1.05)
    P(doc, "- " + muc_dich, align="justify", indent=0.6, space_after=8,
      spacing=1.05)
    P(doc, "b. Yêu cầu:", bold=True, size=12, align="left", indent=0,
      space_after=2, spacing=1.05)
    P(doc, "- Yêu cầu công nghệ:", bold=False, italic=True, align="justify",
      indent=0.6, space_after=2, spacing=1.05)
    for it in yeu_cau_cong_nghe:
        BULLETS(doc, [it], char="\u2022", indent=1.4, space_after=2)
    P(doc, "- Yêu cầu chức năng", bold=False, italic=True, align="justify",
      indent=0.6, space_after=2, spacing=1.05)
    for it in yeu_cau_chuc_nang:
        BULLETS(doc, [it], char="\u2022", indent=1.4, space_after=2)

    P(doc, "3. Nội dung và phạm vi đề tài", bold=True, size=12.5,
      align="left", indent=0, space_after=2, space_before=8, spacing=1.05)
    P(doc, "a. Nội dung", bold=True, size=12, align="left", indent=0,
      space_after=2, spacing=1.05)
    for it in noi_dung:
        P(doc, "- " + it, align="justify", indent=0.6, space_after=1,
          spacing=1.05)
    P(doc, "b. Phạm vi", bold=True, size=12, align="left", indent=0,
      space_after=2, space_before=6, spacing=1.05)
    P(doc, "- " + pham_vi, align="justify", indent=0.6, space_after=8,
      spacing=1.05)

    P(doc, "4. Công nghệ, công cụ", bold=True, size=12.5, align="left",
      indent=0, space_after=2, spacing=1.05)
    for it in cong_cu:
        P(doc, "- " + it, align="justify", indent=0.6, space_after=1,
          spacing=1.05)

    P(doc, "5. Giáo viên và cán bộ hướng dẫn", bold=True, size=12.5,
      align="left", indent=0, space_after=2, space_before=8, spacing=1.05)
    RICH(doc, [("Họ tên: ", True, False), (giang_vien, False, False)],
         align="left", indent=0, space_after=1, spacing=1.05)
    RICH(doc, [("Đơn vị công tác: ", True, False), (don_vi, False, False)],
         align="left", indent=0, space_after=1, spacing=1.05)
    RICH(doc, [("Email: ", True, False), (email, False, False)],
         align="left", indent=0, space_after=6, spacing=1.05)
    P(doc, "Ngày %s tháng 05 năm %s" % ("20", nam), align="center", indent=0,
      space_after=8, spacing=1.05)

    tbl2 = doc.add_table(rows=1, cols=2)
    tbl2.autofit = False
    c2 = tbl2.rows[0].cells
    c2[0].width = Cm(7.6)
    c2[1].width = Cm(8.0)
    for cell, text in ((c2[0], "Trưởng BM Công nghệ Thông tin\n"
                                "Đã giao nhiệm vụ TKTN\n\n\n\n" + truong_bm),
                       (c2[1], "Giáo viên hướng dẫn\n"
                                "Đã nhận nhiệm vụ TKTN\n\n\n\n" + giang_vien)):
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        r = p.add_run(text)
        r.font.size = Pt(11)
        r.font.name = FONT

    P(doc, "", space_after=8, spacing=1.0)
    for ten, mssv in sinh_vien:
        RICH(doc, [("Sinh viên: ", True, False), (ten, False, False),
                   ("        Ký tên:", False, False)],
             align="left", indent=0, space_after=0, spacing=1.05)
        RICH(doc, [("Điện thoại: ", False, False), ("                ", False, False),
                   ("Email: ", False, False), (mssv + "@st.utc.edu.vn", False, False)],
             align="left", indent=0, space_after=4, spacing=1.05)


# ------------------------------------------------------------------ lời cảm ơn
def loi_cam_on(doc, sinh_vien=None,
               noi="Hà Nội", thang_nam="tháng 12 năm 2025",
               ngat_trang=True):
    """Trang lời cảm ơn.

    Nhóm không có giáo viên hướng dẫn riêng nên phần này chỉ cảm ơn chung
    các thầy cô của Bộ môn, không nêu tên cá nhân nào.
    """
    if sinh_vien is None:
        sinh_vien = ["................................."]
    # ngat_trang=False khi trang này đã đứng đầu một section mới.
    P(doc, "LỜI CẢM ƠN", bold=True, size=15, page_break=ngat_trang,
      align="center", indent=0, space_after=14, spacing=1.0)

    doan = [
        "Lời đầu tiên, chúng em xin gửi lời cảm ơn chân thành đến quý thầy "
        "cô trong Bộ môn Công nghệ thông tin – Khoa Công nghệ thông tin, "
        "Trường Đại học Giao thông vận tải. Những người đã truyền dạy và "
        "trang bị cho chúng em kho tàng kiến thức về bầu trời công nghệ "
        "thông tin rộng lớn.",
        "Ở đây, chúng em không chỉ học được kiến thức về sách vở mà còn học "
        "được các bài học, kỹ năng sống trước khi tạm biệt mái trường đại "
        "học thân yêu này và tiến ra biển đời mênh mông rộng lớn. Những bài "
        "giảng, những buổi thực hành và cả những lời chỉ bảo ân cần của quý "
        "thầy cô là hành trang quý báu để chúng em tự tin bước tiếp trên "
        "con đường đã chọn.",
        "Trong quá trình học tập và tìm hiểu, chúng em đã nỗ lực rất nhiều "
        "với mong muốn hoàn thành bài tập lớn một cách tốt nhất, nhưng đời "
        "người sẽ có những thiếu sót không thể tránh khỏi, và với những "
        "người chưa chững chạc và trưởng thành như chúng em thì sai lầm là "
        "không thể không mắc phải. Chúng em mong nhận được những ý kiến, "
        "đóng góp của quý thầy cô để đề tài được hoàn thiện hơn.",
        "Sau cùng, chúng em xin kính chúc quý thầy cô lời chúc sức khoẻ, "
        "luôn hạnh phúc và thành công hơn nữa trong công việc cũng như "
        "trong cuộc sống.",
        "Chúng em xin chân thành cảm ơn!",
        "Xin chân thành cảm ơn!",
    ]
    for d in doan:
        P(doc, d, space_after=6)

    P(doc, "", space_after=6)
    P(doc, "%s, %s" % (noi, thang_nam), align="right", indent=0,
      space_after=4, spacing=1.15)
    P(doc, "Sinh viên thực hiện :", align="right", indent=0,
      space_after=2, spacing=1.15)
    for ten in sinh_vien:
        P(doc, ten, align="right", indent=0, space_after=0, spacing=1.15)

# ------------------------------------------------------------------ nhận xét
def nhan_xet(doc, giang_vien="Nguyễn Văn Dũ", so_dong=14,
             noi="Hà Nội", nam="2025"):
    P(doc, "NHẬN XÉT CỦA GIÁO VIÊN HƯỚNG DẪN", bold=True, size=14,
      page_break=True, align="center", indent=0, space_after=16, spacing=1.0)
    _KE = [0]
    for _ in range(so_dong):
        _KE[0] += 1
        net = 6 + (_KE[0] % 3)   # đổi độ dày để Word không gộp các viền liền nhau
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.left_indent = Cm(0)
        pf.space_before = Pt(0)
        pf.space_after = Pt(7)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.line_spacing = Pt(21)
        pPr = p._p.get_or_add_pPr()
        bdr = _el("w:pBdr")
        bdr.append(_el("w:bottom", **{"w:val": "dotted", "w:sz": net,
                                      "w:space": 1, "w:color": "666666"}))
        pPr.append(bdr)

    P(doc, "", space_after=10, spacing=1.0)
    P(doc, "%s, ngày ….… tháng ….… năm %s" % (noi, nam), align="right",
      indent=0, space_after=4, spacing=1.15)
    P(doc, "Giáo viên hướng dẫn", align="right", indent=0, space_after=40,
      spacing=1.15)
    P(doc, giang_vien, align="right", indent=0, space_after=0, spacing=1.15)


# ------------------------------------------------------------------ mục lục
def muc_luc(doc, muc, tieu_de="MỤC LỤC NỘI DUNG", tab_cm=15.4):
    P(doc, tieu_de, bold=True, size=15, page_break=True, align="center",
      indent=0, space_after=12, spacing=1.0)
    for m in muc:
        cap = int(m.get("cap", 1))
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(0.0 + 0.65 * (cap - 1))
        pf.first_line_indent = Cm(0)
        pf.space_before = Pt(5 if cap == 1 else 0)
        pf.space_after = Pt(2 if cap == 1 else 0)
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = 1.0
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.tab_stops.add_tab_stop(Cm(tab_cm), WD_TAB_ALIGNMENT.RIGHT,
                                  WD_TAB_LEADER.DOTS)
        r = p.add_run(m["ten"])
        r.font.name = FONT
        r.font.size = Pt(13)
        r.bold = (cap == 1)
        r2 = p.add_run("\t%s" % m.get("trang", ""))
        r2.font.name = FONT
        r2.font.size = Pt(13)
        r2.bold = (cap == 1)


def danh_muc_hinh(doc, ds, tab_cm=15.2):
    P(doc, "MỤC LỤC HÌNH ẢNH", bold=True, size=15, page_break=True,
      align="center", indent=0, space_after=12, spacing=1.0)
    _ds_so_hieu(doc, ds, "Hình", tab_cm)


def danh_muc_bang(doc, ds, tab_cm=15.2, page_break=True):
    P(doc, "MỤC LỤC BẢNG", bold=True, size=15, page_break=page_break,
      align="center", indent=0, space_after=12, spacing=1.0)
    _ds_so_hieu(doc, ds, "Bảng", tab_cm)


def _ds_so_hieu(doc, ds, nhan, tab_cm):
    for so, ten, trang in ds:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(1.9)
        pf.first_line_indent = Cm(-1.9)
        pf.space_before = Pt(0)
        pf.space_after = Pt(4)
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = 1.0
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.tab_stops.add_tab_stop(Cm(tab_cm), WD_TAB_ALIGNMENT.RIGHT,
                                  WD_TAB_LEADER.DOTS)
        r = p.add_run("%s %s: " % (nhan, so))
        r.bold = True
        r.font.size = Pt(13)
        r.font.name = FONT
        r2 = p.add_run(ten)
        r2.font.size = Pt(13)
        r2.font.name = FONT
        r3 = p.add_run("\t%s" % trang)
        r3.font.size = Pt(13)
        r3.font.name = FONT


def viet_tat(doc, ds, page_break=False):
    """ds = list (viet_tat, dien_giai, y_nghia)."""
    P(doc, "DANH MỤC VIẾT TẮT", bold=True, size=14, page_break=page_break,
      align="center", indent=0, space_after=10, spacing=1.0)
    TABLE(doc, ["STT", "Viết tắt", "Diễn giải", "Ý nghĩa"],
          [[str(i + 1), a, b, c] for i, (a, b, c) in enumerate(ds)],
          widths=[1.3, 2.6, 5.4, 6.7], size=13,
          align_cols=["c", "l", "l", "l"], space_after=6)
