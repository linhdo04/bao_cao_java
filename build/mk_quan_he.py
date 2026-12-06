# -*- coding: utf-8 -*-
"""Sinh các sơ đồ quan hệ hai bảng cho mục 2.3.1 (kiểu mẫu báo cáo).

Mỗi quan hệ là một hình nhỏ gồm hai khối thực thể và đường nối ghi bản số.
"""
import subprocess
import os

RA = "figures/quan-he"
os.makedirs(RA, exist_ok=True)

# (tên tệp, bảng trái, các cột trái, bảng phải, các cột phải,
#  nhãn bản số trái, nhãn bản số phải, nhãn đường nối)
QUAN_HE = [
    ("01-nguoi-dung-don-hang", "NGUOI_DUNG", ["id", "ho_ten", "email"],
     "DON_HANG", ["id", "ma_don", "nguoi_dung_id"],
     "1", "N", "đặt hàng"),
    ("02-don-hang-chi-tiet", "DON_HANG", ["id", "ma_don", "tong_tien"],
     "CHI_TIET_DON_HANG", ["id", "don_hang_id", "bien_the_id", "so_luong"],
     "1", "N", "gồm"),
    ("03-bien-the-chi-tiet", "BIEN_THE_SAN_PHAM", ["id", "ma_sku", "gia_ban"],
     "CHI_TIET_DON_HANG", ["id", "bien_the_id", "so_luong", "don_gia"],
     "1", "N", "được bán trong"),
    ("04-san-pham-bien-the", "SAN_PHAM", ["id", "ten_san_pham", "slug"],
     "BIEN_THE_SAN_PHAM", ["id", "san_pham_id", "ma_sku"],
     "1", "N", "có quy cách"),
    ("05-danh-muc-san-pham", "DANH_MUC", ["id", "ten_danh_muc", "slug"],
     "SAN_PHAM", ["id", "ten_san_pham", "danh_muc_id"],
     "1", "N", "phân loại"),
    ("06-thuong-hieu-san-pham", "THUONG_HIEU", ["id", "ten_thuong_hieu"],
     "SAN_PHAM", ["id", "ten_san_pham", "thuong_hieu_id"],
     "1", "N", "sản xuất"),
    ("07-san-pham-hinh-anh", "SAN_PHAM", ["id", "ten_san_pham"],
     "HINH_ANH_SAN_PHAM", ["id", "san_pham_id", "duong_dan"],
     "1", "N", "có ảnh"),
    ("08-san-pham-danh-gia", "SAN_PHAM", ["id", "ten_san_pham"],
     "DANH_GIA", ["id", "san_pham_id", "so_sao"],
     "1", "N", "được đánh giá"),
    ("09-danh-muc-tu-than", "DANH_MUC", ["id", "ten_danh_muc", "danh_muc_cha_id"],
     "DANH_MUC (con)", ["id", "ten_danh_muc", "danh_muc_cha_id"],
     "1", "N", "thuộc danh mục cha"),
    ("10-nha-cung-cap-phieu", "NHA_CUNG_CAP", ["id", "ten_nha_cung_cap"],
     "PHIEU_NHAP", ["id", "ma_phieu", "nha_cung_cap_id"],
     "1", "N", "cung cấp"),
    ("11-phieu-nhap-chi-tiet", "PHIEU_NHAP", ["id", "ma_phieu", "ngay_nhap"],
     "CHI_TIET_PHIEU_NHAP", ["id", "phieu_nhap_id", "bien_the_id"],
     "1", "N", "gồm"),
    ("12-vai-tro-nguoi-dung", "VAI_TRO", ["id", "ma_vai_tro", "ten_vai_tro"],
     "NGUOI_DUNG", ["id", "ho_ten", "vai_tro_id"],
     "1", "N", "được gán"),
    ("13-nguoi-dung-dia-chi", "NGUOI_DUNG", ["id", "ho_ten"],
     "DIA_CHI_GIAO_HANG", ["id", "nguoi_dung_id", "tinh_thanh"],
     "1", "N", "có địa chỉ"),
    ("14-nguoi-dung-gio-hang", "NGUOI_DUNG", ["id", "ho_ten"],
     "GIO_HANG", ["id", "nguoi_dung_id", "tong_tam_tinh"],
     "1", "1", "sở hữu"),
    ("15-gio-hang-chi-tiet", "GIO_HANG", ["id", "nguoi_dung_id"],
     "CHI_TIET_GIO_HANG", ["id", "gio_hang_id", "bien_the_id"],
     "1", "N", "chứa"),
    ("16-danh-muc-bai-viet", "DANH_MUC_BAI_VIET", ["id", "ten_danh_muc"],
     "BAI_VIET", ["id", "tieu_de", "danh_muc_bai_viet_id"],
     "1", "N", "phân loại"),
    ("17-nguoi-dung-bai-viet", "NGUOI_DUNG", ["id", "ho_ten"],
     "BAI_VIET", ["id", "tieu_de", "tac_gia_id"],
     "1", "N", "viết"),
    ("18-don-hang-lich-su", "DON_HANG", ["id", "ma_don"],
     "LICH_SU_TRANG_THAI_DON_HANG", ["id", "don_hang_id", "trang_thai_moi"],
     "1", "N", "ghi nhận"),
    ("19-ma-giam-gia-don", "MA_GIAM_GIA", ["id", "ma_giam_gia", "so_tien_giam"],
     "DON_HANG", ["id", "ma_don", "ma_giam_gia_id"],
     "1", "N", "áp dụng cho"),
]

MAU_BANG = "#EAF2E4"
MAU_VIEN = "#2F6B49"


def khoi(ten, cot):
    dong = "".join(
        '      <TR><TD ALIGN="LEFT" PORT="c%d">%s</TD></TR>\n' % (i, c)
        for i, c in enumerate(cot))
    return ('  <<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" '
            'CELLPADDING="4" BGCOLOR="%s" COLOR="%s">\n'
            '    <TR><TD BGCOLOR="%s"><B>%s</B></TD></TR>\n%s  </TABLE>>'
            % (MAU_BANG, MAU_VIEN, "#CFE3C6", ten, dong))


def ve(ten_tep, trai, cot_trai, phai, cot_phai, nhan_trai, nhan_phai, dong):
    dot = """digraph Q {
  graph [rankdir=LR, fontname="Times New Roman", pad="0.15", nodesep=0.55,
         ranksep=0.85, bgcolor="white"];
  node  [shape=plaintext, fontname="Times New Roman", fontsize=11];
  edge  [fontname="Times New Roman", fontsize=10, color="#2F6B49",
         arrowhead=none, penwidth=1.3];

  A [label=%s];
  B [label=%s];

  A -> B [taillabel="%s", headlabel="%s", label=" %s ", fontcolor="#204434"];
}
""" % (khoi(trai, cot_trai), khoi(phai, cot_phai), nhan_trai, nhan_phai, dong)
    tep_dot = os.path.join(RA, ten_tep + ".dot")
    tep_png = os.path.join(RA, ten_tep + ".png")
    with open(tep_dot, "w", encoding="utf-8") as f:
        f.write(dot)
    subprocess.run(["dot", "-Tpng", "-Gdpi=170", tep_dot, "-o", tep_png],
                   check=True)
    return tep_png


ket_qua = []
for bo in QUAN_HE:
    p = ve(*bo)
    ket_qua.append((bo[0], p))

for ten, p in ket_qua:
    print("%-34s %8d B" % (os.path.basename(p), os.path.getsize(p)))
print("Tổng:", len(ket_qua), "hình quan hệ")
