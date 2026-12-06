# -*- coding: utf-8 -*-
"""Sinh các sơ đồ cho báo cáo bằng Graphviz (hỗ trợ tiếng Việt có dấu)."""
import os, subprocess

FONT = "Arial Unicode MS"
OUT = "figures"
os.makedirs(OUT, exist_ok=True)

def render(name, src, dpi=200):
    dot = os.path.join(OUT, name + ".dot")
    png = os.path.join(OUT, name + ".png")
    with open(dot, "w", encoding="utf-8") as f:
        f.write(src)
    subprocess.run(["dot", "-Tpng", "-Gdpi=%d" % dpi, dot, "-o", png], check=True)
    print("OK", png, os.path.getsize(png), "bytes")

# =====================================================================
# Hình: Sơ đồ use case tổng quát
# =====================================================================
USECASE = """
digraph usecase {
  graph [rankdir=LR, fontname="%s", fontsize=18, bgcolor="white",
         nodesep=0.35, ranksep=0.9, pad=0.3];
  node  [fontname="%s", fontsize=15];
  edge  [fontname="%s", fontsize=13, color="#555555"];

  // Actors
  node [shape=none, fontsize=16, width=1.1];
  KH  [label=<<TABLE BORDER="0" CELLPADDING="2">
        <TR><TD><FONT POINT-SIZE="40">&#128100;</FONT></TD></TR>
        <TR><TD><B>Khách hàng</B></TD></TR></TABLE>>];
  NV  [label=<<TABLE BORDER="0" CELLPADDING="2">
        <TR><TD><FONT POINT-SIZE="40">&#128100;</FONT></TD></TR>
        <TR><TD><B>Nhân viên</B></TD></TR></TABLE>>];
  QT  [label=<<TABLE BORDER="0" CELLPADDING="2">
        <TR><TD><FONT POINT-SIZE="40">&#128100;</FONT></TD></TR>
        <TR><TD><B>Quản trị viên</B></TD></TR></TABLE>>];

  // System boundary
  subgraph cluster_sys {
    label=<<B>Hệ thống website Trà Olong</B>>;
    fontsize=17; color="#2E5E3A"; style="rounded"; penwidth=2; bgcolor="#F7FBF7";
    node [shape=ellipse, style="filled", fillcolor="#E8F4E9", color="#2E5E3A",
          fontsize=14, width=2.4, height=0.62];

    uc1 [label="Xem giới thiệu\\nthương hiệu"];
    uc2 [label="Tìm kiếm &\\nlọc sản phẩm"];
    uc3 [label="Xem chi tiết\\nsản phẩm"];
    uc4 [label="Quản lý\\ngiỏ hàng"];
    uc5 [label="Đặt hàng\\n& thanh toán"];
    uc6 [label="Đánh giá\\nsản phẩm"];
    uc7 [label="Quản lý\\ntài khoản"];
    uc8 [label="Quản lý\\nđơn hàng"];
    uc9 [label="Quản lý sản phẩm\\n& danh mục"];
    uc10 [label="Nhập kho\\n& tồn kho"];
    uc11 [label="Quản lý\\nbài viết"];
    uc12 [label="Thống kê\\nbáo cáo"];
    uc13 [label="Quản lý\\nngười dùng"];
  }

  KH -> uc1; KH -> uc2; KH -> uc3; KH -> uc4;
  KH -> uc5; KH -> uc6; KH -> uc7;
  NV -> uc8; NV -> uc9; NV -> uc10; NV -> uc11;
  QT -> uc9; QT -> uc12; QT -> uc13; QT -> uc8;

  { rank=same; KH; NV; QT; }
}
""" % (FONT, FONT, FONT)
render("hinh_3_1_usecase", USECASE, 190)

