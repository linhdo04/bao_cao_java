# -*- coding: utf-8 -*-
"""Sinh ảnh sản phẩm, logo thương hiệu và ảnh đại diện bằng Pillow.

Dùng tông màu trà (xanh rêu, nâu gỗ, vàng cát) và vẽ bằng hình học để bộ ảnh
trông đồng bộ với giao diện. Không cần ảnh chụp thật mà vẫn đủ để kiểm thử
bố cục lưới sản phẩm.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
OUT_P = "src/main/resources/static/images/products"
OUT_B = "src/main/resources/static/images/brands"
OUT_A = "src/main/resources/static/images/avatars"
OUT_G = "src/main/resources/static/images/blog"
OUT_M = "src/main/resources/static/images/misc"

PALETTES = [
    ((24, 62, 44), (75, 122, 78), (212, 196, 148)),   # xanh rêu
    ((58, 42, 28), (122, 96, 60), (226, 208, 168)),   # nâu gỗ
    ((34, 52, 60), (86, 122, 128), (206, 220, 214)),  # xanh mòng
    ((70, 30, 30), (140, 78, 62), (232, 206, 176)),   # đỏ trà
    ((40, 46, 24), (108, 122, 62), (222, 226, 178)),  # ô liu
]

PRODUCTS = [
    ("ol-001", "Trà Ô Long Nguyên Bản", "Túi Lọc 20 Gói", "OL-001"),
    ("ol-002", "Trà Ô Long Nguyên Bản", "Lá Rời 200g", "OL-002"),
    ("ol-003", "Trà Ô Long Cao Sơn", "Túi Lọc 25 Gói", "OL-003"),
    ("ol-004", "Trà Ô Long Cao Sơn", "Lá Rời 100g", "OL-004"),
    ("ol-005", "Trà Ô Long Thượng Hạng", "Lá Rời 50g", "OL-005"),
    ("ol-006", "Trà Ô Long Ướp Hương Sen", "Hộp 20 Gói", "OL-006"),
    ("ol-007", "Trà Ô Long Ướp Hương Nhài", "Hộp 20 Gói", "OL-007"),
    ("ol-008", "Trà Ô Long Sữa", "Hộp 15 Gói", "OL-008"),
    ("ol-009", "Trà Ô Long Quà Tặng", "Hộp Quà Cao Cấp", "OL-009"),
    ("ol-010", "Trà Ô Long Thảo Mộc", "Hộp 20 Gói", "OL-010"),
]


def font(size):
    return ImageFont.truetype(FONT_BOLD, size)


def nen_gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img


def ve_la(d, cx, cy, r, goc, mau, do_dam=1):
    """Vẽ một chiếc lá trà bằng hai cung đối xứng."""
    pts_r, pts_l = [], []
    for i in range(21):
        t = i / 20
        w = r * math.sin(math.pi * t) * 0.42
        x = cx - r * 0.5 + r * t
        y = cy
        pts_r.append((x, y - w))
        pts_l.append((x, y + w))
    poly = pts_r + pts_l[::-1]
    quay = []
    for x, y in poly:
        dx, dy = x - cx, y - cy
        quay.append((cx + dx * math.cos(goc) - dy * math.sin(goc),
                     cy + dx * math.sin(goc) + dy * math.cos(goc)))
    d.polygon(quay, fill=mau)
    # gân lá
    d.line([(cx - r * 0.45 * math.cos(goc), cy - r * 0.45 * math.sin(goc)),
            (cx + r * 0.45 * math.cos(goc), cy + r * 0.45 * math.sin(goc))],
           fill=tuple(min(255, c + 30) for c in mau), width=max(1, int(r * 0.02)))


def tao_anh_san_pham(ma, dong1, dong2, sku, idx, bien_the=1):
    """Ảnh vuông 900x900: nền chuyển sắc, lá trà, hộp sản phẩm, nhãn chữ."""
    W = H = 900
    dam, vua, nhat = PALETTES[idx % len(PALETTES)]
    if bien_the == 2:      # ảnh thứ hai: đổi sắc độ cho khác biệt
        dam = tuple(max(0, c - 14) for c in dam)
        vua = tuple(min(255, c + 16) for c in vua)

    img = nen_gradient(W, H, dam, vua)
    d = ImageDraw.Draw(img, "RGBA")

    # vòng sáng phía sau
    for r in range(360, 40, -12):
        alpha = int(4 + (360 - r) * 0.05)
        d.ellipse([W // 2 - r, H // 2 - r - 40, W // 2 + r, H // 2 + r - 40],
                  fill=(255, 255, 255, alpha))

    random.seed(hash(sku) % 10000 + bien_the)
    # lá trà trang trí
    for _ in range(9):
        cx = random.randint(60, W - 60)
        cy = random.randint(40, 690)
        if 200 < cx < 700 and 150 < cy < 760:
            continue
        ve_la(d, cx, cy, random.randint(70, 150), random.uniform(0, math.pi),
              nhat, 1)

    # hộp sản phẩm
    hx0, hy0, hx1, hy1 = 275, 250, 625, 690
    d.rounded_rectangle([hx0 + 14, hy0 + 18, hx1 + 14, hy1 + 18], radius=18,
                        fill=(0, 0, 0, 70))
    d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=18, fill=nhat,
                        outline=(255, 255, 255, 120), width=3)
    # dải màu trên hộp
    d.rectangle([hx0, hy0 + 34, hx1, hy0 + 116], fill=dam)
    d.rectangle([hx0, hy1 - 122, hx1, hy1 - 46], fill=dam)

    # nhãn
    f_nho = font(26)
    f_vua = font(40)
    f_to = font(52)
    d.text((W // 2, hy0 + 75), "TRÀ OLONG", font=f_vua, fill=nhat, anchor="mm")
    d.text((W // 2, hy0 + 190), dong1, font=f_nho, fill=dam, anchor="mm")
    d.text((W // 2, hy0 + 236), dong2, font=f_nho, fill=dam, anchor="mm")
    d.text((W // 2, hy1 - 84), sku, font=f_nho, fill=nhat, anchor="mm")

    # dòng chữ dưới cùng
    d.text((W // 2, 800), dong1.upper(), font=f_to if len(dong1) < 22 else f_vua,
           fill=nhat, anchor="mm")
    d.text((W // 2, 852), dong2, font=f_nho, fill=tuple(min(255, c + 40) for c in nhat),
           anchor="mm")

    return img


def tao_logo_thuong_hieu(ten, phu, idx):
    """Logo tròn 400x400 cho ba thương hiệu con."""
    W = H = 400
    dam, vua, nhat = PALETTES[idx % len(PALETTES)]
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.ellipse([8, 8, W - 8, H - 8], fill=dam)
    d.ellipse([26, 26, W - 26, H - 26], outline=nhat, width=3)
    ve_la(d, W // 2, 150, 150, -0.3, nhat)
    ve_la(d, W // 2 + 22, 132, 96, 0.6, vua)
    d.text((W // 2, 285), ten, font=font(34), fill=nhat, anchor="mm")
    d.text((W // 2, 328), phu, font=font(22), fill=vua, anchor="mm")
    return img


def tao_avatar(ten, idx):
    """Ảnh đại diện: nền màu, chữ cái đầu của họ tên."""
    W = H = 320
    dam, vua, _ = PALETTES[idx % len(PALETTES)]
    img = Image.new("RGB", (W, H), vua)
    d = ImageDraw.Draw(img, "RGBA")
    for r in range(220, 10, -14):
        d.ellipse([W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r],
                  fill=(255, 255, 255, 5 + int((220 - r) * 0.08)))
    chu = "".join(w[0] for w in ten.split()[-2:]).upper()
    d.text((W // 2, H // 2), chu, font=font(128), fill=(255, 255, 255), anchor="mm")
    return img


def tao_anh_bai_viet(slug, idx):
    """Ảnh bìa bài viết 1200x675 với hoạ tiết lá trà."""
    W, H = 1200, 675
    dam, vua, nhat = PALETTES[idx % len(PALETTES)]
    img = nen_gradient(W, H, dam, vua)
    d = ImageDraw.Draw(img, "RGBA")
    random.seed(idx * 97 + 13)
    for _ in range(26):
        ve_la(d, random.randint(0, W), random.randint(0, H),
              random.randint(60, 190), random.uniform(0, math.pi),
              (nhat[0], nhat[1], nhat[2], 46), 1)
    d.rectangle([0, H - 210, W, H], fill=(0, 0, 0, 60))
    return img


def main():
    os.makedirs(OUT_P, exist_ok=True)
    os.makedirs(OUT_B, exist_ok=True)
    os.makedirs(OUT_A, exist_ok=True)
    os.makedirs(OUT_G, exist_ok=True)

    so_anh = 0
    for idx, (slug, dong1, dong2, sku) in enumerate(PRODUCTS):
        for bien_the, hau_to in ((1, "1"), (2, "2")):
            img = tao_anh_san_pham(slug, dong1, dong2, sku, idx, bien_the)
            img.save(os.path.join(OUT_P, "%s-%s.jpg" % (slug, hau_to)),
                     quality=88, optimize=True)
            so_anh += 1
        if idx in (0, 1, 2, 3, 4):   # năm sản phẩm chủ lực có thêm ảnh thứ ba
            img = tao_anh_san_pham(slug, dong1, dong2, sku, idx + 2, 1)
            img.save(os.path.join(OUT_P, "%s-3.jpg" % slug), quality=88, optimize=True)
            so_anh += 1

    for idx, (slug, ten, phu) in enumerate([
            ("nguyen-ban", "NGUYÊN BẢN", "Truyền thống"),
            ("cao-son", "CAO SƠN", "Vùng cao"),
            ("thuong-hang", "THƯỢNG HẠNG", "Cao cấp")]):
        tao_logo_thuong_hieu(ten, phu, idx).save(
            os.path.join(OUT_B, "%s.png" % slug), optimize=True)

    for idx, (fname, ten) in enumerate([
            ("admin", "Nguyễn Minh Quân"), ("nv01", "Trần Thị Hồng"),
            ("nv02", "Lê Văn Thành"), ("kh01", "Phạm Thu Hà"),
            ("kh02", "Vũ Đức Long")]):
        tao_avatar(ten, idx).save(os.path.join(OUT_A, "%s.jpg" % fname),
                                  quality=90, optimize=True)

    for idx, slug in enumerate(["gioi-thieu-tra-olong", "cach-pha-tra-olong",
                                "loi-ich-tra-olong", "bao-quan-tra-dung-cach",
                                "tra-olong-cao-son", "qua-tet-tra-olong",
                                "tra-olong-va-suc-khoe", "nghe-nhan-tra"]):
        tao_anh_bai_viet(slug, idx).save(os.path.join(OUT_G, "%s.jpg" % slug),
                                         quality=85, optimize=True)

    print("Đã sinh %d ảnh sản phẩm, 3 logo, 5 ảnh đại diện, 8 ảnh bài viết" % so_anh)


def tao_ban_do(w=980, h=560):
    """Ảnh bản đồ minh hoạ (đường phố cách điệu + ghim vị trí) cho trang liên hệ."""
    img = Image.new("RGB", (w, h), (238, 240, 232))
    d = ImageDraw.Draw(img)
    # nền công viên / hồ
    d.ellipse((w - 300, h - 250, w - 60, h - 40), fill=(206, 222, 202))
    d.rectangle((60, 60, 260, 190), fill=(226, 230, 218))
    # lưới đường lớn
    for x in range(0, w, 118):
        d.line((x, 0, x + 40, h), fill=(255, 255, 255), width=13)
    for y in range(0, h, 96):
        d.line((0, y, w, y - 26), fill=(255, 255, 255), width=11)
    # đường vành đai nổi bật
    d.line((-20, int(h * .68), w + 20, int(h * .30)), fill=(246, 236, 208), width=22)
    # đường phố mảnh
    for x in range(30, w, 74):
        d.line((x, 0, x + 18, h), fill=(228, 231, 222), width=3)
    for y in range(24, h, 52):
        d.line((0, y, w, y - 14), fill=(228, 231, 222), width=3)
    # khối nhà
    rnd = random.Random(77)
    for _ in range(90):
        x = rnd.randint(10, w - 46); y = rnd.randint(10, h - 34)
        if 330 < x < 690 and 180 < y < 380:
            continue
        d.rectangle((x, y, x + rnd.randint(14, 34), y + rnd.randint(10, 24)),
                    fill=(216, 219, 210))
    # ghim vị trí
    cx, cy = w // 2, h // 2
    d.ellipse((cx - 96, cy - 96, cx + 96, cy + 96), fill=(232, 238, 228))
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=(214, 226, 208))
    d.ellipse((cx - 15, cy - 58, cx + 15, cy - 28), fill=(164, 53, 43))
    d.polygon([(cx - 15, cy - 36), (cx + 15, cy - 36), (cx, cy - 6)], fill=(164, 53, 43))
    d.ellipse((cx - 7, cy - 50, cx + 7, cy - 36), fill=(250, 247, 239))
    # nhãn
    f = font(22)
    f2 = font(17)
    nhan = "128 Hoàng Diệu, Ba Đình, Hà Nội"
    rong = d.textlength(nhan, font=f)
    d.rounded_rectangle((cx - rong / 2 - 18, cy + 74, cx + rong / 2 + 18, cy + 122),
                        radius=10, fill=(255, 255, 255), outline=(223, 227, 216))
    d.text((cx - rong / 2, cy + 84), nhan, font=f, fill=(35, 41, 31))
    d.text((cx - 74, cy + 104), "Trà Olong — showroom", font=f2, fill=(92, 102, 87))
    return img


if __name__ == "__main__":
    os.makedirs(OUT_M, exist_ok=True)
    tao_ban_do().save(os.path.join(OUT_M, "ban-do.png"), quality=90, optimize=True)
    print("Đã sinh ảnh bản đồ minh hoạ")
