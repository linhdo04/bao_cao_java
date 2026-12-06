# -*- coding: utf-8 -*-
"""Sinh sơ đồ use case bố cục lưới (tỉ lệ ~1.25:1) để in vừa khổ A4."""
import os, subprocess

FONT = "Arial Unicode MS"
OUT = "figures"

def render(name, src, dpi=200):
    dot = os.path.join(OUT, name + ".dot")
    png = os.path.join(OUT, name + ".png")
    open(dot, "w", encoding="utf-8").write(src)
    subprocess.run(["dot", "-Tpng", "-Gdpi=%d" % dpi, dot, "-o", png], check=True)
    print("OK", png, os.path.getsize(png), "bytes")

UC = r"""
digraph usecase {
  graph [rankdir=TB, newrank=true, fontname="%s", fontsize=16, bgcolor="white",
         nodesep=0.30, ranksep=0.52, pad=0.28, splines=true];
  node  [fontname="%s"];
  edge  [fontname="%s", color="#5A5A5A", penwidth=1.2];

  /* ---------- tác nhân ---------- */
  node [shape=none, fontsize=14, width=1.0, margin=0];
  KH [label=<<TABLE BORDER="0" CELLPADDING="1">
       <TR><TD><FONT POINT-SIZE="30">&#128100;</FONT></TD></TR>
       <TR><TD><B>Khách hàng</B></TD></TR></TABLE>>];
  NV [label=<<TABLE BORDER="0" CELLPADDING="1">
       <TR><TD><FONT POINT-SIZE="30">&#128100;</FONT></TD></TR>
       <TR><TD><B>Nhân viên</B></TD></TR></TABLE>>];
  QT [label=<<TABLE BORDER="0" CELLPADDING="1">
       <TR><TD><FONT POINT-SIZE="30">&#128100;</FONT></TD></TR>
       <TR><TD><B>Quản trị viên</B></TD></TR></TABLE>>];

  /* ---------- vùng hệ thống ---------- */
  subgraph cluster_sys {
    label=<<B>Hệ thống website giới thiệu và bán trà Olong</B>>;
    labeljust="l";
    fontsize=15; color="#2E5E3A"; style="rounded"; penwidth=2;
    bgcolor="#F7FBF7"; margin=14;
    node [shape=ellipse, style="filled", fillcolor="#E8F4E9", color="#2E5E3A",
          fontsize=12, width=2.05, height=0.62];

    uc1  [label="Xem giới thiệu\nthương hiệu"];
    uc2  [label="Tìm kiếm,\nlọc sản phẩm"];
    uc3  [label="Xem chi tiết\nsản phẩm"];
    uc4  [label="Quản lý\ngiỏ hàng"];

    uc5  [label="Đặt hàng và\nthanh toán"];
    uc6  [label="Đánh giá\nsản phẩm"];
    uc7  [label="Quản lý tài khoản\nvà địa chỉ"];
    uc15 [label="Xem lịch sử\nđơn hàng"];

    uc8  [label="Quản lý\nđơn hàng"];
    uc9  [label="Quản lý sản phẩm,\ndanh mục"];
    uc10 [label="Nhập kho và\nquản lý tồn kho"];
    uc11 [label="Quản lý\nbài viết"];

    uc12 [label="Thống kê,\nbáo cáo doanh thu"];
    uc13 [label="Quản lý người dùng\nvà phân quyền"];
    uc14 [label="Quản lý mã\ngiảm giá"];
  }

  /* ---------- lưới: mỗi hàng là một rank ngang ---------- */
  { rank=same; KH; uc1; uc2; uc3; uc4; }
  { rank=same; uc5; uc6; uc7; uc15; }
  { rank=same; NV; uc8; uc9; uc10; uc11; }
  { rank=same; QT; uc12; uc13; uc14; }

  /* giữ đúng thứ tự trái -> phải trong từng hàng */
  edge [style=invis, weight=40];
  uc1 -> uc2; uc2 -> uc3; uc3 -> uc4;
  uc5 -> uc6; uc6 -> uc7; uc7 -> uc15;
  uc8 -> uc9; uc9 -> uc10; uc10 -> uc11;
  uc12 -> uc13; uc13 -> uc14;
  /* giữ đúng thứ tự trên -> dưới giữa các hàng */
  edge [style=invis, weight=2];
  uc1 -> uc5; uc5 -> uc8; uc8 -> uc12;
  /* neo tác nhân về phía trái của hàng */
  edge [style=invis, weight=60];
  KH -> uc1; NV -> uc8; QT -> uc12;

  /* ---------- liên kết thật ---------- */
  edge [style=solid, weight=1, constraint=true, color="#5A5A5A"];
  KH -> uc1; KH -> uc2; KH -> uc3; KH -> uc4;
  KH -> uc5; KH -> uc6; KH -> uc7; KH -> uc15;
  NV -> uc8; NV -> uc9; NV -> uc10; NV -> uc11; NV -> uc14;
  QT -> uc8; QT -> uc9; QT -> uc12; QT -> uc13;
}
""" % (FONT, FONT, FONT)

render("hinh_3_1_usecase", UC)
