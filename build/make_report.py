# -*- coding: utf-8 -*-
"""Lắp ráp báo cáo hoàn chỉnh thành một tệp .docx."""
import os
import sys

from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
import json
from docx_lib import (new_document, footer_page_number, header_text, P, FONT,
                      add_field, _el)


def tach_than(doc):
    """Bìa không đánh số; phần thân bắt đầu lại từ trang 1."""
    sec1 = doc.sections[0]
    f1 = sec1.footer
    for pr in list(f1.paragraphs):
        pr._element.getparent().remove(pr._element)
    f1.add_paragraph()

    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.footer.is_linked_to_previous = False
    sec2.header.is_linked_to_previous = True
    for key in ("page_width", "page_height", "top_margin", "bottom_margin",
                "left_margin", "right_margin", "header_distance",
                "footer_distance"):
        setattr(sec2, key, getattr(sec1, key))

    p = sec2.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = add_field(p, " PAGE ", "1")
    r.font.name = FONT
    r.font.size = Pt(11)

    sectPr = sec2._sectPr
    for old in sectPr.findall(
            "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgNumType"):
        sectPr.remove(old)
    sectPr.append(_el("w:pgNumType", **{"w:start": 1}))
    return sec2


from phan_dau import (trang_bia, phieu_nhan_xet, loi_cam_on, muc_luc,
                      danh_muc_bang, danh_muc_hinh, danh_muc_tu_viet_tat,
                      loi_mo_dau)
from chuong12 import chuong_1, chuong_2
from chuong3 import chuong_3
from chuong45 import chuong_4, chuong_5
from tail import tai_lieu_tham_khao, phu_luc

# ----------------------------------------------------------------------
# Danh mục bảng và hình: (số, tiêu đề)
BANG = [
    ("0.1", "Danh mục từ viết tắt dùng trong báo cáo"),
    ("1.1", "Trình tự thực hiện đề tài"),
    ("2.1", "Ba dạng chuẩn đầu tiên"),
    ("2.2", "Công nghệ sử dụng trong đề tài"),
    ("3.1", "Các tác nhân của hệ thống"),
    ("3.2", "Danh sách yêu cầu chức năng"),
    ("3.3", "Yêu cầu phi chức năng và ảnh hưởng tới thiết kế"),
    ("3.4", "Quy tắc chuyển đổi ER sang mô hình quan hệ"),
    ("3.5", "Các trường hợp phi chuẩn hoá có chủ ý"),
    ("3.6", "Cấu trúc bảng vai_tro"),
    ("3.7", "Cấu trúc bảng nguoi_dung"),
    ("3.8", "Cấu trúc bảng dia_chi_giao_hang"),
    ("3.9", "Cấu trúc bảng thuong_hieu"),
    ("3.10", "Cấu trúc bảng danh_muc"),
    ("3.11", "Cấu trúc bảng san_pham"),
    ("3.12", "Cấu trúc bảng hinh_anh_san_pham"),
    ("3.13", "Cấu trúc bảng bien_the_san_pham"),
    ("3.14", "Cấu trúc bảng nha_cung_cap"),
    ("3.15", "Cấu trúc bảng phieu_nhap"),
    ("3.16", "Cấu trúc bảng chi_tiet_phieu_nhap"),
    ("3.17", "Cấu trúc bảng gio_hang"),
    ("3.18", "Cấu trúc bảng chi_tiet_gio_hang"),
    ("3.19", "Cấu trúc bảng ma_giam_gia"),
    ("3.20", "Cấu trúc bảng don_hang"),
    ("3.21", "Cấu trúc bảng chi_tiet_don_hang"),
    ("3.22", "Cấu trúc bảng lich_su_trang_thai_don_hang"),
    ("3.23", "Cấu trúc bảng danh_gia"),
    ("3.24", "Cấu trúc bảng danh_muc_bai_viet"),
    ("3.25", "Cấu trúc bảng bai_viet"),
    ("3.26", "Cấu trúc bảng lien_he"),
    ("3.27", "Cấu trúc bảng nhat_ky_he_thong"),
    ("3.28", "Cấu trúc bảng anh_giao_dien"),
    ("3.29", "Thống kê ràng buộc và chỉ mục của CSDL"),
    ("3.30", "Danh sách 26 khoá ngoại"),
    ("3.31", "Các chỉ mục được tạo có chủ đích"),
    ("4.1", "Môi trường cài đặt"),
    ("4.2", "Kết quả tạo lập 23 bảng và nạp dữ liệu mẫu"),
    ("4.3", "Kết quả kiểm thử các ràng buộc toàn vẹn"),
    ("4.4", "Kết quả doanh thu theo tháng"),
    ("4.5", "Năm sản phẩm bán chạy nhất"),
    ("4.6", "Doanh thu theo danh mục sản phẩm"),
    ("5.1", "Các hướng phát triển đề xuất"),
    ("C.1", "Tài khoản dùng thử trong dữ liệu mẫu"),
]