# =====================================================================
# Hình: Kiến trúc 3 lớp (Three-tier) + MVC
# =====================================================================
ARCH = """
digraph arch {
  graph [rankdir=TB, fontname="%s", fontsize=16, bgcolor="white",
         nodesep=0.5, ranksep=0.55, pad=0.3, compound=true];
  node  [fontname="%s", fontsize=14];
  edge  [fontname="%s", fontsize=12, color="#444444", penwidth=1.6, arrowsize=0.8];

  node [shape=box, style="rounded,filled", width=3.0, height=0.85, penwidth=1.6];

  subgraph cluster_pres {
    label=<<B>TẦNG TRÌNH DIỄN (Presentation Layer)</B>>;
    fontsize=14; color="#1F4E79"; style="rounded,dashed"; penwidth=1.8; bgcolor="#EDF4FB";
    browser [label="Trình duyệt\\n(HTML5 · CSS3 · JavaScript)", fillcolor="#D6E8F7", color="#1F4E79"];
    view    [label="View — Thymeleaf Template Engine\\n(hiển thị dữ liệu, không chứa logic nghiệp vụ)", fillcolor="#D6E8F7", color="#1F4E79"];
  }

  subgraph cluster_biz {
    label=<<B>TẦNG NGHIỆP VỤ (Business / Service Layer)</B>>;
    fontsize=14; color="#7B3F00"; style="rounded,dashed"; penwidth=1.8; bgcolor="#FDF4E8";
    ctrl [label="Controller — Spring MVC @Controller / @RestController\\ntiếp nhận HTTP request, điều phối xử lý", fillcolor="#FBE3C4", color="#7B3F00"];
    svc  [label="Service — @Service\\nlogic nghiệp vụ: giỏ hàng, đơn hàng, tồn kho, khuyến mại", fillcolor="#FBE3C4", color="#7B3F00"];
    repo [label="Repository — Spring Data JPA\\ntruy vấn & thao tác dữ liệu", fillcolor="#FBE3C4", color="#7B3F00"];
  }

  subgraph cluster_data {
    label=<<B>TẦNG DỮ LIỆU (Data Layer)</B>>;
    fontsize=14; color="#3B5323"; style="rounded,dashed"; penwidth=1.8; bgcolor="#F2F7EC";
    ent  [label="Entity / Model — JPA @Entity\\nánh xạ bảng CSDL thành đối tượng Java", fillcolor="#DCEBC8", color="#3B5323"];
    db   [label="Hệ quản trị CSDL MySQL 8.0\\nCSDL: tra_olong_db (23 bảng, InnoDB, utf8mb4)", fillcolor="#DCEBC8", color="#3B5323", shape=cylinder, height=1.2];
  }

  browser -> view  [label="HTTP request / response"];
  view    -> ctrl  [label="gọi endpoint"];
  ctrl    -> svc   [label="ủy thác nghiệp vụ"];
  svc     -> repo  [label="gọi truy vấn"];
  repo    -> ent   [label="ánh xạ ORM (Hibernate)"];
  ent     -> db    [label="JDBC / câu lệnh SQL"];

  { rank=same; browser; view; }
  { rank=same; ctrl; svc; repo; }
}
""" % (FONT, FONT, FONT)
render("hinh_2_1_kien_truc", ARCH, 175)

