"""Chụp ảnh giao diện website Trà Olong bằng Playwright (Chromium headless)."""
import os, sys, json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8080"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "giao-dien")
os.makedirs(OUT, exist_ok=True)

TRANG = [
    ("01-trang-chu", "/", None, 2400),
    ("02-danh-sach-san-pham", "/san-pham", None, 2000),
    ("03-chi-tiet-san-pham", "/san-pham/tra-olong-cao-son-la-roi-100g", None, 2200),
    ("04-gio-hang", "/gio-hang", None, 1200),
    ("05-thanh-toan", "/thanh-toan", None, 1500),
    ("06-bai-viet", "/bai-viet", None, 1600),
    ("07-chi-tiet-bai-viet", "/bai-viet/cach-pha-tra-olong-dung-chuan-tai-nha", None, 2000),
    ("08-gioi-thieu", "/gioi-thieu", None, 2400),
    ("09-lien-he", "/lien-he", None, 1500),
    ("10-tra-cuu-don", "/tra-cuu-don?ma=OL20261205679", None, 1600),
    ("11-dang-nhap", "/dang-nhap", None, 900),
    ("12-dang-ky", "/dang-ky", None, 1000),
]

QUAN_TRI = [
    ("13-quan-tri-tong-quan", "/quan-tri", 2400),
    ("14-quan-tri-don-hang", "/quan-tri/don-hang", 1400),
    ("15-quan-tri-chi-tiet-don", "/quan-tri/don-hang/11", 1600),
    ("16-quan-tri-san-pham", "/quan-tri/san-pham", 1400),
    ("17-quan-tri-sua-san-pham", "/quan-tri/san-pham/4", 1400),
    ("18-quan-tri-danh-gia", "/quan-tri/danh-gia", 1400),
    ("19-quan-tri-lien-he", "/quan-tri/lien-he", 1200),
    ("20-quan-tri-nguoi-dung", "/quan-tri/nguoi-dung", 1300),
    ("21-quan-tri-bai-viet", "/quan-tri/bai-viet", 1300),
    ("22-quan-tri-hinh-anh", "/quan-tri/hinh-anh?nhom=giao-dien", 2200),
    ("23-quan-tri-tao-san-pham", "/quan-tri/san-pham/tao-moi", 2400),
    ("24-quan-tri-tao-bai-viet", "/quan-tri/bai-viet/tao-moi", 1700),
]


def chup(page, ten, cao):
    page.wait_for_timeout(700)
    duong = os.path.join(OUT, ten + ".png")
    page.set_viewport_size({"width": 1440, "height": min(cao, 2600)})
    page.wait_for_timeout(400)
    page.screenshot(path=duong, full_page=True)
    print("  ->", ten + ".png", os.path.getsize(duong) // 1024, "KB")


def main():
    with sync_playwright() as p:
        trinh = p.chromium.launch()
        ctx = trinh.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        page = ctx.new_page()

        # --- khách: đăng nhập longvu để có dữ liệu giỏ + đơn ---
        page.goto(BASE + "/dang-nhap", wait_until="networkidle")
        page.fill('#email', "longvu@gmail.com")
        page.fill('#matKhau', "Olong@2025")
        page.locator('#matKhau').press("Enter")
        page.wait_for_load_state("networkidle")

        # thêm 2 sản phẩm vào giỏ để ảnh giỏ hàng có nội dung
        for slug, sl in [("tra-olong-cao-son-la-roi-100g", "2"),
                         ("tra-olong-thuong-hang-la-roi-50g", "1")]:
            page.goto(BASE + "/san-pham/" + slug, wait_until="networkidle")
            nut = page.query_selector('form[action="/gio-hang/them"] button[type="submit"]')
            if nut:
                o = page.query_selector('form[action="/gio-hang/them"] input[name="soLuong"]')
                if o:
                    page.fill('form[action="/gio-hang/them"] input[name="soLuong"]', sl)
                page.click('form[action="/gio-hang/them"] button[type="submit"]')
                page.wait_for_load_state("networkidle")

        print("KHÁCH:")
        for ten, duong, _, cao in TRANG:
            page.set_viewport_size({"width": 1440, "height": 900})
            page.goto(BASE + duong, wait_until="networkidle")
            chup(page, ten, cao)

        # --- quản trị ---
        page.goto(BASE + "/dang-xuat", wait_until="networkidle")
        ctx2 = trinh.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=2)
        p2 = ctx2.new_page()
        p2.goto(BASE + "/dang-nhap", wait_until="networkidle")
        p2.fill('#email', "admin@olongtra.vn")
        p2.fill('#matKhau', "Olong@2025")
        p2.locator('#matKhau').press("Enter")
        p2.wait_for_load_state("networkidle")

        print("QUẢN TRỊ:")
        for ten, duong, cao in QUAN_TRI:
            p2.set_viewport_size({"width": 1600, "height": 900})
            p2.goto(BASE + duong, wait_until="networkidle")
            chup(p2, ten, cao)

        trinh.close()


if __name__ == "__main__":
    main()
