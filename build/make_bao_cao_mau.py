# -*- coding: utf-8 -*-
"""Dựng báo cáo theo MAU-BAO-CAO-CONG-NGHE-JAVA.pdf.

Quy trình hai lượt:
  * lượt 1 dựng thân bài vào một tài liệu nháp để thu được danh sách hình,
    bảng và các tiêu đề mục (nhờ vậy mục lục không bao giờ lệch với thân bài);
  * lượt 2 dựng tài liệu thật, chèn các trang mục lục bằng số liệu vừa thu.

Số trang trong mục lục đọc từ build/trang_mau.json. Lần dựng đầu tiên tệp
này chưa có nên mục lục để trống số; sau khi chuyển sang PDF và đo, chạy
lại lần nữa để điền số. Lặp tới khi số ổn định.
"""
import json
import os
import sys

from docx.shared import Pt, Cm
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_lib import (new_document, dat_font_theme, chuan_hoa_font,
                       P, FONT)
import mau_lib
from mau_lib import (bia, loi_cam_on, muc_luc,
                     danh_muc_hinh, danh_muc_bang, viet_tat, khung_vien,
                     so_la_ma, so_a_rap, chan_trang, bo_chan_trang,
                     dat_lai, HINH, BANG)
import mau_chuong
import mau_chuong2
import mau_chuong3a
import mau_chuong4

RA = "BaoCao_TraOlong.docx"
TRANG_JSON = "build/trang_mau.json"

DE_TAI = ("XÂY DỰNG CƠ SỞ DỮ LIỆU VÀ WEBSITE BÁN TRÀ "
          "THƯƠNG HIỆU TRÀ OLONG")
SINH_VIEN = [
    ("Đỗ Thiện Lĩnh", "5260095"),
    ("Trần Quốc Toàn", "5260135"),
    ("Dương Bảo Long", "5260101"),
    ("Trương Văn Quyết", "5260124"),
]

# Các mục cố định ở phần đầu — mẫu liệt kê chúng trong mục lục nội dung.
DAU_SACH = [
    ("LỜI CẢM ƠN", 1),
    ("MỤC LỤC NỘI DUNG", 1),
    ("MỤC LỤC HÌNH ẢNH", 1),
    ("MỤC LỤC BẢNG", 1),
    ("DANH MỤC VIẾT TẮT", 1),
]

VIET_TAT = [
    ("AI", "Artificial Intelligence", "Trí tuệ nhân tạo"),
    ("BCrypt", "Blowfish Crypt", "Thuật toán băm mật khẩu có muối"),
    ("CRUD", "Create - Read - Update - Delete",
     "Bốn thao tác cơ bản trên dữ liệu"),
    ("CSDL", "Cơ sở dữ liệu", "Nơi lưu trữ dữ liệu của hệ thống"),
    ("EER", "Enhanced Entity - Relationship",
     "Mô hình thực thể - liên kết mở rộng"),
    ("FULLTEXT", "Full-text index", "Chỉ mục tìm kiếm toàn văn của MySQL"),
    ("JPQL", "Java Persistence Query Language",
     "Ngôn ngữ truy vấn hướng đối tượng của JPA"),
    ("MVC", "Model - View - Controller",
     "Mẫu kiến trúc ba thành phần"),
    ("ORM", "Object - Relational Mapping",
     "Ánh xạ giữa đối tượng và bảng dữ liệu"),
    ("RESTRICT", "Restrict", "Quy tắc chặn xoá khi còn bản ghi tham chiếu"),
    ("SKU", "Stock Keeping Unit", "Mã đơn vị lưu kho của từng quy cách"),
    ("SQL", "Structured Query Language", "Ngôn ngữ truy vấn có cấu trúc"),
    ("UUID", "Universally Unique Identifier",
     "Chuỗi định danh duy nhất toàn cầu"),
]


def _bo_khung_vien(sec):
    """Gỡ khung viền bị python-docx sao chép sang section mới."""
    from mau_lib import bo_sectpr
    bo_sectpr(sec._sectPr, "pgBorders")