# =====================================================================
# Hình: Sơ đồ mô hình quan hệ (Relational Schema)
# =====================================================================
SCHEMA = """
digraph schema {
  graph [rankdir=LR, fontname="%s", fontsize=13, bgcolor="white",
         nodesep=0.30, ranksep=1.05, pad=0.25, splines=ortho];
  node  [shape=none, fontname="%s", fontsize=11, margin=0];
  edge  [color="#666666", arrowhead=crow, arrowsize=0.9, penwidth=1.3,
         fontname="%s", fontsize=10];

  // ---------- helper: bảng ----------
  // PK: gạch chân + khoá; FK: in nghiêng

  vai_tro [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>vai_tro</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ma_vai_tro</TD><TD ALIGN="LEFT">VARCHAR(20) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">ten_vai_tro</TD><TD ALIGN="LEFT">VARCHAR(50)</TD></TR>
  </TABLE>>];

  nguoi_dung [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>nguoi_dung</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ho_ten</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
    <TR><TD ALIGN="LEFT">email</TD><TD ALIGN="LEFT">VARCHAR(150) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">mat_khau</TD><TD ALIGN="LEFT">VARCHAR(255)</TD></TR>
    <TR><TD ALIGN="LEFT">so_dien_thoai</TD><TD ALIGN="LEFT">VARCHAR(15)</TD></TR>
    <TR><TD ALIGN="LEFT"><I>vai_tro_id</I></TD><TD ALIGN="LEFT">INT FK</TD></TR>
    <TR><TD ALIGN="LEFT">trang_thai</TD><TD ALIGN="LEFT">ENUM</TD></TR>
  </TABLE>>];

  dia_chi [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>dia_chi_giao_hang</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nguoi_dung_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">ten_nguoi_nhan</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
    <TR><TD ALIGN="LEFT">dia_chi_chi_tiet</TD><TD ALIGN="LEFT">VARCHAR(255)</TD></TR>
    <TR><TD ALIGN="LEFT">la_mac_dinh</TD><TD ALIGN="LEFT">TINYINT</TD></TR>
  </TABLE>>];

  thuong_hieu [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>thuong_hieu</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ten_thuong_hieu</TD><TD ALIGN="LEFT">VARCHAR(100) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">slug</TD><TD ALIGN="LEFT">VARCHAR(120) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">xuat_xu</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
  </TABLE>>];

  danh_muc [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>danh_muc</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>danh_muc_cha_id</I></TD><TD ALIGN="LEFT">INT FK (self)</TD></TR>
    <TR><TD ALIGN="LEFT">ten_danh_muc</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
    <TR><TD ALIGN="LEFT">slug</TD><TD ALIGN="LEFT">VARCHAR(120) UQ</TD></TR>
  </TABLE>>];

  san_pham [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>san_pham</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ma_san_pham</TD><TD ALIGN="LEFT">VARCHAR(20) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">ten_san_pham</TD><TD ALIGN="LEFT">VARCHAR(200)</TD></TR>
    <TR><TD ALIGN="LEFT"><I>danh_muc_id</I></TD><TD ALIGN="LEFT">INT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>thuong_hieu_id</I></TD><TD ALIGN="LEFT">INT FK</TD></TR>
    <TR><TD ALIGN="LEFT">gia_niem_yet</TD><TD ALIGN="LEFT">DECIMAL(12,0)</TD></TR>
    <TR><TD ALIGN="LEFT">diem_danh_gia</TD><TD ALIGN="LEFT">DECIMAL(3,2)</TD></TR>
    <TR><TD ALIGN="LEFT">trang_thai</TD><TD ALIGN="LEFT">ENUM</TD></TR>
  </TABLE>>];

  hinh_anh [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>hinh_anh_san_pham</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>san_pham_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">duong_dan</TD><TD ALIGN="LEFT">VARCHAR(255)</TD></TR>
    <TR><TD ALIGN="LEFT">la_anh_chinh</TD><TD ALIGN="LEFT">TINYINT</TD></TR>
  </TABLE>>];

  bien_the [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>bien_the_san_pham</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>san_pham_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">ma_sku</TD><TD ALIGN="LEFT">VARCHAR(30) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">ten_bien_the</TD><TD ALIGN="LEFT">VARCHAR(150)</TD></TR>
    <TR><TD ALIGN="LEFT">gia_ban</TD><TD ALIGN="LEFT">DECIMAL(12,0)</TD></TR>
    <TR><TD ALIGN="LEFT">so_luong_ton</TD><TD ALIGN="LEFT">INT</TD></TR>
  </TABLE>>];

  ncc [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>nha_cung_cap</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ten_nha_cung_cap</TD><TD ALIGN="LEFT">VARCHAR(200)</TD></TR>
    <TR><TD ALIGN="LEFT">ma_so_thue</TD><TD ALIGN="LEFT">VARCHAR(20) UQ</TD></TR>
  </TABLE>>];

  phieu_nhap [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>phieu_nhap</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ma_phieu</TD><TD ALIGN="LEFT">VARCHAR(20) UQ</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nha_cung_cap_id</I></TD><TD ALIGN="LEFT">INT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nguoi_dung_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">tong_tien</TD><TD ALIGN="LEFT">DECIMAL(14,0)</TD></TR>
  </TABLE>>];

  ctpn [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>chi_tiet_phieu_nhap</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>phieu_nhap_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>bien_the_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">so_luong</TD><TD ALIGN="LEFT">INT</TD></TR>
    <TR><TD ALIGN="LEFT">don_gia</TD><TD ALIGN="LEFT">DECIMAL(12,0)</TD></TR>
  </TABLE>>];

  gio_hang [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>gio_hang</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nguoi_dung_id</I></TD><TD ALIGN="LEFT">BIGINT FK UQ</TD></TR>
    <TR><TD ALIGN="LEFT">ma_phien</TD><TD ALIGN="LEFT">VARCHAR(64) UQ</TD></TR>
  </TABLE>>];

  ctgh [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>chi_tiet_gio_hang</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>gio_hang_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>bien_the_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">so_luong</TD><TD ALIGN="LEFT">INT</TD></TR>
  </TABLE>>];

  mgg [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#EAF3EA">
    <TR><TD BGCOLOR="#C9E2CB" COLSPAN="2"><B>ma_giam_gia</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ma</TD><TD ALIGN="LEFT">VARCHAR(30) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">loai_giam</TD><TD ALIGN="LEFT">ENUM</TD></TR>
    <TR><TD ALIGN="LEFT">gia_tri</TD><TD ALIGN="LEFT">DECIMAL(12,0)</TD></TR>
  </TABLE>>];

  don_hang [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#D9E9F5">
    <TR><TD BGCOLOR="#A9CCE3" COLSPAN="2"><B>don_hang</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ma_don_hang</TD><TD ALIGN="LEFT">VARCHAR(20) UQ</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nguoi_dung_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>ma_giam_gia_id</I></TD><TD ALIGN="LEFT">INT FK</TD></TR>
    <TR><TD ALIGN="LEFT">ten_nguoi_nhan</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
    <TR><TD ALIGN="LEFT">tong_tien_hang</TD><TD ALIGN="LEFT">DECIMAL(14,0)</TD></TR>
    <TR><TD ALIGN="LEFT">tong_thanh_toan</TD><TD ALIGN="LEFT">DECIMAL(14,0)</TD></TR>
    <TR><TD ALIGN="LEFT">trang_thai</TD><TD ALIGN="LEFT">ENUM</TD></TR>
    <TR><TD ALIGN="LEFT">ngay_dat</TD><TD ALIGN="LEFT">DATETIME</TD></TR>
  </TABLE>>];

  ctdh [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#D9E9F5">
    <TR><TD BGCOLOR="#A9CCE3" COLSPAN="2"><B>chi_tiet_don_hang</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>don_hang_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>bien_the_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">ten_san_pham</TD><TD ALIGN="LEFT">VARCHAR(200)</TD></TR>
    <TR><TD ALIGN="LEFT">so_luong</TD><TD ALIGN="LEFT">INT</TD></TR>
    <TR><TD ALIGN="LEFT">don_gia</TD><TD ALIGN="LEFT">DECIMAL(12,0)</TD></TR>
  </TABLE>>];

  lich_su [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#D9E9F5">
    <TR><TD BGCOLOR="#A9CCE3" COLSPAN="2"><B>lich_su_trang_thai_don_hang</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>don_hang_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">trang_thai_moi</TD><TD ALIGN="LEFT">VARCHAR(30)</TD></TR>
    <TR><TD ALIGN="LEFT">thoi_gian</TD><TD ALIGN="LEFT">DATETIME</TD></TR>
  </TABLE>>];

  danh_gia [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#F5EDD9">
    <TR><TD BGCOLOR="#E3D1A3" COLSPAN="2"><B>danh_gia</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>san_pham_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nguoi_dung_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>don_hang_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">diem</TD><TD ALIGN="LEFT">TINYINT (1–5)</TD></TR>
  </TABLE>>];

  dm_bv [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#F5EDD9">
    <TR><TD BGCOLOR="#E3D1A3" COLSPAN="2"><B>danh_muc_bai_viet</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ten</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
    <TR><TD ALIGN="LEFT">slug</TD><TD ALIGN="LEFT">VARCHAR(120) UQ</TD></TR>
  </TABLE>>];

  bai_viet [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#F5EDD9">
    <TR><TD BGCOLOR="#E3D1A3" COLSPAN="2"><B>bai_viet</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT">tieu_de</TD><TD ALIGN="LEFT">VARCHAR(250)</TD></TR>
    <TR><TD ALIGN="LEFT"><I>danh_muc_bai_viet_id</I></TD><TD ALIGN="LEFT">INT FK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>tac_gia_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">trang_thai</TD><TD ALIGN="LEFT">ENUM</TD></TR>
  </TABLE>>];

  lien_he [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#F5EDD9">
    <TR><TD BGCOLOR="#E3D1A3" COLSPAN="2"><B>lien_he</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ho_ten</TD><TD ALIGN="LEFT">VARCHAR(100)</TD></TR>
    <TR><TD ALIGN="LEFT">noi_dung</TD><TD ALIGN="LEFT">TEXT</TD></TR>
  </TABLE>>];

  nhat_ky [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#F5EDD9">
    <TR><TD BGCOLOR="#E3D1A3" COLSPAN="2"><B>nhat_ky_he_thong</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">BIGINT PK</TD></TR>
    <TR><TD ALIGN="LEFT"><I>nguoi_dung_id</I></TD><TD ALIGN="LEFT">BIGINT FK</TD></TR>
    <TR><TD ALIGN="LEFT">hanh_dong</TD><TD ALIGN="LEFT">VARCHAR(50)</TD></TR>
  </TABLE>>];

  anh_giao_dien [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3" BGCOLOR="#F5EDD9">
    <TR><TD BGCOLOR="#E3D1A3" COLSPAN="2"><B>anh_giao_dien</B></TD></TR>
    <TR><TD ALIGN="LEFT"><U>id</U></TD><TD ALIGN="LEFT">INT PK</TD></TR>
    <TR><TD ALIGN="LEFT">ma_vi_tri</TD><TD ALIGN="LEFT">VARCHAR(50) UQ</TD></TR>
    <TR><TD ALIGN="LEFT">nhom</TD><TD ALIGN="LEFT">VARCHAR(30)</TD></TR>
    <TR><TD ALIGN="LEFT">duong_dan</TD><TD ALIGN="LEFT">VARCHAR(255)</TD></TR>
  </TABLE>>];

  // ---------- quan hệ ----------
  vai_tro -> nguoi_dung   [label="1..n"];
  nguoi_dung -> dia_chi   [label="1..n"];
  nguoi_dung -> gio_hang  [label="1..1"];
  nguoi_dung -> don_hang  [label="1..n"];
  nguoi_dung -> danh_gia  [label="1..n"];
  nguoi_dung -> bai_viet  [label="1..n (tác giả)"];
  nguoi_dung -> phieu_nhap[label="1..n (lập phiếu)"];
  nguoi_dung -> nhat_ky   [label="1..n"];

  danh_muc -> danh_muc    [label="1..n (phân cấp)"];
  danh_muc -> san_pham    [label="1..n"];
  thuong_hieu -> san_pham [label="1..n"];
  san_pham -> hinh_anh    [label="1..n"];
  san_pham -> bien_the    [label="1..n"];
  san_pham -> danh_gia    [label="1..n"];

  bien_the -> ctgh       [label="1..n"];
  bien_the -> ctdh       [label="1..n"];
  bien_the -> ctpn       [label="1..n"];

  ncc -> phieu_nhap      [label="1..n"];
  phieu_nhap -> ctpn     [label="1..n"];

  gio_hang -> ctgh       [label="1..n"];

  don_hang -> ctdh       [label="1..n"];
  don_hang -> lich_su    [label="1..n"];
  mgg -> don_hang        [label="1..n"];

  danh_gia -> don_hang   [label="n..1 (đơn đã mua)", style=dashed];
  dm_bv -> bai_viet      [label="1..n"];
}
""" % (FONT, FONT, FONT)
render("hinh_3_2_mo_hinh_quan_he", SCHEMA, 150)
