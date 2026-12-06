# -*- coding: utf-8 -*-
"""Sinh lại sơ đồ use case (bố cục 2 cột) và sơ đồ kiến trúc 3 lớp."""
import os, subprocess
FONT = "Arial Unicode MS"
OUT = "figures"

def render(name, src, dpi=190):
    dot = os.path.join(OUT, name + ".dot")
    png = os.path.join(OUT, name + ".png")
    open(dot, "w", encoding="utf-8").write(src)
    subprocess.run(["dot", "-Tpng", "-Gdpi=%d" % dpi, dot, "-o", png], check=True)
    print("OK", png, os.path.getsize(png))

# --------------------------------------------------------------- use case
UC = """
digraph usecase {
  graph [rankdir=LR, fontname="%s", fontsize=17, bgcolor="white",
         nodesep=0.22, ranksep=1.5, pad=0.25];
  node  [fontname="%s"];
  edge  [color="#5A5A5A", penwidth=1.2];

  node [shape=none, fontsize=15, width=1.0];
  KH [label=<<TABLE BORDER="0" CELLPADDING="1">
       <TR><TD><FONT POINT-SIZE="34">&#128100;</FONT></TD></TR>
       <TR><TD><B>Khách hàng</B></TD></TR></TABLE>>];
  NV [label=<<TABLE BORDER="0" CELLPADDING="1">
       <TR><TD><FONT POINT-SIZE="34">&#128100;</FONT></TD></TR>
       <TR><TD><B>Nhân viên</B></TD></TR></TABLE>>];
  QT [label=<<TABLE BORDER="0" CELLPADDING="1">
       <TR><TD><FONT POINT-SIZE="34">&#128100;</FONT></TD></TR>
       <TR><TD><B>Quản trị viên</B></TD></TR></TABLE>>];

  subgraph cluster_sys {
    label=<<B>Hệ thống website giới thiệu và bán trà Olong</B>>;
    fontsize=16; color="#2E5E3A"; style="rounded"; penwidth=2; bgcolor="#F7FBF7";
    margin=16;
    node [shape=ellipse, style="filled", fillcolor="#E8F4E9", color="#2E5E3A",
          fontsize=13, width=2.5, height=0.6];

    uc1 [label="Xem giới thiệu\\nthương hiệu"];
    uc2 [label="Tìm kiếm, lọc\\nsản phẩm"];
    uc3 [label="Xem chi tiết\\nsản phẩm"];
    uc4 [label="Quản lý\\ngiỏ hàng"];
    uc5 [label="Đặt hàng và\\nthanh toán"];
    uc6 [label="Đánh giá\\nsản phẩm"];
    uc7 [label="Quản lý tài khoản\\n& địa chỉ nhận hàng"];
    uc8 [label="Quản lý\\nđơn hàng"];
    uc9 [label="Quản lý sản phẩm,\\ndanh mục, thương hiệu"];
    uc10 [label="Nhập kho &\\nquản lý tồn kho"];
    uc11 [label="Quản lý\\nbài viết giới thiệu"];
    uc12 [label="Thống kê,\\nbáo cáo doanh thu"];
    uc13 [label="Quản lý người dùng\\n& phân quyền"];
    uc14 [label="Quản lý mã\\ngiảm giá"];
    uc15 [label="Xem lịch sử\\nđơn hàng"];
  }

  KH -> uc1; KH -> uc2; KH -> uc3; KH -> uc4;
  KH -> uc5; KH -> uc6; KH -> uc7; KH -> uc15;
  NV -> uc8; NV -> uc9; NV -> uc10; NV -> uc11; NV -> uc14;
  QT -> uc9; QT -> uc12; QT -> uc13; QT -> uc8;

  { rank=same; KH; NV; QT; }

  // Giữ thứ tự hiển thị của các use case trong cột phải
  edge [style=invis, weight=8];
  uc1 -> uc2 -> uc3 -> uc4 -> uc5 -> uc6 -> uc7 -> uc15;
  uc15 -> uc8 -> uc9 -> uc10 -> uc11 -> uc12 -> uc13 -> uc14;
}
""" % (FONT, FONT)
render("hinh_3_1_usecase", UC, 190)

# --------------------------------------------------------------- kien truc
ARCH = """
digraph arch {
  graph [rankdir=TB, fontname="%s", fontsize=15, bgcolor="white",
         nodesep=0.4, ranksep=0.42, pad=0.25, newrank=true];
  node  [fontname="%s", fontsize=13, shape=box, style="rounded,filled",
         width=4.6, height=0.7, penwidth=1.5];
  edge  [fontname="%s", fontsize=12, color="#3A3A3A", penwidth=1.7, arrowsize=0.75];

  browser [label="Trình duyệt người dùng\\nHTML5 · CSS3 · JavaScript",
           fillcolor="#DCEAF7", color="#1F4E79"];

  subgraph cluster_pres {
    label=<<B>TẦNG TRÌNH DIỄN — Presentation Layer</B>>;
    fontsize=13; color="#1F4E79"; style="rounded"; penwidth=2; bgcolor="#F1F7FC";
    view [label="View — Thymeleaf Template Engine\\nhiển thị dữ liệu, không chứa logic nghiệp vụ",
          fillcolor="#DCEAF7", color="#1F4E79"];
  }

  subgraph cluster_biz {
    label=<<B>TẦNG NGHIỆP VỤ — Business / Service Layer</B>>;
    fontsize=13; color="#7B3F00"; style="rounded"; penwidth=2; bgcolor="#FDF6EC";
    ctrl [label="Controller — Spring MVC\\n@Controller / @RestController: tiếp nhận HTTP request, điều phối xử lý",
          fillcolor="#FADFB8", color="#7B3F00"];
    svc  [label="Service — @Service\\nlogic nghiệp vụ: giỏ hàng, đơn hàng, tồn kho, khuyến mại, phân quyền",
          fillcolor="#FADFB8", color="#7B3F00"];
    repo [label="Repository — Spring Data JPA\\ntruy vấn và thao tác dữ liệu qua giao diện JpaRepository",
          fillcolor="#FADFB8", color="#7B3F00"];
  }

  subgraph cluster_data {
    label=<<B>TẦNG DỮ LIỆU — Data Layer</B>>;
    fontsize=13; color="#3B5323"; style="rounded"; penwidth=2; bgcolor="#F4F9EF";
    ent [label="Entity / Model — JPA @Entity\\nánh xạ bảng CSDL thành đối tượng Java (Hibernate)",
         fillcolor="#DCEBC8", color="#3B5323"];
    db  [label="Hệ quản trị CSDL MySQL 8.0\\nCSDL tra_olong_db — 23 bảng · InnoDB · utf8mb4",
         fillcolor="#DCEBC8", color="#3B5323", shape=cylinder, height=1.1];
  }

  browser -> view [label="  HTTP request / response"];
  view -> ctrl    [label="  gọi endpoint"];
  ctrl -> svc     [label="  ủy thác nghiệp vụ"];
  svc  -> repo    [label="  gọi truy vấn"];
  repo -> ent     [label="  ánh xạ ORM"];
  ent  -> db      [label="  JDBC / câu lệnh SQL"];
}
""" % (FONT, FONT, FONT)
render("hinh_2_1_kien_truc", ARCH, 180)
