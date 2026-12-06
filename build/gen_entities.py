# -*- coding: utf-8 -*-
"""Sinh entity JPA + enum từ từ điển dữ liệu trích xuất trực tiếp từ MySQL,
bảo đảm mã nguồn Java khớp 100% với script DDL."""
import json, os, re

D = json.load(open("build/tu_dien_du_lieu.json", encoding="utf-8"))
PKG = "src/main/java/vn/olongtra/entity"
os.makedirs(PKG, exist_ok=True)

def camel(s):
    p = s.split("_")
    return p[0] + "".join(x.capitalize() for x in p[1:])

def cls_name(t):
    return "".join(p.capitalize() for p in t.split("_"))

REL = {
 ("nguoi_dung","vai_tro_id"): ("VaiTro","vaiTro"),
 ("dia_chi_giao_hang","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
 ("danh_muc","danh_muc_cha_id"): ("DanhMuc","danhMucCha"),
 ("san_pham","danh_muc_id"): ("DanhMuc","danhMuc"),
 ("san_pham","thuong_hieu_id"): ("ThuongHieu","thuongHieu"),
 ("hinh_anh_san_pham","san_pham_id"): ("SanPham","sanPham"),
 ("bien_the_san_pham","san_pham_id"): ("SanPham","sanPham"),
 ("phieu_nhap","nha_cung_cap_id"): ("NhaCungCap","nhaCungCap"),
 ("phieu_nhap","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
 ("chi_tiet_phieu_nhap","phieu_nhap_id"): ("PhieuNhap","phieuNhap"),
 ("chi_tiet_phieu_nhap","bien_the_id"): ("BienTheSanPham","bienThe"),
 ("gio_hang","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
 ("chi_tiet_gio_hang","gio_hang_id"): ("GioHang","gioHang"),
 ("chi_tiet_gio_hang","bien_the_id"): ("BienTheSanPham","bienThe"),
 ("don_hang","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
 ("don_hang","ma_giam_gia_id"): ("MaGiamGia","maGiamGia"),
 ("chi_tiet_don_hang","don_hang_id"): ("DonHang","donHang"),
 ("chi_tiet_don_hang","bien_the_id"): ("BienTheSanPham","bienThe"),
 ("lich_su_trang_thai_don_hang","don_hang_id"): ("DonHang","donHang"),
 ("lich_su_trang_thai_don_hang","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
 ("danh_gia","san_pham_id"): ("SanPham","sanPham"),
 ("danh_gia","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
 ("danh_gia","don_hang_id"): ("DonHang","donHang"),
 ("bai_viet","danh_muc_bai_viet_id"): ("DanhMucBaiViet","danhMucBaiViet"),
 ("bai_viet","tac_gia_id"): ("NguoiDung","tacGia"),
 ("nhat_ky_he_thong","nguoi_dung_id"): ("NguoiDung","nguoiDung"),
}

ONE_TO_MANY = {
 "VaiTro": [("NguoiDung","nguoiDungList","vaiTro")],
 "NguoiDung": [("DiaChiGiaoHang","diaChiList","nguoiDung"),
               ("DonHang","donHangList","nguoiDung"),
               ("DanhGia","danhGiaList","nguoiDung"),
               ("BaiViet","baiVietList","tacGia")],
 "DanhMuc": [("SanPham","sanPhamList","danhMuc"),
             ("DanhMuc","danhMucConList","danhMucCha")],
 "ThuongHieu": [("SanPham","sanPhamList","thuongHieu")],
 "SanPham": [("HinhAnhSanPham","hinhAnhList","sanPham"),
             ("BienTheSanPham","bienTheList","sanPham"),
             ("DanhGia","danhGiaList","sanPham")],
 "BienTheSanPham": [("ChiTietDonHang","chiTietDonHangList","bienThe"),
                    ("ChiTietGioHang","chiTietGioHangList","bienThe"),
                    ("ChiTietPhieuNhap","chiTietPhieuNhapList","bienThe")],
 "GioHang": [("ChiTietGioHang","chiTiet","gioHang")],
 "DonHang": [("ChiTietDonHang","chiTiet","donHang"),
             ("LichSuTrangThaiDonHang","lichSu","donHang"),
             ("DanhGia","danhGiaList","donHang")],
 "MaGiamGia": [("DonHang","donHangList","maGiamGia")],
 "NhaCungCap": [("PhieuNhap","phieuNhapList","nhaCungCap")],
 "PhieuNhap": [("ChiTietPhieuNhap","chiTiet","phieuNhap")],
 "DanhMucBaiViet": [("BaiViet","baiVietList","danhMucBaiViet")],
}

ENUM_CLASS = {
 ("nguoi_dung","gioi_tinh"): "GioiTinh",
 ("nguoi_dung","trang_thai"): "TrangThaiNguoiDung",
 ("san_pham","trang_thai"): "TrangThaiSanPham",
 ("bien_the_san_pham","trang_thai"): "TrangThaiBienThe",
 ("don_hang","trang_thai"): "TrangThaiDonHang",
 ("don_hang","phuong_thuc_thanh_toan"): "PhuongThucThanhToan",
 ("don_hang","trang_thai_thanh_toan"): "TrangThaiThanhToan",
 ("ma_giam_gia","loai_giam"): "LoaiGiamGia",
 ("bai_viet","trang_thai"): "TrangThaiBaiViet",
 ("danh_gia","trang_thai"): "TrangThaiDanhGia",
 ("lien_he","trang_thai"): "TrangThaiLienHe",
 ("phieu_nhap","trang_thai"): "TrangThaiPhieuNhap",
}

COL_NOTE = {
 ("nguoi_dung","mat_khau"): "Mật khẩu đã băm bằng BCrypt, không bao giờ lưu bản rõ",
 ("don_hang","tong_thanh_toan"): "Ràng buộc CSDL: tong_tien_hang - tien_giam_gia + phi_van_chuyen",
 ("chi_tiet_don_hang","thanh_tien"): "Cột sinh tự động (GENERATED STORED) = so_luong * don_gia",
 ("chi_tiet_phieu_nhap","thanh_tien"): "Cột sinh tự động (GENERATED STORED) = so_luong * don_gia",
}

# Ghi chú tiếng Việt cho các enum
ENUM_DOC = {
 "GioiTinh": "Giới tính của người dùng.",
 "TrangThaiNguoiDung": "Trạng thái hoạt động của tài khoản người dùng.",
 "TrangThaiSanPham": "Trạng thái kinh doanh của sản phẩm.",
 "TrangThaiBienThe": "Trạng thái của một biến thể (quy cách đóng gói) cụ thể.",
 "TrangThaiDonHang": "Trạng thái xử lý của đơn hàng.",
 "PhuongThucThanhToan": "Phương thức thanh toán mà khách hàng lựa chọn.",
 "TrangThaiThanhToan": "Trạng thái thanh toán của đơn hàng.",
 "LoaiGiamGia": "Kiểu giảm giá của mã khuyến mại.",
 "TrangThaiBaiViet": "Trạng thái xuất bản của bài viết.",
 "TrangThaiDanhGia": "Trạng thái kiểm duyệt của đánh giá.",
 "TrangThaiLienHe": "Trạng thái xử lý của một liên hệ gửi từ website.",
 "TrangThaiPhieuNhap": "Trạng thái của phiếu nhập kho.",
}

created, enum_made = [], {}

for table, info in D.items():
    cls = cls_name(table)
    fields, methods = [], []

    for c in info["cot"]:
        col = c["ten"]
        if (table, col) in REL:
            tgt, fname = REL[(table, col)]
            doc = c["ghi_chu"] or ("khoá ngoại tới %s" % tgt)
            fields.append(
                "    /** %s */\n"
                "    @ManyToOne(fetch = FetchType.LAZY)\n"
                "    @JoinColumn(name = \"%s\")\n"
                "    private %s %s;" % (doc, col, tgt, fname))
            methods.append((fname, tgt, False))
            continue

        typ = c["kieu"].lower()
        note = COL_NOTE.get((table, col), c["ghi_chu"])
        is_enum = False
        if typ.startswith("enum("):
            jt = ENUM_CLASS.get((table, col), cls + "Enum")
            is_enum = True
            vals = re.findall(r"'([^']+)'", c["kieu"])
            enum_made[jt] = vals
        elif typ.startswith("bigint"):
            jt = "Long"
        elif typ.startswith("tinyint(1)"):
            jt = "Boolean"
        elif typ.startswith(("tinyint", "int", "smallint")):
            jt = "Integer"
        elif typ.startswith(("decimal", "float", "double")):
            jt = "BigDecimal"
        elif typ.startswith(("datetime", "timestamp")):
            jt = "LocalDateTime"
        elif typ.startswith("date"):
            jt = "LocalDate"
        elif typ.startswith("time"):
            jt = "LocalTime"
        else:
            jt = "String"

        ann = ['    @Column(name = "%s"' % col]
        if c["null"] == "Không":
            ann.append(", nullable = false")
        m = re.search(r"varchar\((\d+)\)", typ)
        if m:
            ann.append(", length = %s" % m.group(1))
        m = re.search(r"decimal\((\d+),(\d+)\)", typ)
        if m:
            ann.append(", precision = %s, scale = %s" % (m.group(1), m.group(2)))
        ann.append(")")
        ann = "".join(ann)

        is_generated = "STORED GENERATED" in (c.get("ghi_chu") or "")
        if is_generated:
            ann = ann.replace(')', ', insertable = false, updatable = false)')

        head = ""
        if col == "id":
            head = "    @Id\n    @GeneratedValue(strategy = GenerationType.IDENTITY)\n"
        if is_enum:
            head += "    @Enumerated(EnumType.STRING)\n"

        parts = []
        if note:
            parts.append("    /** %s */" % note)
        parts.append(head + ann)
        parts.append("    private %s %s;" % (jt, camel(col)))
        fields.append("\n".join(parts))
        methods.append((camel(col), jt, is_enum))

    for tgt, fname, mapped in ONE_TO_MANY.get(cls, []):
        fields.append(
            "    /** Danh sách %s thuộc về bản ghi này. */\n"
            "    @OneToMany(mappedBy = \"%s\", fetch = FetchType.LAZY)\n"
            "    private List<%s> %s = new ArrayList<>();" % (tgt, mapped, tgt, fname))
        methods.append((fname, "List<%s>" % tgt, False))

    acc = []
    for fname, jt, _ in methods:
        cap = fname[0].upper() + fname[1:]
        if fname == "thanhTien" and cls in ("ChiTietDonHang", "ChiTietPhieuNhap"):
            # Cột do MySQL tự tính; ở tầng Java vẫn cung cấp giá trị để
            # dùng trước khi bản ghi được ghi xuống CSDL.
            acc.append("    /** Giá trị do CSDL sinh ra; nếu chưa có thì tự tính. */\n"
                       "    public BigDecimal get%s() {\n"
                       "        if (thanhTien != null) {\n"
                       "            return thanhTien;\n"
                       "        }\n"
                       "        if (soLuong == null || donGia == null) {\n"
                       "            return BigDecimal.ZERO;\n"
                       "        }\n"
                       "        return donGia.multiply(BigDecimal.valueOf(soLuong));\n"
                       "    }\n\n"
                       "    /** Không dùng setter này: cột thanh_tien do CSDL tự tính. */\n"
                       "    public void set%s(BigDecimal %s) {\n"
                       "        this.%s = %s;\n"
                       "    }" % (cap, cap, fname, fname, fname))
            continue
        acc.append("    public %s get%s() {\n        return %s;\n    }\n\n"
                   "    public void set%s(%s %s) {\n        this.%s = %s;\n    }"
                   % (jt, cap, fname, cap, jt, fname, fname, fname))

    imps = ["jakarta.persistence.*", "java.math.BigDecimal", "java.time.LocalDate",
            "java.time.LocalDateTime", "java.time.LocalTime",
            "java.util.ArrayList", "java.util.List"]
    src = """package vn.olongtra.entity;

%s

/**
 * Entity ánh xạ bảng {@code %s}.
 *
 * <p>%s</p>
 */
@Entity
@Table(name = "%s")
public class %s {

%s

    // ------------------------------------------------------- getter / setter

%s
}
""" % ("\n".join("import %s;" % i for i in imps), table, info["mo_ta"],
       table, cls, "\n\n".join(fields), "\n\n".join(acc))

    open(os.path.join(PKG, cls + ".java"), "w", encoding="utf-8").write(src)
    created.append(cls)

# ------------------------------------------------------------------- enum
ENUM_LABELS = {
 "NAM": "Nam", "NU": "Nữ", "KHAC": "Khác",
 "HOAT_DONG": "Đang hoạt động", "BI_KHOA": "Bị khoá", "CHO_XAC_THUC": "Chờ xác thực",
 "NHAP": "Nháp", "DANG_BAN": "Đang bán", "NGUNG_BAN": "Ngừng bán", "HET_HANG": "Hết hàng",
 "CHO_XAC_NHAN": "Chờ xác nhận", "DA_XAC_NHAN": "Đã xác nhận",
 "DANG_DONG_GOI": "Đang đóng gói", "DANG_GIAO": "Đang giao", "DA_GIAO": "Đã giao",
 "DA_HUY": "Đã huỷ", "HOAN_TRA": "Hoàn trả",
 "COD": "Thanh toán khi nhận hàng", "CHUYEN_KHOAN": "Chuyển khoản ngân hàng",
 "VI_DIEN_TU": "Ví điện tử",
 "CHUA_THANH_TOAN": "Chưa thanh toán", "DA_THANH_TOAN": "Đã thanh toán",
 "DA_HOAN_TIEN": "Đã hoàn tiền",
 "PHAN_TRAM": "Giảm theo phần trăm", "SO_TIEN": "Giảm theo số tiền",
 "DA_DANG": "Đã đăng", "AN": "Đang ẩn",
 "DA_DUYET": "Đã duyệt", "CHO_DUYET": "Chờ duyệt", "TU_CHOI": "Từ chối",
 "HUY": "Đã huỷ",
 "MOI": "Mới", "TAM_NHAP": "Tạm nhập", "DA_NHAP_KHO": "Đã nhập kho",
 "DA_HUY_BO": "Đã huỷ bỏ", "DA_PHAN_HOI": "Đã phản hồi", "DA_DONG": "Đã đóng",
}
for name, vals in sorted(enum_made.items()):
    lines = []
    for v in vals:
        label = ENUM_LABELS.get(v, v.replace("_", " ").capitalize())
        lines.append('    %s("%s")' % (v, label))
    body = ",\n".join(lines)
    src = """package vn.olongtra.entity;

/**
 * %s
 *
 * <p>Được ánh xạ xuống cột kiểu ENUM của MySQL và lưu dưới dạng chuỗi
 * ({@code @Enumerated(EnumType.STRING)}) để bảng dữ liệu vẫn đọc được
 * bằng công cụ SQL thông thường.</p>
 */
public enum %s {

%s;

    private final String moTa;

    %s(String moTa) {
        this.moTa = moTa;
    }

    public String getMoTa() {
        return moTa;
    }
}
""" % (ENUM_DOC.get(name, "Kiểu liệt kê dùng trong hệ thống."), name, body, name)
    open(os.path.join(PKG, name + ".java"), "w", encoding="utf-8").write(src)

print("Đã sinh %d entity và %d enum" % (len(created), len(enum_made)))
print("Enum:", ", ".join(sorted(enum_made)))