HINH = [
    ("2.1", "Kiến trúc ba lớp của hệ thống"),
    ("2.2", "Luồng xử lý yêu cầu trong Spring MVC"),
    ("3.1", "Biểu đồ use case tổng quát của hệ thống"),
    ("3.2", "Sơ đồ phân cấp chức năng của hệ thống"),
    ("3.3", "Mô hình thực thể - liên kết của hệ thống (23 thực thể)"),
    ("3.4", "Biểu đồ lớp rút gọn của tầng nghiệp vụ"),
    ("3.5", "Biểu đồ tuần tự luồng đặt hàng"),
    ("4.1", "Kiến trúc triển khai hệ thống"),
    ("4.2", "Trình tự xử lý đăng nhập và phân quyền"),
    ("4.3", "Trang chủ - giới thiệu thương hiệu và sản phẩm nổi bật"),
    ("4.4", "Trang danh sách sản phẩm với bộ lọc và sắp xếp"),
    ("4.5", "Trang chi tiết sản phẩm - thư viện ảnh, quy cách, đánh giá"),
    ("4.6", "Trang giỏ hàng"),
    ("4.7", "Trang thanh toán"),
    ("4.8", "Trang tra cứu đơn hàng theo mã"),
    ("4.9", "Trang danh sách bài viết giới thiệu"),
    ("4.10", "Trang liên hệ"),
    ("4.11", "Trang tổng quan quản trị"),
    ("4.12", "Trang quản lý đơn hàng"),
    ("4.13", "Trang chi tiết đơn hàng và đổi trạng thái"),
    ("4.14", "Trang quản lý sản phẩm"),
    ("4.15", "Trang sửa sản phẩm và danh sách biến thể"),
    ("4.16", "Trang duyệt đánh giá"),
    ("4.17", "Trang quản lý người dùng"),
    ("4.18", "Trang quản lý hình ảnh"),
    ("4.19", "Trang thêm sản phẩm mới"),
    ("4.20", "Trang thêm bài viết mới"),
]


