# -*- coding: utf-8 -*-
"""Bổ sung @PrePersist cho entity để điền giá trị mặc định trước khi INSERT.

Hibernate gửi NULL cho mọi thuộc tính chưa gán, kể cả khi cột có DEFAULT trong
CSDL, nên các cột NOT NULL sẽ bị MySQL từ chối. Hook này gán giá trị mặc định
ngay trước khi ghi, giữ cho tầng service không phải lặp lại việc đó.
"""
import os, re, json

PKG = "src/main/java/vn/olongtra/entity"
D = json.load(open("build/tu_dien_du_lieu.json", encoding="utf-8"))

# field -> biểu thức mặc định
DEFAULTS = {
    "ngayTao": "java.time.LocalDateTime.now()",
    "ngayCapNhat": "java.time.LocalDateTime.now()",
    "ngayDat": "java.time.LocalDateTime.now()",
    "ngayGui": "java.time.LocalDateTime.now()",
    "ngayThem": "java.time.LocalDateTime.now()",
    "ngayNhap": "java.time.LocalDateTime.now()",
    "ngayDang": "java.time.LocalDateTime.now()",
    "thoiGian": "java.time.LocalDateTime.now()",
    "ngayBatDau": "java.time.LocalDateTime.now()",
    "emailDaXacThuc": "Boolean.FALSE",
    "trangThai": None,      # xử lý riêng theo enum
    "laMacDinh": "Boolean.FALSE",
    "laAnhChinh": "Boolean.FALSE",
    "noiBat": "Boolean.FALSE",
    "thuTu": "0",
    "luotXem": "0",
    "diemDanhGia": "java.math.BigDecimal.ZERO",
    "soLuongTon": "0",
    "soLuongToiThieu": "5",
    "daSuDung": "0",
    "soLuong": "0",
    "giaTri": "java.math.BigDecimal.ZERO",
    "donHangToiThieu": "java.math.BigDecimal.ZERO",
    "giamToiDa": "java.math.BigDecimal.ZERO",
    "tongTien": "java.math.BigDecimal.ZERO",
    "tongTienHang": "java.math.BigDecimal.ZERO",
    "tienGiamGia": "java.math.BigDecimal.ZERO",
    "phiVanChuyen": "java.math.BigDecimal.ZERO",
    "tongThanhToan": "java.math.BigDecimal.ZERO",
    "giaBan": "java.math.BigDecimal.ZERO",
    "giaNiemYet": "java.math.BigDecimal.ZERO",
}

ENUM_DEFAULT = {
    "TrangThaiNguoiDung": "vn.olongtra.entity.TrangThaiNguoiDung.HOAT_DONG",
    "TrangThaiSanPham": "vn.olongtra.entity.TrangThaiSanPham.NHAP",
    "TrangThaiPhieuNhap": "vn.olongtra.entity.TrangThaiPhieuNhap.NHAP",
    "PhuongThucThanhToan": "vn.olongtra.entity.PhuongThucThanhToan.COD",
    "TrangThaiDonHang": "vn.olongtra.entity.TrangThaiDonHang.CHO_XAC_NHAN",
    "TrangThaiThanhToan": "vn.olongtra.entity.TrangThaiThanhToan.CHUA_THANH_TOAN",
    "TrangThaiDanhGia": "vn.olongtra.entity.TrangThaiDanhGia.CHO_DUYET",
    "TrangThaiBaiViet": "vn.olongtra.entity.TrangThaiBaiViet.NHAP",
    "TrangThaiLienHe": "vn.olongtra.entity.TrangThaiLienHe.MOI",
    "GioiTinh": None,
    "LoaiGiamGia": None,
}

patch = 0
for fn in sorted(os.listdir(PKG)):
    if not fn.endswith(".java"):
        continue
    cls = fn[:-5]
    if cls.endswith("NghiepVu") or cls.endswith("TinhToan"):
        continue
    p = os.path.join(PKG, fn)
    src = open(p, encoding="utf-8").read()
    if "@PrePersist" in src:
        continue
    # Bỏ qua enum: không có từ khoá @Entity
    if "@Entity" not in src:
        continue

    fields = re.findall(r"private ([A-Za-z][A-Za-z0-9_]*)(?:<[^>]*>)? (\w+);", src)
    lines, updated = [], []
    for typ, name in fields:
        if name in ("id",):
            continue
        if name == "trangThai":
            d = ENUM_DEFAULT.get(typ)
            if d is None:
                continue
        elif name == "trangThaiThanhToan":
            d = "vn.olongtra.entity.TrangThaiThanhToan.CHUA_THANH_TOAN"
        elif name == "phuongThucThanhToan":
            d = "vn.olongtra.entity.PhuongThucThanhToan.COD"
        elif name == "loaiGiam":
            d = "vn.olongtra.entity.LoaiGiamGia.PHAN_TRAM"
        elif name in DEFAULTS and DEFAULTS[name]:
            d = DEFAULTS[name]
        else:
            continue
        lines.append("        if (this.%s == null) {\n            this.%s = %s;\n        }"
                     % (name, name, d))
        if typ in ("Boolean", "Integer", "BigDecimal") or typ.startswith("TrangThai") \
           or typ.startswith("PhuongThuc") or typ.startswith("LoaiGiam"):
            updated.append(name)

    if not lines:
        continue

    hook = """
    /** Giá trị mặc định cho các cột NOT NULL trước khi ghi bản ghi mới. */
    @jakarta.persistence.PrePersist
    void dienMacDinh() {
%s
    }

    /** Cập nhật mốc thời gian sửa đổi nếu bảng có cột tương ứng. */
    @jakarta.persistence.PreUpdate
    void capNhatMocThoiGian() {
        if (this.ngayCapNhat != null) {
            this.ngayCapNhat = java.time.LocalDateTime.now();
        }
    }
""" % "\n".join(lines)

    idx = src.rstrip().rfind("}")
    src = src[:idx] + hook + src[idx:]
    open(p, "w", encoding="utf-8").write(src)
    patch += 1

print("Đã bổ sung hook cho", patch, "entity")