def _thu_muc_danh_sach(doc, ngat_trang=True):
    """Lượt nháp: chỉ dựng thân bài để thu hinh/bang và tiêu đề mục."""
    mau_chuong.chuong_1(doc, ngat_trang=ngat_trang)
    mau_chuong2.chuong_2(doc)
    mau_chuong3a.chuong_3(doc)
    mau_chuong4.chuong_4(doc)
    mau_chuong4.tai_lieu(doc)


def thu_thap():
    """Dựng nháp, trả về danh sách tiêu đề mục cùng hinh/bang."""
    dat_lai()
    doc = new_document()
    dat_font_theme(doc, FONT)
    _thu_muc_danh_sach(doc)
    muc = [(int(p.style.name.split()[-1]), p.text.strip())
           for p in doc.paragraphs
           if p.style.name.startswith("Heading") and p.text.strip()]
    return muc, list(HINH), list(BANG)


def dung(muc, hinh, bang, trang):
    """Dựng tài liệu thật. `trang` là dict tiêu đề -> số trang in."""
    dat_lai()
    doc = new_document()
    dat_font_theme(doc, FONT)
    sec_dau = doc.sections[0]

    # ---------------------------------------------------------- trang bìa
    bia(doc, DE_TAI, sinh_vien=SINH_VIEN)

    # ------------------------------------------------- phần đầu, số La Mã
    # Lưu ý: python-docx SAO CHÉP thuộc tính section khi thêm section mới,
    # nên khung viền và số trang phải đặt SAU KHI đã tạo đủ các section.
    doc.add_section(WD_SECTION.NEW_PAGE)
    loi_cam_on(doc,
               sinh_vien=[t for t, _ in SINH_VIEN],
               noi="Hà Nội", thang_nam="tháng 12 năm 2025", ngat_trang=False)

    # ------------------------------------------------------ các trang mục lục
    ds_muc = ([{"cap": c, "ten": t, "trang": trang.get(t, "")}
               for t, c in DAU_SACH] +
              [{"cap": c, "ten": t, "trang": trang.get(t, "")}
               for c, t in muc])
    muc_luc(doc, ds_muc)

    ds_hinh = [(so, ten, trang.get("H:%d" % so, "")) for so, ten in hinh]
    danh_muc_hinh(doc, ds_hinh)

    ds_bang = [(so, ten, trang.get("B:%d" % so, "")) for so, ten in bang]
    danh_muc_bang(doc, ds_bang, page_break=True)
    viet_tat(doc, VIET_TAT, page_break=False)

    # ----------------------------------------------------- thân bài, số Ả Rập
    doc.add_section(WD_SECTION.NEW_PAGE)
    _thu_muc_danh_sach(doc, ngat_trang=False)

    # ------------------------------------------------------------- đánh số
    sec_bia, sec_dau, sec_than = doc.sections[0], doc.sections[1], doc.sections[2]
    for sec in (sec_dau, sec_than):
        _bo_khung_vien(sec)
        sec.header.is_linked_to_previous = False

    khung_vien(sec_bia)
    bo_chan_trang(sec_bia)

    so_la_ma(sec_dau, bat_dau=1)
    chan_trang(sec_dau, co_so=True, trai=False)

    so_a_rap(sec_than, bat_dau=1)
    chan_trang(sec_than, co_so=True, trai=False)

    doc.save(RA)
    chuan_hoa_font(RA, FONT, in_ra=True)
    return doc


def main():
    trang = {}
    if os.path.exists(TRANG_JSON):
        with open(TRANG_JSON, encoding="utf-8") as f:
            trang = json.load(f)
    muc, hinh, bang = thu_thap()
    doc = dung(muc, hinh, bang, trang)
    print("Đã ghi %s" % RA)
    print("  %d đoạn văn, %d bảng, %d hình"
          % (len(doc.paragraphs), len(doc.tables),
             len(doc.inline_shapes)))
    print("  mục lục: %d mục | hình: %d | bảng: %d"
          % (len(muc) + len(DAU_SACH), len(hinh), len(bang)))


if __name__ == "__main__":
    main()