MUC_LUC = [
    (1, "LỜI MỞ ĐẦU"),
    (1, "CHƯƠNG 1. GIỚI THIỆU ĐỀ TÀI"),
    (2, "1.1. Lý do chọn đề tài"),
    (2, "1.2. Mục tiêu của đề tài"),
    (2, "1.3. Đối tượng và phạm vi nghiên cứu"),
    (3, "1.3.1. Đối tượng nghiên cứu"),
    (3, "1.3.2. Phạm vi nghiên cứu"),
    (2, "1.4. Phương pháp thực hiện"),
    (2, "1.5. Bố cục báo cáo"),
    (1, "CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG"),
    (2, "2.1. Cơ sở dữ liệu quan hệ"),
    (3, "2.1.1. Khái niệm cơ bản"),
    (3, "2.1.2. Toàn vẹn dữ liệu"),
    (3, "2.1.3. Chuẩn hoá"),
    (2, "2.2. Kiến trúc ứng dụng web"),
    (3, "2.2.1. Mô hình MVC"),
    (3, "2.2.2. Luồng xử lý yêu cầu trong Spring MVC"),
    (2, "2.3. Công nghệ sử dụng"),
    (2, "2.4. Những đặc điểm của MySQL 8 liên quan trực tiếp tới đề tài"),
    (1, "CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG"),
    (2, "3.1. Khảo sát hiện trạng và xác định yêu cầu"),
    (2, "3.2. Tác nhân và biểu đồ use case"),
    (2, "3.3. Sơ đồ phân cấp chức năng"),
    (2, "3.4. Yêu cầu chức năng và phi chức năng"),
    (3, "3.4.1. Yêu cầu chức năng"),
    (3, "3.4.2. Yêu cầu phi chức năng"),
    (2, "3.5. Thiết kế cơ sở dữ liệu"),
    (3, "3.5.1. Mô hình thực thể - liên kết"),
    (3, "3.5.2. Quy tắc chuyển mô hình ER sang mô hình quan hệ"),
    (3, "3.5.3. Chuẩn hoá và biện luận phi chuẩn hoá"),
    (2, "3.6. Từ điển dữ liệu"),
    (3, "3.6.1. Nhóm bảng người dùng và phân quyền"),
    (3, "3.6.2. Nhóm bảng danh mục và sản phẩm"),
    (3, "3.6.3. Nhóm bảng kho và nhà cung cấp"),
    (3, "3.6.4. Nhóm bảng bán hàng"),
    (3, "3.6.5. Nhóm bảng nội dung và hệ thống"),
    (2, "3.7. Ràng buộc toàn vẹn và chỉ mục"),
    (3, "3.7.1. Khoá ngoại"),
    (3, "3.7.2. Ràng buộc CHECK"),
    (3, "3.7.3. Chỉ mục"),
    (2, "3.8. Thiết kế lớp đối tượng và luồng xử lý"),
    (1, "CHƯƠNG 4. CÀI ĐẶT VÀ KẾT QUẢ"),
    (2, "4.1. Môi trường cài đặt"),
    (3, "4.1.1. Khởi tạo CSDL bằng Docker"),
    (3, "4.1.2. Cấu hình kết nối"),
    (2, "4.2. Kết quả tạo lập CSDL"),
    (2, "4.3. Tầng truy cập dữ liệu bằng Java"),
    (3, "4.3.1. Truy vấn tùy biến"),
    (3, "4.3.2. Giao dịch khi đặt hàng"),
    (2, "4.4. Kết quả kiểm thử ràng buộc"),
    (2, "4.5. Kết quả truy vấn thống kê"),
    (3, "4.5.1. Doanh thu theo tháng"),
    (3, "4.5.2. Sản phẩm bán chạy"),
    (3, "4.5.3. Doanh thu theo danh mục"),
    (2, "4.6. Kiến trúc triển khai và phân quyền"),
    (3, "4.6.1. Xác thực và phân quyền"),
    (2, "4.7. Kết quả giao diện"),
    (3, "4.7.1. Khu vực khách hàng"),
    (3, "4.7.2. Khu vực quản trị"),
    (2, "4.8. Đánh giá kết quả đạt được"),
    (1, "CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN"),
    (2, "5.1. Kết luận"),
    (2, "5.2. Hướng phát triển"),
    (1, "TÀI LIỆU THAM KHẢO"),
    (1, "PHỤ LỤC"),
    (2, "PHỤ LỤC A. TOÀN BỘ MÃ ĐỊNH NGHĨA DỮ LIỆU"),
    (2, "PHỤ LỤC B. MÃ NGUỒN TẦNG TRUY CẬP DỮ LIỆU"),
    (2, "PHỤ LỤC C. HƯỚNG DẪN CHẠY LẠI ĐỀ TÀI"),
]

