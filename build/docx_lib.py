# -*- coding: utf-8 -*-
"""Thư viện dựng DOCX theo đúng quy định trình bày báo cáo đồ án:
A4, Times New Roman 13, giãn dòng 1.5, lề trái 3 cm, lề phải 2 cm,
lề trên/dưới 2.5 cm, căn đều hai bên, thụt đầu dòng 1 cm."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

FONT = "Times New Roman"
MONO = "Courier New"


# ----------------------------------------------------------------- tiện ích XML
def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(k), str(v))
    return e


def shade_paragraph(p, fill):
    pPr = p._p.get_or_add_pPr()
    pPr.append(_el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": fill}))


def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(_el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": fill}))


def set_cell_margins(cell, top=40, bottom=40, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = _el("w:tcMar")
    for name, val in (("top", top), ("start", left), ("bottom", bottom), ("end", right)):
        mar.append(_el("w:" + name, **{"w:w": val, "w:type": "dxa"}))
    tcPr.append(mar)


def para_borders(p, sz=6, color="A0A0A0"):
    pPr = p._p.get_or_add_pPr()
    bdr = _el("w:pBdr")
    bdr.append(_el("w:top", **{"w:val": "single", "w:sz": sz, "w:space": 2, "w:color": color}))
    bdr.append(_el("w:left", **{"w:val": "single", "w:sz": sz, "w:space": 4, "w:color": color}))
    bdr.append(_el("w:bottom", **{"w:val": "single", "w:sz": sz, "w:space": 2, "w:color": color}))
    bdr.append(_el("w:right", **{"w:val": "single", "w:sz": sz, "w:space": 4, "w:color": color}))
    pPr.append(bdr)


def keep_with_next(p):
    # Phải dùng API của python-docx: nó chèn w:keepNext đúng thứ tự phần tử
    # con của w:pPr theo schema. Nếu tự append vào cuối pPr, Word bỏ qua
    # thuộc tính và tiêu đề bảng sẽ bị bỏ rơi lại trang trước.
    p.paragraph_format.keep_with_next = True


def cell_vertical_center(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(_el("w:vAlign", **{"w:val": "center"}))


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(_el("w:tblHeader", **{"w:val": "true"}))


def add_field(paragraph, instr, placeholder=""):
    r = paragraph.add_run()
    r._r.append(_el("w:fldChar", **{"w:fldCharType": "begin"}))
    it = _el("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r._r.append(it)
    r._r.append(_el("w:fldChar", **{"w:fldCharType": "separate"}))
    t = _el("w:t")
    t.text = placeholder
    r._r.append(t)
    r._r.append(_el("w:fldChar", **{"w:fldCharType": "end"}))
    return r


# ----------------------------------------------------------------- tài liệu
def dat_font_theme(doc, font=FONT):
    """Đặt font của theme thành `font`.

    Nhiều kiểu (Heading, Title, Subtitle…) không khai báo font trực tiếp mà
    tham chiếu theme qua asciiTheme/hAnsiTheme. Nếu theme vẫn là Calibri thì
    những chỗ đó vẫn hiện Calibri dù style đã đặt Times New Roman.
    """
    try:
        phan = doc.part.part_related_by(
            "http://schemas.openxmlformats.org/officeDocument/2006/"
            "relationships/theme")
    except Exception as loi:  # không có theme cũng không sao
        print("  (bo qua theme: %s)" % loi)
        return
    import re
    xml = phan.blob.decode("utf-8")
    xml = re.sub(r'(<a:(?:major|minor)Font>\s*<a:latin typeface=")[^"]*(")',
                 lambda m: m.group(1) + font + m.group(2), xml)
    xml = re.sub(r'(<a:(?:major|minor)Font>\s*<a:ea typeface=")[^"]*(")',
                 lambda m: m.group(1) + font + m.group(2), xml)
    phan._blob = xml.encode("utf-8")


def chuan_hoa_font(duong_dan, font=FONT, in_ra=False):
    """Bảo đảm MỌI khai báo font trong gói .docx đều là `font`.

    Chạy SAU doc.save(): đọc lại gói, sửa từng part XML rồi ghi đè.

    Vì sao phải làm ở mức gói (không phải mức cây python-docx): font còn
    khai báo ở những chỗ cây `doc.styles` KHÔNG đi tới —
      * <w:docDefaults><w:rPrDefault>  (font mặc định của cả tài liệu)
      * <w:tblStylePr>                 (định dạng có điều kiện của kiểu bảng)
      * numbering.xml                  (bullet mặc định dùng font Symbol)
      * stylesWithEffects.xml          (bản sao styles kèm hiệu ứng)
    Tất cả đều mang thuộc tính THEME (asciiTheme="minorHAnsi"…). Theo OOXML
    thuộc tính theme ĐƯỢC ƯU TIÊN hơn ascii/hAnsi, mà theme cũ là Calibri,
    nên phải gỡ thuộc tính theme thì font đặt tay mới có hiệu lực.
    """
    import re
    import shutil
    import zipfile
    tam = duong_dan + ".tam"
    da_sua = []
    with zipfile.ZipFile(duong_dan) as zin, \
            zipfile.ZipFile(tam, "w", zipfile.ZIP_DEFLATED) as zout:
        for muc in zin.infolist():
            du_lieu = zin.read(muc.filename)
            if re.match(r"word/.*\.xml$", muc.filename):
                try:
                    xml = du_lieu.decode("utf-8")
                except UnicodeDecodeError:
                    xml = None
                if xml is not None:
                    goc = xml

                    # CHỈ sửa bên trong thẻ <w:rFonts .../>. Tuyệt đối không
                    # dùng regex quét toàn văn cho w:eastAsia: thuộc tính này
                    # còn xuất hiện trên <w:lang w:eastAsia="ja-JP"/>; đè nó
                    # bằng tên font sẽ phá khai báo ngôn ngữ của tài liệu.
                    def _sua_rfonts(m):
                        the = m.group(0)
                        # (1) gỡ thuộc tính theme — theme được ưu tiên hơn
                        #     ascii/hAnsi nên phải bỏ thì font mới có hiệu lực
                        for a in ("asciiTheme", "hAnsiTheme",
                                  "eastAsiaTheme", "cstheme"):
                            the = re.sub(r'\s+w:%s="[^"]*"' % a, "", the)
                        # (2) mọi tên font khác `font` -> `font`
                        the = re.sub(
                            r'w:(ascii|hAnsi|eastAsia|cs)="(?!%s")[^"]*"'
                            % re.escape(font),
                            lambda k: 'w:%s="%s"' % (k.group(1), font), the)
                        return the
                    xml = re.sub(r"<w:rFonts\b[^>]*/?>", _sua_rfonts, xml)

                    if xml != goc:
                        du_lieu = xml.encode("utf-8")
                        da_sua.append(muc.filename)
            zout.writestr(muc, du_lieu)
    shutil.move(tam, duong_dan)
    if in_ra and da_sua:
        print("  chuẩn hoá font (%d part): %s"
              % (len(da_sua), ", ".join(da_sua)))
    return da_sua


def new_document(margins=(2.5, 2.5, 3.0, 2.0)):
    """margins = (trên, dưới, trái, phải) tính bằng cm."""
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(margins[0])
    sec.bottom_margin = Cm(margins[1])
    sec.left_margin = Cm(margins[2])
    sec.right_margin = Cm(margins[3])
    sec.header_distance = Cm(1.2)
    sec.footer_distance = Cm(1.2)

    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(13)
    st._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = st.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for name, size, color, before, after in (
            ("Heading 1", 16, RGBColor(0x00, 0x00, 0x00), 0, 12),
            ("Heading 2", 14, RGBColor(0x00, 0x00, 0x00), 12, 6),
            ("Heading 3", 13, RGBColor(0x00, 0x00, 0x00), 10, 4)):
        s = doc.styles[name]
        s.font.name = FONT
        s.font.size = Pt(size)
        s.font.bold = True
        s.font.color.rgb = color
        s.font.italic = False
        s._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        # Mẫu Heading của python-docx gắn kèm thuộc tính THEME (asciiTheme,
        # hAnsiTheme, cstheme) bên cạnh ascii/hAnsi. Trong OOXML thuộc tính
        # theme được ưu tiên hơn, nên dù đã đặt Times New Roman thì Word vẫn
        # vẽ tiêu đề bằng font của theme (Calibri). Phải gỡ các thuộc tính
        # theme ra thì font đặt tay mới có hiệu lực.
        for thuoctinh in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme",
                          "cstheme"):
            s._element.rPr.rFonts.attrib.pop(qn("w:" + thuoctinh), None)
        s.paragraph_format.space_before = Pt(before)
        s.paragraph_format.space_after = Pt(after)
        s.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        s.paragraph_format.line_spacing = 1.2
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return doc


def footer_page_number(doc, text_left="", start_page=None):
    sec = doc.sections[0]
    if start_page is not None:
        sectPr = sec._sectPr
        pg = _el("w:pgNumType", **{"w:start": start_page})
        sectPr.append(pg)
    f = sec.footer
    p = f.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if text_left:
        r0 = p.add_run(text_left + "    ")
        r0.font.name = FONT
        r0.font.size = Pt(10)
        r0.font.italic = True
    r = add_field(p, " PAGE ", "1")
    r.font.name = FONT
    r.font.size = Pt(11)


def header_text(doc, text, chi_so=0):
    """header_text(doc, text) đặt dòng chạy đầu trang cho section chỉ số `chi_so`."""
    sec = doc.sections[chi_so]
    if chi_so > 0:
        sec.header.is_linked_to_previous = False
    p = sec.header.paragraphs[0]
    p.text = ""
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(9)
    r.font.italic = True
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    para_borders(p, sz=4, color="BFBFBF")


# ----------------------------------------------------------------- khối văn bản
def P(doc, text="", bold=False, italic=False, size=13, align="justify",
      indent=1.0, space_after=6, space_before=0, color=None, spacing=1.5,
      keep=False, caps=False, page_break=False):
    p = doc.add_paragraph()
    amap = {"justify": WD_ALIGN_PARAGRAPH.JUSTIFY, "center": WD_ALIGN_PARAGRAPH.CENTER,
            "left": WD_ALIGN_PARAGRAPH.LEFT, "right": WD_ALIGN_PARAGRAPH.RIGHT}
    p.alignment = amap[align]
    pf = p.paragraph_format
    pf.first_line_indent = Cm(indent)
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    if spacing == 1.5:
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    else:
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = spacing
    if keep:
        keep_with_next(p)
    if page_break:
        pf.page_break_before = True
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = FONT
        r.font.all_caps = caps
        if color:
            r.font.color.rgb = color
    return p


def RICH(doc, parts, align="justify", indent=1.0, size=13, space_after=6,
         spacing=1.5, bullet=False):
    """parts: list của (text, bold, italic)."""
    p = doc.add_paragraph()
    amap = {"justify": WD_ALIGN_PARAGRAPH.JUSTIFY, "center": WD_ALIGN_PARAGRAPH.CENTER,
            "left": WD_ALIGN_PARAGRAPH.LEFT, "right": WD_ALIGN_PARAGRAPH.RIGHT}
    p.alignment = amap[align]
    pf = p.paragraph_format
    if bullet:
        pf.left_indent = Cm(1.0)
        pf.first_line_indent = Cm(-0.5)
    else:
        pf.first_line_indent = Cm(indent)
    pf.space_after = Pt(space_after)
    if spacing == 1.5:
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    else:
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = spacing
    for text, b, i in parts:
        r = p.add_run(text)
        r.bold = b
        r.italic = i
        r.font.size = Pt(size)
        r.font.name = FONT
    return p


def BULLETS(doc, items, size=13, char="\u2013", indent=1.0, space_after=4,
            giu=False):
    """giu=True: khoá cả khối không tách trang (tránh dòng gạch đầu dòng mồ côi)."""
    for k, it in enumerate(items):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.left_indent = Cm(indent + 0.6)
        pf.first_line_indent = Cm(-0.6)
        pf.space_after = Pt(space_after)
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        if giu and k < len(items) - 1:
            keep_with_next(p)
        r = p.add_run(char + " ")
        r.font.size = Pt(size)
        r.font.name = FONT
        if isinstance(it, (tuple, list)):
            for text, b, i in it:
                rr = p.add_run(text)
                rr.bold = b
                rr.italic = i
                rr.font.size = Pt(size)
                rr.font.name = FONT
        else:
            r2 = p.add_run(it)
            r2.font.size = Pt(size)
            r2.font.name = FONT


def H(doc, text, level=1, page_break_before=False):
    if page_break_before:
        doc.add_page_break()
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.name = FONT
        r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return h


# ----------------------------------------------------------------- hình
def FIGURE(doc, path, caption, width_cm=15.0, space_after_caption=14,
           max_h_cm=18.6):
    """Chèn hình. Nếu tỉ lệ ảnh làm chiều cao vượt max_h_cm thì thu theo chiều cao."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            rong, cao = im.size
        if rong and cao:
            cao_cm = width_cm * cao / rong
            if cao_cm > max_h_cm:
                width_cm = max_h_cm * rong / cao
    except Exception:
        pass
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    keep_with_next(p)
    p.add_run().add_picture(path, width=Cm(width_cm))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after = Pt(space_after_caption)
    c.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = c.add_run(caption)
    r.font.size = Pt(13)
    r.font.name = FONT
    r.italic = True
    return p


