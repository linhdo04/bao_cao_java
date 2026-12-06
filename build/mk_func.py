# -*- coding: utf-8 -*-
"""Sơ đồ phân cấp chức năng: gốc ở trên, ba nhánh chức năng, lá xếp dọc."""
import os, subprocess
FONT = "Arial Unicode MS"
src = """
digraph func {
  graph [rankdir=TB, fontname="%s", fontsize=13, bgcolor="white",
         nodesep=0.30, ranksep=0.55, pad=0.25, newrank=true];
  node  [fontname="%s", fontsize=12, shape=box, style="rounded,filled",
         fillcolor="#EAF2FB", color="#1F4E79", penwidth=1.3,
         width=3.1, height=0.52];
  edge  [color="#4A6B8A", penwidth=1.2, arrowhead=vee, arrowsize=0.65];

  root [label="HỆ THỐNG WEBSITE GIỚI THIỆU VÀ BÁN TRÀ OLONG",
        fillcolor="#1F4E79", fontcolor="white", width=5.4, height=0.72,
        penwidth=2, fontsize=14];

  g1 [label="PHÂN HỆ\\nKHÁCH HÀNG", fillcolor="#2E5E3A", fontcolor="white",
      width=3.1, height=0.72, fontsize=13];
  g2 [label="PHÂN HỆ\\nNHÂN VIÊN", fillcolor="#7B3F00", fontcolor="white",
      width=3.1, height=0.72, fontsize=13];
  g3 [label="PHÂN HỆ\\nQUẢN TRỊ", fillcolor="#5B2C6F", fontcolor="white",
      width=3.1, height=0.72, fontsize=13];

  root -> g1; root -> g2; root -> g3;

  node [fillcolor="#F1F7FC", color="#2E5E3A", fontsize=11, height=0.46,
        width=3.1];
  k1 [label="Xem giới thiệu thương hiệu"];
  k2 [label="Tìm kiếm, lọc sản phẩm"];
  k3 [label="Xem chi tiết sản phẩm"];
  k4 [label="Quản lý giỏ hàng"];
  k5 [label="Đặt hàng và thanh toán"];
  k6 [label="Quản lý tài khoản, địa chỉ"];
  k7 [label="Đánh giá sản phẩm"];
  k8 [label="Xem lịch sử đơn hàng"];

  node [fillcolor="#FDF8F1", color="#7B3F00"];
  n1 [label="Quản lý sản phẩm, danh mục"];
  n2 [label="Nhập kho và quản lý tồn kho"];
  n3 [label="Quản lý đơn hàng"];
  n4 [label="Quản lý bài viết giới thiệu"];
  n5 [label="Quản lý mã giảm giá"];

  node [fillcolor="#FAF5FC", color="#5B2C6F"];
  q1 [label="Quản lý người dùng, phân quyền"];
  q2 [label="Thống kê, báo cáo doanh thu"];
  q3 [label="Xem nhật ký hệ thống"];

  g1 -> k1; g1 -> k2; g1 -> k3; g1 -> k4;
  g1 -> k5; g1 -> k6; g1 -> k7; g1 -> k8;
  g2 -> n1; g2 -> n2; g2 -> n3; g2 -> n4; g2 -> n5;
  g3 -> q1; g3 -> q2; g3 -> q3;

  edge [style=invis, weight=30];
  k1 -> k2 -> k3 -> k4 -> k5 -> k6 -> k7 -> k8;
  n1 -> n2 -> n3 -> n4 -> n5;
  q1 -> q2 -> q3;
}
""" % (FONT, FONT)
open("figures/hinh_1_1_phan_cap_chuc_nang.dot", "w", encoding="utf-8").write(src)
subprocess.run(["dot", "-Tpng", "-Gdpi=175", "figures/hinh_1_1_phan_cap_chuc_nang.dot",
                "-o", "figures/hinh_1_1_phan_cap_chuc_nang.png"], check=True)
from PIL import Image
im = Image.open("figures/hinh_1_1_phan_cap_chuc_nang.png")
print(im.size)
im.thumbnail((1250, 1600)); im.save("/tmp/func_s.png")