TEP_MUC_LUC = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "muc_luc.json")


def nap_muc_luc():
    """Đọc số trang đã đo được ở lần dựng trước (nếu có)."""
    so_trang = {}
    if os.path.exists(TEP_MUC_LUC):
        with open(TEP_MUC_LUC, encoding="utf-8") as f:
            so_trang = json.load(f)
    return [{"cap": c, "ten": t, "trang": so_trang.get(t, "")}
            for c, t in MUC_LUC]


TEP_DS_TRANG = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "ds_trang.json")

def nap_ds_trang():
    """Số trang đã đo cho danh mục bảng và danh mục hình."""
    if os.path.exists(TEP_DS_TRANG):
        with open(TEP_DS_TRANG, encoding="utf-8") as f:
            return json.load(f)
    return {}


def kiem_tra_tep():
    thieu = []
    for f in ("figures/hinh_2_1_kien_truc.png",
              "figures/hinh_2_2_spring_mvc.png",
              "figures/hinh_3_1_usecase.png",
              "figures/hinh_1_1_phan_cap_chuc_nang.png",
              "figures/hinh_3_2_mo_hinh_quan_he.png",
              "figures/hinh_3_3_bieu_do_lop.png",
              "figures/hinh_3_4_tuan_tu_dat_hang.png",
              "figures/hinh_5_1_trien_khai.png",
              "figures/hinh_4_1_tuan_tu_dang_nhap.png"):
        if not os.path.exists(f):
            thieu.append(f)
    for ten in ("01-trang-chu", "02-danh-sach-san-pham", "03-chi-tiet-san-pham",
                "04-gio-hang", "05-thanh-toan", "06-bai-viet",
                "09-lien-he", "10-tra-cuu-don", "13-quan-tri-tong-quan",
                "14-quan-tri-don-hang", "15-quan-tri-chi-tiet-don",
                "16-quan-tri-san-pham", "17-quan-tri-sua-san-pham",
                "18-quan-tri-danh-gia", "20-quan-tri-nguoi-dung"):
        f = "figures/giao-dien/%s.png" % ten
        if not os.path.exists(f):
            thieu.append(f)
    if thieu:
        print("THIẾU TỆP:")
        for t in thieu:
            print("  -", t)
        sys.exit(1)


def main():
    kiem_tra_tep()
    doc = new_document()

    # Bìa và các trang đầu: không đánh số
    trang_bia(doc)
    tach_than(doc)
    # bìa không có dòng chạy; dòng chạy chỉ đặt từ section thân bài
    header_text(doc, "Báo cáo đồ án môn Công nghệ Java – Đề tài số 24", chi_so=1)
    phieu_nhan_xet(doc, dau_trang=False)
    loi_cam_on(doc)
    muc_luc(doc, nap_muc_luc())
    ds_trang = nap_ds_trang()
    danh_muc_bang(doc, BANG, ds_trang)
    danh_muc_hinh(doc, HINH, ds_trang)
    danh_muc_tu_viet_tat(doc)
    loi_mo_dau(doc)

    chuong_1(doc)
    chuong_2(doc)
    chuong_3(doc)
    chuong_4(doc)
    chuong_5(doc)
    tai_lieu_tham_khao(doc)
    phu_luc(doc)


    ten_tep = "BaoCao_Java_De24_TraOlong.docx"
    doc.save(ten_tep)

    # Thống kê nhanh
    so_doan = len(doc.paragraphs)
    so_bang = len(doc.tables)
    so_hinh = sum(1 for s in doc.inline_shapes)
    print("Đã lưu: %s" % ten_tep)
    print("  đoạn văn: %d | bảng: %d | hình: %d" %
          (so_doan, so_bang, so_hinh))
    print("  dung lượng: %.1f KB" % (os.path.getsize(ten_tep) / 1024))


if __name__ == "__main__":
    main()