def CAPTION(doc, text, space_before=8):
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_before = Pt(space_before)
    c.paragraph_format.space_after = Pt(3)
    c.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    keep_with_next(c)
    r = c.add_run(text)
    r.font.size = Pt(13)
    r.font.name = FONT
    r.italic = True
    return c


def TABLE(doc, headers, rows, widths, caption=None, size=13,
          header_fill=None, header_font_color=RGBColor(0x00, 0x00, 0x00),
          zebra=None, align_cols=None, space_after=10, row_h=None):
    if caption:
        CAPTION(doc, caption)
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.width = Cm(widths[i])
        if header_fill:
            shade_cell(cell, header_fill)
        set_cell_margins(cell)
        cell_vertical_center(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        r = p.add_run(str(h))
        r.bold = True
        r.font.size = Pt(size)
        r.font.name = FONT
        r.font.color.rgb = header_font_color
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        if row_h:
            t.rows[-1].height = Cm(row_h)
        for i, val in enumerate(row):
            cell = cells[i]
            cell.width = Cm(widths[i])
            set_cell_margins(cell)
            cell_vertical_center(cell)
            if zebra and ri % 2 == 1:
                shade_cell(cell, zebra)
            # không cho Word ngắt một dòng của bảng sang trang khác:
            # dòng bị cắt đôi trông như ô trống, rất khó đọc
            trPr = cell._tc.getparent().get_or_add_trPr()
            if trPr.find(qn("w:cantSplit")) is None:
                trPr.append(_el("w:cantSplit"))
            p = cell.paragraphs[0]
            a = "left"
            if align_cols and align_cols[i] == "c":
                a = "center"
            elif align_cols and align_cols[i] == "r":
                a = "right"
            p.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT,
                           "center": WD_ALIGN_PARAGRAPH.CENTER,
                           "right": WD_ALIGN_PARAGRAPH.RIGHT}[a]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            # cho phép xuống dòng bằng \n
            lines = str(val).split("\n")
            for li, line in enumerate(lines):
                r = p.add_run(line)
                r.font.size = Pt(size)
                r.font.name = FONT
                if li < len(lines) - 1:
                    r.add_break()
    # Bảng ngắn: buộc nằm trọn trên một trang. Đặt keepNext cho mọi đoạn
    # của mọi dòng trừ dòng cuối, Word sẽ không ngắt bảng sang trang khác.
    # Chỉ áp dụng cho bảng ít dòng, vì bảng dài mà khoá cứng sẽ đẩy cả bảng
    # sang trang sau và để lại khoảng trắng lớn ở trang trước.
    if len(rows) <= 12:
        # chỉ giữ dòng ĐẦU dính với dòng thứ hai; khoá cả bảng làm renderer
        # bỏ qua keepNext của tiêu đề và tiêu đề bị bỏ rơi lại trang trước
        for cell in t.rows[0].cells:
            for para in cell.paragraphs:
                keep_with_next(para)

    # viền ngoài
    tbl = t._tbl
    tblPr = tbl.tblPr
    borders = _el("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        borders.append(_el("w:" + edge, **{"w:val": "single", "w:sz": 4,
                                           "w:space": 0, "w:color": "000000"}))
    tblPr.append(borders)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(space_after)
    sp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    return t


