# -*- coding: utf-8 -*-
"""Trích xuất từ điển dữ liệu trực tiếp từ MySQL đang chạy để bảo đảm
báo cáo khớp 100% với script SQL."""
import json, subprocess, re

ORDER = ["vai_tro", "nguoi_dung", "dia_chi_giao_hang", "thuong_hieu", "danh_muc",
         "san_pham", "hinh_anh_san_pham", "bien_the_san_pham", "nha_cung_cap",
         "phieu_nhap", "chi_tiet_phieu_nhap", "gio_hang", "chi_tiet_gio_hang",
         "ma_giam_gia", "don_hang", "chi_tiet_don_hang",
         "lich_su_trang_thai_don_hang", "danh_gia", "danh_muc_bai_viet",
         "bai_viet", "lien_he", "nhat_ky_he_thong", "anh_giao_dien"]

MO_TA = {
 "vai_tro": "Lưu danh mục vai trò (phân quyền) của người dùng trong hệ thống.",
 "nguoi_dung": "Lưu tài khoản của toàn bộ người dùng: quản trị viên, nhân viên và khách hàng.",
 "dia_chi_giao_hang": "Sổ địa chỉ nhận hàng của khách hàng, một khách hàng có thể có nhiều địa chỉ.",
 "thuong_hieu": "Danh mục thương hiệu/dòng trà (Trà Olong Nguyên Bản, Cao Sơn, Thượng Hạng).",
 "danh_muc": "Danh mục sản phẩm phân cấp (tự tham chiếu qua danh_muc_cha_id).",
 "san_pham": "Thông tin chung của sản phẩm trà (một sản phẩm có nhiều biến thể đóng gói).",
 "hinh_anh_san_pham": "Danh sách ảnh của sản phẩm, có một ảnh được đánh dấu là ảnh chính.",
 "bien_the_san_pham": "Biến thể bán thực tế của sản phẩm theo quy cách đóng gói (SKU), nơi lưu giá bán và tồn kho.",
 "nha_cung_cap": "Danh mục nhà cung cấp/đối tác cung ứng nguyên liệu trà.",
 "phieu_nhap": "Phiếu nhập kho, ghi nhận một lần nhập hàng từ nhà cung cấp.",
 "chi_tiet_phieu_nhap": "Chi tiết từng mặt hàng trong một phiếu nhập kho.",
 "gio_hang": "Giỏ hàng của khách (đã đăng nhập hoặc khách vãng lai theo phiên).",
 "chi_tiet_gio_hang": "Các sản phẩm đang có trong giỏ hàng.",
 "ma_giam_gia": "Mã khuyến mại/giảm giá áp dụng khi thanh toán.",
 "don_hang": "Thông tin chung của đơn hàng do khách đặt.",
 "chi_tiet_don_hang": "Chi tiết từng mặt hàng trong đơn hàng, lưu giá tại thời điểm đặt.",
 "lich_su_trang_thai_don_hang": "Lịch sử thay đổi trạng thái của đơn hàng (audit trail).",
 "danh_gia": "Đánh giá và xếp hạng sao của khách hàng cho sản phẩm đã mua.",
 "danh_muc_bai_viet": "Danh mục phân loại bài viết giới thiệu (thương hiệu, kiến thức, tin tức).",
 "bai_viet": "Bài viết giới thiệu thương hiệu, kiến thức về trà và tin tức khuyến mại.",
 "lien_he": "Ý kiến/góp ý của khách hàng gửi qua biểu mẫu liên hệ.",
 "nhat_ky_he_thong": "Nhật ký thao tác của người dùng trên hệ thống (phục vụ truy vết).",
 "anh_giao_dien": "Ảnh giao diện ở các vị trí cố định (ảnh bìa trang chủ, bản đồ showroom, ảnh trang đăng nhập/đăng ký) để quản trị viên thay mà không cần sửa mã nguồn.",
}

def q(sql):
    out = subprocess.run(
        ["docker", "exec", "-i", "olong_test", "mysql", "-uroot", "-proot",
         "--default-character-set=utf8mb4", "-N", "-B", "tra_olong_db", "-e", sql],
        capture_output=True, text=True)
    return [l.split("\t") for l in out.stdout.strip().split("\n") if l]

result = {}
for t in ORDER:
    cols = q("""SELECT COLUMN_NAME, COLUMN_TYPE, IS_NULLABLE, COLUMN_KEY,
                       COLUMN_DEFAULT, EXTRA, COLUMN_COMMENT
                FROM information_schema.COLUMNS
                WHERE TABLE_SCHEMA='tra_olong_db' AND TABLE_NAME='%s'
                ORDER BY ORDINAL_POSITION""" % t)
    rows = []
    for c in cols:
        name, typ, nullable, key, default, extra, comment = (c + [""]*7)[:7]
        if key == "MUL":
            key = "IDX"
        rows.append({
            "ten": name, "kieu": typ,
            "null": "Có" if nullable == "YES" else "Không",
            "khoa": {"PRI": "PK", "UNI": "UQ"}.get(key, ""),
            "mac_dinh": "" if default == "NULL" or default is None else default,
            "ghi_chu": comment,
            "extra": extra,
        })
    # khoá ngoại
    fks = q("""SELECT COLUMN_NAME, REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME
               FROM information_schema.KEY_COLUMN_USAGE
               WHERE TABLE_SCHEMA='tra_olong_db' AND TABLE_NAME='%s'
                 AND REFERENCED_TABLE_NAME IS NOT NULL""" % t)
    for f in fks:
        for r in rows:
            if r["ten"] == f[0]:
                r["khoa"] = "FK"
                r["ghi_chu"] = ("FK → %s.%s" % (f[1], f[2])) + \
                               (("; " + r["ghi_chu"]) if r["ghi_chu"] else "")
    cmt = q("SELECT TABLE_COMMENT FROM information_schema.TABLES "
            "WHERE TABLE_SCHEMA='tra_olong_db' AND TABLE_NAME='%s'" % t)
    for r in rows:
        if "GENERATED" in (r.get("extra") or "") and "DEFAULT_GENERATED" not in (r.get("extra") or ""):
            r["ghi_chu"] = ("Cột sinh tự động (STORED GENERATED); " + r["ghi_chu"]).strip("; ")
    result[t] = {"mo_ta": MO_TA[t],
                 "comment": cmt[0][0] if cmt else "",
                 "cot": rows}

with open("build/tu_dien_du_lieu.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
print("Đã trích xuất", len(result), "bảng,",
      sum(len(v["cot"]) for v in result.values()), "cột")
