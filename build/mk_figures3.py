# -*- coding: utf-8 -*-
"""Sinh các sơ đồ còn lại: phân cấp chức năng, Spring MVC, biểu đồ lớp,
biểu đồ tuần tự, sơ đồ triển khai."""
import os, subprocess
FONT = "Arial Unicode MS"
OUT = "figures"

def render(name, src, dpi=180):
    dot = os.path.join(OUT, name + ".dot"); png = os.path.join(OUT, name + ".png")
    open(dot, "w", encoding="utf-8").write(src)
    subprocess.run(["dot", "-Tpng", "-Gdpi=%d" % dpi, dot, "-o", png], check=True)
    print("OK", png, os.path.getsize(png))

# ----------------------------------------------- Hình 1.1 Phân cấp chức năng
FUNC = """
digraph func {
  graph [rankdir=LR, fontname="%s", fontsize=13, bgcolor="white",
         nodesep=0.14, ranksep=0.9, pad=0.25, newrank=true];
  node  [fontname="%s", fontsize=12, shape=box, style="rounded,filled",
         fillcolor="#EAF2FB", color="#1F4E79", penwidth=1.3, width=2.4];
  edge  [color="#4A6B8A", penwidth=1.2, arrowhead=vee, arrowsize=0.7];

  root [label="HỆ THỐNG WEBSITE\\nTRÀ OLONG", fillcolor="#1F4E79",
        fontcolor="white", width=2.8, height=0.8, penwidth=2];

  subgraph cluster_kh {
    label=<<B>Nhóm chức năng\\nkhách hàng</B>>; fontsize=11; color="#2E5E3A";
    style="rounded"; bgcolor="#F6FBF5";
    k1 [label="Xem giới thiệu thương hiệu"];
    k2 [label="Tìm kiếm & lọc sản phẩm"];
    k3 [label="Xem chi tiết sản phẩm"];
    k4 [label="Quản lý giỏ hàng"];
    k5 [label="Đặt hàng & thanh toán"];
    k6 [label="Quản lý tài khoản"];
    k7 [label="Đánh giá sản phẩm"];
    k8 [label="Xem lịch sử đơn hàng"];
  }
  subgraph cluster_nv {
    label=<<B>Nhóm chức năng\\nnhân viên</B>>; fontsize=11; color="#7B3F00";
    style="rounded"; bgcolor="#FDF8F1";
    n1 [label="Quản lý sản phẩm & danh mục"];
    n2 [label="Nhập kho & quản lý tồn kho"];
    n3 [label="Quản lý đơn hàng"];
    n4 [label="Quản lý bài viết giới thiệu"];
    n5 [label="Quản lý mã giảm giá"];
  }
  subgraph cluster_qt {
    label=<<B>Nhóm chức năng\\nquản trị</B>>; fontsize=11; color="#5B2C6F";
    style="rounded"; bgcolor="#FAF5FC";
    q1 [label="Quản lý người dùng & phân quyền"];
    q2 [label="Thống kê, báo cáo doanh thu"];
    q3 [label="Xem nhật ký hệ thống"];
  }

  root -> k1; root -> k2; root -> k3; root -> k4;
  root -> k5; root -> k6; root -> k7; root -> k8;
  root -> n1; root -> n2; root -> n3; root -> n4; root -> n5;
  root -> q1; root -> q2; root -> q3;

  edge [style=invis, weight=10];
  k1 -> k2 -> k3 -> k4 -> k5 -> k6 -> k7 -> k8;
  k8 -> n1 -> n2 -> n3 -> n4 -> n5;
  n5 -> q1 -> q2 -> q3;
}
""" % (FONT, FONT)
render("hinh_1_1_phan_cap_chuc_nang", FUNC, 170)