# ----------------------------------------------------------------- mã nguồn
def _ngat_dong(line, size, width_cm):
    """Ngắt dòng mã quá dài, thêm thụt lề cho phần tiếp theo."""
    # Courier New rộng 0,6 em; trừ lề trái 0,25 + lề phải 0,1 cm
    rong_ky_tu = size * 0.6 / 28.3465  # cm
    so_ky_tu = int((width_cm - 0.35) / rong_ky_tu)
    if len(line) <= so_ky_tu:
        return [line]
    thut = len(line) - len(line.lstrip())
    thut = min(thut, 8)
    dau = " " * thut
    out, con = [], line
    while len(con) > so_ky_tu:
        cat = con.rfind(" ", 0, so_ky_tu)
        if cat <= thut + 4:
            cat = so_ky_tu
        out.append(con[:cat].rstrip())
        con = dau + "    " + con[cat:].lstrip()
    out.append(con)
    return out


def CODE(doc, code, caption=None, size=8.5, width_cm=15.5, lang=None,
         space_after=10):
    if caption:
        CAPTION(doc, caption)
    lines = []
    for raw_line in code.rstrip("\n").split("\n"):
        lines.extend(_ngat_dong(raw_line, size, width_cm))
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.line_spacing = Pt(size + 2.4)
        pf.space_after = Pt(0)
        pf.space_before = Pt(0)
        pf.left_indent = Cm(0.25)
        pf.right_indent = Cm(0.1)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        shade_paragraph(p, "F6F8FA")
        pPr = p._p.get_or_add_pPr()
        bdr = _el("w:pBdr")
        bdr.append(_el("w:left", **{"w:val": "single", "w:sz": 12, "w:space": 4,
                                    "w:color": "B9C7D4"}))
        pPr.append(bdr)
        # Khối ngắn giữ liền một trang; khối dài cho phép ngắt trang nhưng
        # bốn dòng cuối luôn dính nhau để không còn dòng mồ côi ở trang sau.
        if i < len(lines) - 1 and (len(lines) <= 26 or i >= len(lines) - 4):
            keep_with_next(p)
        r = p.add_run(line if line else " ")
        r.font.name = MONO
        r.font.size = Pt(size)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), MONO)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(space_after)
    sp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE


