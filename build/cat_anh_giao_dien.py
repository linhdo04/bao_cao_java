# -*- coding: utf-8 -*-
"""Cắt ảnh chụp giao diện cho vừa khổ in.

Ảnh chụp toàn trang có tỉ lệ rất cao (ví dụ 1440x4736), nếu đưa vào báo cáo
ở bề rộng 15 cm thì chiều cao vượt xa một trang A4. Script này cắt phần
đầu của trang - vùng có thanh điều hướng và nội dung chính - sao cho tỉ lệ
rộng/cao không nhỏ hơn 0.78, tức chiều cao tối đa khoảng 19 cm khi in.
Phần chân trang bị cắt bớt thường chỉ là khối dịch vụ lặp lại, không mang
thông tin riêng.
"""
import os
from PIL import Image

NGUON = "figures/giao-dien"
DICH = "figures/giao-dien-in"
TI_LE_TOI_THIEU = 0.80      # rộng/cao

os.makedirs(DICH, exist_ok=True)

def la_dong_trong(im, y, nguong=0.90):
    """True nếu hàng y gần như đồng màu - tức khe hở giữa hai khối."""
    w = im.width
    px = im.load()
    mau_dau = px[0, y]
    giong = 0
    for x in range(0, w, 4):
        c = px[x, y]
        if (abs(c[0] - mau_dau[0]) < 12 and abs(c[1] - mau_dau[1]) < 12
                and abs(c[2] - mau_dau[2]) < 12):
            giong += 1
    return giong / float(len(range(0, w, 4))) >= nguong


def tim_moc_cat(im, cao_mong_muon):
    """Lùi từ cao_mong_muon xuống tìm dòng trống gần nhất để cắt sạch."""
    y = min(cao_mong_muon, im.height - 1)
    for lui in range(0, 900, 2):
        yy = y - lui
        if yy > im.height * 0.55 and la_dong_trong(im, yy):
            return yy
    return cao_mong_muon


for ten in sorted(os.listdir(NGUON)):
    if not ten.endswith(".png"):
        continue
    im = Image.open(os.path.join(NGUON, ten)).convert("RGB")
    w, h = im.size
    cao_toi_da = int(w / TI_LE_TOI_THIEU)
    if h > cao_toi_da:
        moc = tim_moc_cat(im, cao_toi_da)
        im = im.crop((0, 0, w, moc))
        trang_thai = "cắt %d -> %d" % (h, moc)
    else:
        trang_thai = "giữ nguyên"
    im.save(os.path.join(DICH, ten), "PNG", optimize=True)
    print("%-32s %4dx%-5d %s" % (ten, im.width, im.height, trang_thai))