# ----------------------------------------------- Hình 2.2 Spring MVC
MVC = """
digraph mvc {
  graph [rankdir=LR, fontname="%s", fontsize=13, bgcolor="white",
         nodesep=0.4, ranksep=0.9, pad=0.25];
  node  [fontname="%s", fontsize=12, shape=box, style="rounded,filled",
         fillcolor="#DCEAF7", color="#1F4E79", penwidth=1.4, width=1.9, height=0.75];
  edge  [fontname="%s", fontsize=10, color="#3A3A3A", penwidth=1.4, arrowsize=0.7];

  a [label="Client\\n(Trình duyệt)", fillcolor="#E8E8E8", color="#555555"];
  b [label="DispatcherServlet\\n(Front Controller)", fillcolor="#FADFB8", color="#7B3F00"];
  c [label="HandlerMapping\\nánh xạ URL → Controller", fillcolor="#DCEBC8", color="#3B5323"];
  d [label="Controller\\n@Controller", fillcolor="#FADFB8", color="#7B3F00"];
  e [label="Service\\n@service", fillcolor="#FADFB8", color="#7B3F00"];
  f [label="Repository\\nSpring Data JPA", fillcolor="#DCEBC8", color="#3B5323"];
  g [label="ModelAndView\\n+ ViewResolver", fillcolor="#DCEBC8", color="#3B5323"];
  h [label="View\\nThymeleaf → HTML", fillcolor="#DCEAF7", color="#1F4E79"];

  a -> b [label="1. HTTP request\\n    GET /san-pham"];
  b -> c [label="2. tra cứu handler"];
  c -> d [label="3. trả về handler"];
  d -> e [label="4. gọi nghiệp vụ"];
  e -> f [label="5. truy vấn dữ liệu"];
  f -> e [label="6. kết quả", style=dashed];
  e -> d [label="7. dữ liệu", style=dashed];
  d -> g [label="8. trả ModelAndView"];
  g -> h [label="9. render"];
  h -> a [label="10. HTTP response\\n    (HTML)", style=dashed];
}
""" % (FONT, FONT, FONT)
render("hinh_2_2_spring_mvc", MVC, 170)

