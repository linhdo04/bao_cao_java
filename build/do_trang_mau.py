# -*- coding: utf-8 -*-
"""Đo số trang cho mục lục của báo cáo dựng theo mẫu.

Đọc bản textdump của PDF, xác định:
  * trang bắt đầu phần thân (sau DANH MỤC VIẾT TẮT);
  * số trang La Mã của các mục ở phần đầu;
  * số trang của từng tiêu đề mục trong thân bài;
  * số trang của từng Hình N và Bảng N.
Ghi kết quả vào build/trang_mau.json.
"""
import json
import os
import re
import sys

PDF_TEXT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/t2.txt"
RA = "build/trang_mau.json"

SO_LA_MA = [(1, "i"), (2, "ii"), (3, "iii"), (4, "iv"), (5, "v"), (6, "vi"),
            (7, "vii"), (8, "viii"), (9, "ix"), (10, "x"), (11, "xi")]

DAU = ["NHIỆM VỤ THIẾT KẾ", "LỜI CẢM ƠN",
       "NHẬN XÉT CỦA GIÁO VIÊN HƯỚNG DẪN", "MỤC LỤC NỘI DUNG",
       "MỤC LỤC HÌNH ẢNH", "MỤC LỤC BẢNG", "DANH MỤC VIẾT TẮT"]


def doc_trang(path):
    raw = re.split(r"===PAGE (\d+)===", open(path, encoding="utf-8").read())
    return {int(raw[i]): raw[i + 1] for i in range(1, len(raw), 2)}


def chuan(s):
    return re.sub(r"\s+", " ", s).strip()


def main():
    trang = doc_trang(PDF_TEXT)
    tong = max(trang)
    noi = {n: chuan(trang[n]) for n in trang}

    # trang cuối của khối danh mục (trang chứa DANH MỤC VIẾT TẮT)
    trang_danh_muc = max(n for n in noi
                         if "DANH MỤC VIẾT TẮT" in noi[n] or
                         "MỤC LỤC BẢNG" in noi[n])
    dau_than = trang_danh_muc + 1
    lech = dau_than - 1          # trang pdf - lech = số trang in

    ket_qua, thieu = {}, []

    # ---- phần đầu: dùng số La Mã
    # Phải so với DÒNG ĐẦU của trang: tên mục cũng xuất hiện như một dòng
    # trong chính trang mục lục, nếu so cả trang sẽ bắt nhầm trang mục lục.
    for n in range(1, dau_than):
        dong = [chuan(l) for l in trang[n].splitlines() if l.strip()]
        dau_trang = " ".join(dong[:6])
        # Trang mục lục có rất nhiều dòng chấm dẫn trang; trên đó tên mục
        # cũng xuất hiện như một dòng, nên chỉ nhận khi nó nằm ở ĐẦU trang.
        la_muc_luc = sum(1 for l in dong if l.count("....") >= 3) >= 5
        for ten in DAU:
            if ten not in ket_qua and ten in dau_trang:
                if la_muc_luc and not (dong and dong[0].startswith(ten)):
                    continue
                # trang pdf 1 là bìa (không đánh số) nên trang pdf 2 ứng với i
                i = n - 2
                ket_qua[ten] = SO_LA_MA[i][1] if 0 <= i < len(SO_LA_MA) else str(n)

    # ---- tiêu đề mục trong thân bài
    sys.path.insert(0, "build")
    from make_bao_cao_mau import thu_thap
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        muc, hinh, bang = thu_thap()

    for cap, ten in muc:
        key = chuan(ten)
        tim = None
        for n in range(dau_than, tong + 1):
            if key in noi[n]:
                tim = n
                break
        if tim is None:
            # tiêu đề có thể bị ngắt dòng — thử khớp phần đầu
            for n in range(dau_than, tong + 1):
                if chuan(key[:40]) in noi[n]:
                    tim = n
                    break
        if tim is None:
            thieu.append(ten)
        else:
            ket_qua[ten] = str(tim - lech)

    # ---- hình và bảng
    for so, ten in hinh:
        key = chuan("Hình %d:" % so)
        tim = next((n for n in range(dau_than, tong + 1)
                    if key in noi[n]), None)
        if tim is None:
            thieu.append("Hình %d" % so)
        else:
            ket_qua["H:%d" % so] = str(tim - lech)

    for so, ten in bang:
        key = chuan("Bảng %d:" % so)
        tim = next((n for n in range(dau_than, tong + 1)
                    if key in noi[n]), None)
        if tim is None:
            thieu.append("Bảng %d" % so)
        else:
            ket_qua["B:%d" % so] = str(tim - lech)

    json.dump(ket_qua, open(RA, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, sort_keys=True)
    print("trang danh mục cuối (pdf):", trang_danh_muc,
          "| thân bài bắt đầu (pdf):", dau_than, "| tổng trang:", tong)
    print("gán:", len(ket_qua), "| thiếu:", len(thieu))
    if thieu:
        print("  thiếu:", thieu[:12])
    for k in ["NHIỆM VỤ THIẾT KẾ", "LỜI CẢM ƠN", "MỤC LỤC NỘI DUNG",
              "CHƯƠNG 1: GIỚI THIỆU", "CHƯƠNG 2: BÀI TOÁN QUẢN LÝ CỬA HÀNG TRÀ",
              "CHƯƠNG 3: KẾT QUẢ ĐẠT ĐƯỢC",
              "CHƯƠNG 4: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN",
              "TÀI LIỆU THAM KHẢO"]:
        print("  %-45s -> %s" % (k[:45], ket_qua.get(k)))


if __name__ == "__main__":
    main()