INLINE_CODE_COUNTER = [0]


def add_inline_code(paragraph, text, size=11.5):
    r = paragraph.add_run(text)
    r.font.name = MONO
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return r


def NOTE_BOX(doc, title, text, fill=None, border="000000"):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5)
    pf.right_indent = Cm(0.3)
    pf.space_before = Pt(6)
    pf.space_after = Pt(10)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.3
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if fill:
        shade_paragraph(p, fill)
    pPr = p._p.get_or_add_pPr()
    bdr = _el("w:pBdr")
    for edge in ("top", "left", "bottom", "right"):
        bdr.append(_el("w:" + edge, **{"w:val": "single", "w:sz": 4,
                                       "w:space": 4, "w:color": border}))
    pPr.append(bdr)
    r = p.add_run(title + ": ")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.name = FONT
    if isinstance(text, list):
        for t, b, i in text:
            rr = p.add_run(t)
            rr.bold = b
            rr.italic = i
            rr.font.size = Pt(11.5)
            rr.font.name = FONT
    else:
        rr = p.add_run(text)
        rr.font.size = Pt(11.5)
        rr.font.name = FONT
    return p


def TOC(doc, levels="1-3"):
    p = doc.add_paragraph()
    add_field(p, ' TOC \\o "%s" \\h \\z \\u ' % levels,
              "Mục lục sẽ được cập nhật khi mở trong Microsoft Word (bấm chuột phải → Update Field, hoặc chọn toàn bộ rồi nhấn F9).")
    return p


