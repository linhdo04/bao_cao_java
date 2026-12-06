# -*- coding: utf-8 -*-
"""Vẽ biểu đồ tuần tự bằng Pillow (kiểm soát chính xác bố cục)."""
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"

def font(sz, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_PATH, sz)

def sequence(fname, participants, messages, title=None,
             col_w=300, header_h=110, row_h=64, margin=50, fs=20, title_fs=30):
    """participants: list of (key, label_lines)
       messages: list of (from, to, text, dashed)"""
    n = len(participants)
    W = margin * 2 + col_w * (n - 1) + 220
    H = margin * 2 + (60 if title else 0) + header_h + row_h * len(messages) + 80
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f  = font(fs)
    fb = font(fs, True)
    ft = font(title_fs, True)

    y0 = margin + (60 if title else 0)
    if title:
        tw = d.textlength(title, font=ft)
        d.text(((W - tw) / 2, margin - 4), title, font=ft, fill="#1F4E79")

    xs = {}
    for i, (key, label) in enumerate(participants):
        x = margin + 110 + i * col_w
        xs[key] = x
        # hộp tên tác nhân
        w = 210
        h = header_h - 20
        d.rounded_rectangle([x - w/2, y0, x + w/2, y0 + h], radius=12,
                            fill="#DCEAF7", outline="#1F4E79", width=2)
        lines = label.split("\n")
        total = len(lines) * (fs + 6)
        ty = y0 + (h - total) / 2
        for ln in lines:
            lw = d.textlength(ln, font=fb)
            d.text((x - lw/2, ty), ln, font=fb, fill="#12324F")
            ty += fs + 6
        # lifeline
        d.line([x, y0 + h, x, H - margin - 20], fill="#9AA7B4", width=2)

    y = y0 + header_h + 26
    for (a, b, text, dashed) in messages:
        x1, x2 = xs[a], xs[b]
        # mũi tên
        if x1 == x2:
            d.line([x1, y, x1 + 40, y], fill="#333", width=2)
        else:
            d.line([x1, y, x2, y], fill="#333", width=2)
            # đầu mũi tên
            s = 1 if x2 > x1 else -1
            d.polygon([(x2, y), (x2 - 14*s, y - 7), (x2 - 14*s, y + 7)], fill="#333")
        # nhãn
        if x1 != x2:
            mid = (x1 + x2) / 2
            tw = d.textlength(text, font=f)
            d.text((mid - tw/2, y - fs - 10), text, font=f, fill="#111111")
        else:
            d.text((x1 + 48, y - fs/2 - 2), text, font=f, fill="#111111")
        y += row_h

    img.save(fname)
    print("OK", fname, img.size)

# ---------------------------------------------------------------- Hình 3.4
sequence(
    "figures/hinh_3_4_tuan_tu_dat_hang.png",
    [("kh", "Khách hàng"), ("dh", "DonHang\nController"),
     ("sv", "DonHang\nService"), ("kho", "TonKho\nService"),
     ("gg", "MaGiamGia\nService"), ("rp", "DonHang\nRepository"),
     ("db", "MySQL\ntra_olong_db")],
    [("kh", "dh", "1. POST /dat-hang (giỏ hàng, địa chỉ)", False),
     ("dh", "sv", "2. taoDonHang(gioHang, diaChi)", False),
     ("sv", "kho", "3. kiemTraTonKho(bienThe, soLuong)", False),
     ("kho", "rp", "4. truy vấn số lượng tồn", False),
     ("rp", "kho", "5. soLuongTon", True),
     ("kho", "sv", "6. kết quả (đủ / thiếu hàng)", True),
     ("sv", "gg", "7. tinhGiamGia(ma, tongTienHang)", False),
     ("gg", "sv", "8. tienGiamGia", True),
     ("sv", "rp", "9. save(donHang)", False),
     ("rp", "db", "10. INSERT don_hang + chi_tiet_don_hang", False),
     ("db", "rp", "11. khoá ngoại hợp lệ", True),
     ("rp", "sv", "12. DonHang (đã lưu)", True),
     ("sv", "dh", "13. DonHang", True),
     ("dh", "kh", "14. redirect /dat-hang-thanh-cong", True)],
    col_w=272, fs=19, title_fs=28)

# ---------------------------------------------------------------- Hình 4.1
sequence(
    "figures/hinh_4_1_tuan_tu_dang_nhap.png",
    [("kh", "Khách hàng"), ("ct", "Auth\nController"),
     ("sv", "NguoiDung\nService"), ("rp", "NguoiDung\nRepository"),
     ("db", "MySQL")],
    [("kh", "ct", "1. POST /dang-nhap (email, mật khẩu)", False),
     ("ct", "sv", "2. xacThuc(email, matKhau)", False),
     ("sv", "rp", "3. findByEmail(email)", False),
     ("rp", "db", "4. SELECT * FROM nguoi_dung WHERE email = ?", False),
     ("db", "rp", "5. bản ghi người dùng", True),
     ("rp", "sv", "6. Optional<NguoiDung>", True),
     ("sv", "sv", "7. BCrypt.matches(matKhau, hash)", False),
     ("sv", "ct", "8. UserPrincipal (hoặc lỗi xác thực)", True),
     ("ct", "kh", "9. redirect trang chủ + session", True)],
    col_w=300, fs=19, title_fs=28)