# ----------------------------------------------- Hình 3.3 Biểu đồ lớp
CLS = """
digraph cls {
  graph [rankdir=TB, fontname="%s", fontsize=12, bgcolor="white",
         nodesep=0.5, ranksep=0.7, pad=0.25];
  node  [fontname="%s", shape=plaintext];
  edge  [color="#404040", penwidth=1.3, arrowhead=vee, arrowsize=0.8];

  nguoi_dung [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#DCEBC8">
    <TR><TD BGCOLOR="#3B5323"><FONT COLOR="white"><B>NguoiDung</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- hoTen: String<BR/>- email: String<BR/>- matKhau: String<BR/>- trangThai: TrangThaiND</TD></TR>
    <TR><TD ALIGN="LEFT">+ getHoTen(): String<BR/>+ kiemTraMatKhau(String): boolean</TD></TR></TABLE>>];

  vai_tro [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#DCEBC8">
    <TR><TD BGCOLOR="#3B5323"><FONT COLOR="white"><B>VaiTro</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Integer<BR/>- maVaiTro: String<BR/>- tenVaiTro: String</TD></TR>
    <TR><TD ALIGN="LEFT">+ getQuyen(): Set&lt;String&gt;</TD></TR></TABLE>>];

  san_pham [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#DCEBC8">
    <TR><TD BGCOLOR="#3B5323"><FONT COLOR="white"><B>SanPham</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- maSanPham: String<BR/>- tenSanPham: String<BR/>- giaNiemYet: BigDecimal<BR/>- diemDanhGia: BigDecimal</TD></TR>
    <TR><TD ALIGN="LEFT">+ getGiaThapNhat(): BigDecimal</TD></TR></TABLE>>];

  bien_the [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#FAF3E0">
    <TR><TD BGCOLOR="#7B3F00"><FONT COLOR="white"><B>BienTheSanPham</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- maSku: String<BR/>- tenBienThe: String<BR/>- giaBan: BigDecimal<BR/>- giaKhuyenMai: BigDecimal<BR/>- soLuongTon: Integer</TD></TR>
    <TR><TD ALIGN="LEFT">+ conHang(): boolean<BR/>+ getGiaHienHanh(): BigDecimal</TD></TR></TABLE>>];

  danh_muc [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#DCEBC8">
    <TR><TD BGCOLOR="#3B5323"><FONT COLOR="white"><B>DanhMuc</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Integer<BR/>- tenDanhMuc: String<BR/>- danhMucCha: DanhMuc</TD></TR>
    <TR><TD ALIGN="LEFT">+ getDanhMucCon(): List&lt;DanhMuc&gt;</TD></TR></TABLE>>];

  gio_hang [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#FAF3E0">
    <TR><TD BGCOLOR="#7B3F00"><FONT COLOR="white"><B>GioHang</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- nguoiDung: NguoiDung<BR/>- chiTiet: List&lt;ChiTietGioHang&gt;</TD></TR>
    <TR><TD ALIGN="LEFT">+ themSanPham(BienThe, int)<BR/>+ tinhTongTien(): BigDecimal</TD></TR></TABLE>>];

  ctgh [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#FAF3E0">
    <TR><TD BGCOLOR="#7B3F00"><FONT COLOR="white"><B>ChiTietGioHang</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- bienThe: BienTheSanPham<BR/>- soLuong: int<BR/>- donGia: BigDecimal</TD></TR>
    <TR><TD ALIGN="LEFT">+ getThanhTien(): BigDecimal</TD></TR></TABLE>>];

  don_hang [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#DCEAF7">
    <TR><TD BGCOLOR="#1F4E79"><FONT COLOR="white"><B>DonHang</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- maDonHang: String<BR/>- nguoiDung: NguoiDung<BR/>- tongTienHang: BigDecimal<BR/>- tienGiamGia: BigDecimal<BR/>- phiVanChuyen: BigDecimal<BR/>- tongThanhToan: BigDecimal<BR/>- trangThai: TrangThaiDon</TD></TR>
    <TR><TD ALIGN="LEFT">+ tinhTongThanhToan()<BR/>+ chuyenTrangThai(TrangThaiDon)</TD></TR></TABLE>>];

  ctdh [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#DCEAF7">
    <TR><TD BGCOLOR="#1F4E79"><FONT COLOR="white"><B>ChiTietDonHang</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- bienThe: BienTheSanPham<BR/>- tenSanPham: String<BR/>- soLuong: int<BR/>- donGia: BigDecimal<BR/>- thanhTien: BigDecimal</TD></TR>
    <TR><TD ALIGN="LEFT">+ getThanhTien(): BigDecimal</TD></TR></TABLE>>];

  ma_gg [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#EDE7F6">
    <TR><TD BGCOLOR="#5B2C6F"><FONT COLOR="white"><B>MaGiamGia</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Integer<BR/>- ma: String<BR/>- loaiGiam: LoaiGiam<BR/>- giaTri: BigDecimal<BR/>- ngayBatDau: LocalDateTime<BR/>- ngayKetThuc: LocalDateTime</TD></TR>
    <TR><TD ALIGN="LEFT">+ conHieuLuc(): boolean<BR/>+ tinhGiamGia(BigDecimal): BigDecimal</TD></TR></TABLE>>];

  danh_gia [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#EDE7F6">
    <TR><TD BGCOLOR="#5B2C6F"><FONT COLOR="white"><B>DanhGia</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- sanPham: SanPham<BR/>- nguoiDung: NguoiDung<BR/>- diem: Integer<BR/>- noiDung: String</TD></TR>
    <TR><TD ALIGN="LEFT">+ getDiem(): Integer</TD></TR></TABLE>>];

  bai_viet [label=<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4" BGCOLOR="#EDE7F6">
    <TR><TD BGCOLOR="#5B2C6F"><FONT COLOR="white"><B>BaiViet</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT">- id: Long<BR/>- tieuDe: String<BR/>- slug: String<BR/>- noiDung: String<BR/>- tacGia: NguoiDung<BR/>- trangThai: TrangThaiBV</TD></TR>
    <TR><TD ALIGN="LEFT">+ getTomTat(): String</TD></TR></TABLE>>];

  nguoi_dung -> vai_tro [label="  n..1", arrowhead=crow, arrowtail=none, dir=both];
  nguoi_dung -> gio_hang [label="  1..1", arrowhead=crow, dir=both];
  nguoi_dung -> don_hang [label="  1..n", arrowhead=crow, dir=both];
  nguoi_dung -> danh_gia [label="  1..n", arrowhead=crow, dir=both];
  nguoi_dung -> bai_viet [label="  1..n (tác giả)", arrowhead=crow, dir=both];
  danh_muc -> san_pham [label="  1..n", arrowhead=crow, dir=both];
  danh_muc -> danh_muc [label="  cha - con", arrowhead=crow, dir=both];
  san_pham -> bien_the [label="  1..n", arrowhead=crow, dir=both];
  san_pham -> danh_gia [label="  1..n", arrowhead=crow, dir=both];
  gio_hang -> ctgh [label="  1..n", arrowhead=crow, dir=both];
  ctgh -> bien_the [label="  n..1", arrowhead=crow, dir=both];
  don_hang -> ctdh [label="  1..n", arrowhead=crow, dir=both];
  ctdh -> bien_the [label="  n..1", arrowhead=crow, dir=both];
  ma_gg -> don_hang [label="  1..n", arrowhead=crow, dir=both];
}
""" % (FONT, FONT)
render("hinh_3_3_bieu_do_lop", CLS, 165)