def TOC_TINH(doc, muc, levels="1-3", tab_cm=15.6):
    """Mục lục tĩnh có dấu chấm dẫn và số trang.

    muc = list các dict {"cap": 1..3, "ten": str, "trang": int|str}
    Số dòng cố định nên bố cục không đổi giữa các lần dựng, nhờ đó
    số trang đo được ở lần dựng trước vẫn đúng.
    """
    from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
    for m in muc:
        cap = int(m.get("cap", 1))
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(0.0 + 0.7 * (cap - 1))
        pf.first_line_indent = Cm(0)
        pf.space_before = Pt(7 if cap == 1 else 0)
        pf.space_after = Pt(3 if cap == 1 else 1)
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = 1.0
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.tab_stops.add_tab_stop(Cm(tab_cm), WD_TAB_ALIGNMENT.RIGHT,
                                  WD_TAB_LEADER.DOTS)
        r = p.add_run(m["ten"])
        r.font.name = FONT
        r.font.size = Pt(12.5 if cap == 1 else 12)
        r.bold = (cap == 1)
        r2 = p.add_run("\t%s" % m.get("trang", ""))
        r2.font.name = FONT
        r2.font.size = Pt(12.5 if cap == 1 else 12)
        r2.bold = (cap == 1)


def DS_TINH(doc, ds, nhan, tab_cm=15.4, size=12.5):
    """Danh mục bảng/hình có số trang.

    ds = list (so, ten, trang) ; trang có thể là "" nếu chưa đo.
    """
    from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
    for so, ten, trang in ds:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(1.5)
        pf.first_line_indent = Cm(-1.5)
        pf.space_before = Pt(0)
        pf.space_after = Pt(5)
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.tab_stops.add_tab_stop(Cm(tab_cm), WD_TAB_ALIGNMENT.RIGHT,
                                  WD_TAB_LEADER.DOTS)
        r = p.add_run("%s %s. " % (nhan, so))
        r.bold = True
        r.font.size = Pt(size)
        r.font.name = FONT
        r2 = p.add_run(ten)
        r2.font.size = Pt(size)
        r2.font.name = FONT
        r3 = p.add_run("\t%s" % trang)
        r3.font.size = Pt(size)
        r3.font.name = FONT