# ----------------------------------------------- Hình 3.4 Tuần tự đặt hàng
SEQ = """
digraph seq {
  graph [rankdir=TB, fontname="%s", fontsize=11, bgcolor="white",
         nodesep=0.55, ranksep=0.30, pad=0.25];
  node  [fontname="%s", fontsize=10, shape=box, style="filled,rounded",
         fillcolor="#DCEAF7", color="#1F4E79", width=1.5, height=0.5, penwidth=1.2];
  edge  [fontname="%s", fontsize=9, color="#333333", penwidth=1.1, arrowsize=0.6];

  kh [label="Khách\\nhàng", fillcolor="#E8E8E8", color="#555555"];
  dh [label="DonHang\\nController", fillcolor="#FADFB8", color="#7B3F00"];
  sv [label="DonHang\\nService", fillcolor="#FADFB8", color="#7B3F00"];
  kho [label="TonKho\\nService", fillcolor="#FADFB8", color="#7B3F00"];
  gg [label="MaGiamGia\\nService", fillcolor="#FADFB8", color="#7B3F00"];
  rp [label="DonHang\\nRepository", fillcolor="#DCEBC8", color="#3B5323"];
  db [label="MySQL\\ntra_olong_db", fillcolor="#DCEBC8", color="#3B5323"];

  { rank=same; kh; dh; sv; kho; gg; rp; db; }

  kh -> dh [label="1: POST /dat-hang"];
  dh -> sv [label="2: taoDonHang(gioHang, diaChi)"];
  sv -> kho [label="3: kiemTraTonKho(bienThe, soLuong)"];
  kho -> rp [label="4: sumSoLuongTon()", style=dashed];
  kho -> sv [label="5: đủ hàng / báo lỗi", style=dashed];
  sv -> gg [label="6: tinhGiamGia(ma, tongTien)"];
  gg -> sv [label="7: số tiền giảm", style=dashed];
  sv -> rp [label="8: save(donHang)"];
  rp -> db [label="9: INSERT don_hang"];
  rp -> db [label="10: INSERT chi_tiet_don_hang"];
  rp -> db [label="11: UPDATE bien_the_san_pham"];
  db -> rp [label="12: OK", style=dashed];
  rp -> sv [label="13: DonHang", style=dashed];
  sv -> dh [label="14: DonHang", style=dashed];
  dh -> kh [label="15: redirect trang xác nhận", style=dashed];
}
""" % (FONT, FONT, FONT)
render("hinh_3_4_tuan_tu_dat_hang", SEQ, 165)

# ----------------------------------------------- Hình 5.1 Triển khai
DEP = """
digraph dep {
  graph [rankdir=LR, fontname="%s", fontsize=12, bgcolor="white",
         nodesep=0.45, ranksep=1.0, pad=0.25];
  node  [fontname="%s", fontsize=11, shape=box, style="rounded,filled",
         fillcolor="#DCEAF7", color="#1F4E79", penwidth=1.3];

  subgraph cluster_client {
    label=<<B>Máy khách</B>>; fontsize=11; color="#555555"; style="rounded";
    bgcolor="#F7F7F7";
    br [label="Trình duyệt\\nChrome / Edge / Safari / Firefox"];
  }
  subgraph cluster_server {
    label=<<B>Máy chủ ứng dụng (Tomcat nhúng)</B>>; fontsize=11; color="#7B3F00";
    style="rounded"; bgcolor="#FDF8F1";
    app [label="Ứng dụng Spring Boot 3.2\\nJava 17 · WAR/JAR\\ncổng 8080", fillcolor="#FADFB8", color="#7B3F00"];
    static [label="Tài nguyên tĩnh\\nCSS · JS · Font tự host\\n/static", fillcolor="#DCEBC8", color="#3B5323"];
  }
  subgraph cluster_db {
    label=<<B>Máy chủ CSDL</B>>; fontsize=11; color="#3B5323"; style="rounded";
    bgcolor="#F4F9EF";
    db [label="MySQL 8.0\\ntra_olong_db\\nInnoDB · utf8mb4\\ncổng 3306", shape=cylinder,
        fillcolor="#DCEBC8", color="#3B5323", height=1.0];
  }

  br -> app [label="  HTTPS :443 / HTTP :8080", dir=both];
  app -> static [label="  phục vụ", style=dashed];
  app -> db [label="  JDBC :3306", dir=both];
}
""" % (FONT, FONT)
render("hinh_5_1_trien_khai", DEP, 170)
