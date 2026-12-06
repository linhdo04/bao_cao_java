# -*- coding: utf-8 -*-
"""Chương 3 - Phân tích và thiết kế hệ thống."""
import json
from docx.shared import Pt, Cm
from docx_lib import (P, RICH, BULLETS, H, TABLE, FIGURE, CAPTION, CODE,
                      NOTE_BOX)

def doc_tu_dien():
    with open("build/tu_dien_du_lieu.json", encoding="utf-8") as f:
        return json.load(f)


def chuong_3(doc):
    H(doc, "CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG", level=1,
      page_break_before=True)

    # ------------------------------------------------------------------
    H(doc, "3.1. Khảo sát hiện trạng và xác định yêu cầu", level=2)
    P(doc, "Trước khi thiết kế cơ sở dữ liệu, cần trả lời một câu hỏi thực tế: "
           "một cửa hàng trà quy mô nhỏ và vừa đang quản lý việc bán hàng "
           "bằng cách nào, và cách làm đó hỏng ở đâu. Phần khảo sát dưới đây "
           "tổng hợp từ việc tìm hiểu quy trình bán trà đóng gói sẵn tại một "
           "số cửa hàng và các trang bán trà trực tuyến đang vận hành, không "
           "phải một cuộc điều tra định lượng.")
    P(doc, "Cách làm phổ biến hiện nay là quản lý đơn hàng trên bảng tính. "
           "Mỗi khi khách đặt, nhân viên mở một tệp Excel, thêm một dòng cho "
           "đơn mới, rồi trừ số lượng tồn bằng tay ở một tệp khác. Cách làm "
           "này chịu được vài chục đơn mỗi tháng nhưng bắt đầu vỡ khi số đơn "
           "tăng, vì ba lý do mang tính kỹ thuật chứ không phải do nhân viên "
           "kém cẩn thận.")
    P(doc, "Thứ nhất, bảng tính không có ràng buộc toàn vẹn. Ô giá có thể "
           "chứa chữ, ô số lượng có thể để trống, và không có gì ngăn một "
           "dòng chi tiết đơn hàng trỏ tới một sản phẩm đã bị xoá khỏi danh "
           "mục. Sai sót chỉ lộ ra khi đối soát cuối tháng, lúc đó đã quá "
           "muộn để truy ngược xem ai nhập sai.")
    P(doc, "Thứ hai, bảng tính lưu trạng thái hiện tại chứ không lưu lịch sử. "
           "Khi một đơn từ “chờ xác nhận” chuyển sang “đang giao”, dòng cũ bị "
           "ghi đè. Không ai trả lời được câu hỏi đơn này đã đi qua những "
           "trạng thái nào, ai đổi, đổi lúc nào – trong khi đây chính là "
           "thông tin khách hàng hỏi nhiều nhất khi gọi điện.")
    P(doc, "Thứ ba, cùng một sản phẩm được nhân bản thành nhiều dòng. Trà "
           "Ô Long Cao Sơn bán dạng túi lọc hộp 25 gói, dạng lá rời 100 gram "
           "và dạng hộp quà. Nếu mỗi quy cách là một dòng sản phẩm riêng, thì "
           "tên, mô tả, xuất xứ, hướng dẫn pha bị lặp ba lần; sửa mô tả một "
           "lần phải sửa ba chỗ, và bài viết giới thiệu sản phẩm không biết "
           "nên liên kết tới dòng nào.")
    P(doc, "Từ ba điểm hỏng này, yêu cầu đối với cơ sở dữ liệu trở nên rõ "
           "ràng: phải có ràng buộc khai báo được ở mức CSDL chứ không chỉ ở "
           "mức giao diện; phải lưu lịch sử trạng thái như một thực thể riêng; "
           "và phải tách phần thông tin dùng chung của sản phẩm khỏi phần quy "
           "cách đóng gói – tức tách thành hai bảng có quan hệ một-nhiều.")

    # ------------------------------------------------------------------
    H(doc, "3.2. Tác nhân và biểu đồ use case", level=2)
    P(doc, "Hệ thống có ba tác nhân, phân biệt theo phạm vi dữ liệu được "
           "phép đọc và ghi chứ không chỉ theo giao diện họ nhìn thấy.")
    TABLE(doc, ["Tác nhân", "Mô tả", "Quyền hạn chính"],
          [["Khách hàng",
            "Người mua hàng, có thể chưa có tài khoản (mua với tư cách khách "
            "vãng lai, giỏ hàng gắn với phiên làm việc) hoặc đã có tài khoản",
            "Xem giới thiệu, tìm kiếm và lọc sản phẩm, xem chi tiết, quản lý "
            "giỏ hàng, đặt hàng, đánh giá sản phẩm đã mua, quản lý hồ sơ và "
            "sổ địa chỉ, xem lịch sử và huỷ đơn của mình"],
           ["Nhân viên",
            "Người vận hành hằng ngày: xử lý đơn, cập nhật sản phẩm, nhập "
            "kho, đăng bài",
            "Quản lý đơn hàng, quản lý sản phẩm và danh mục, lập phiếu nhập "
            "và theo dõi tồn kho, quản lý bài viết, quản lý mã giảm giá"],
           ["Quản trị viên",
            "Người chịu trách nhiệm về hệ thống và số liệu tổng hợp",
            "Toàn bộ quyền của nhân viên, thêm quyền quản lý người dùng và "
            "phân quyền, xem thống kê doanh thu, xem nhật ký hệ thống"]],
          [3.0, 5.4, 6.6], size=10,
          align_cols=["l", "l", "l"],
          caption="Bảng 3.1. Các tác nhân của hệ thống")

    P(doc, "Biểu đồ use case tổng quát (Hình 3.1) trình bày mười lăm chức "
           "năng chính và đường liên kết tới tác nhân được phép dùng chức "
           "năng đó. Cách bố trí theo lưới bốn cột giúp biểu đồ vẫn đọc được "
           "khi in ở khổ A4, điều mà bố cục một hàng ngang thường không làm "
           "được với số lượng use case cỡ này.")
    FIGURE(doc, "figures/hinh_3_1_usecase.png",
           "Hình 3.1. Biểu đồ use case tổng quát của hệ thống", width_cm=15.6)

    # ------------------------------------------------------------------
    H(doc, "3.3. Sơ đồ phân cấp chức năng", level=2)
    P(doc, "Sơ đồ phân cấp chức năng (Hình 3.2) chia hệ thống thành ba nhóm "
           "theo tác nhân, mỗi nhóm gồm các chức năng lá. Cách chia này phản "
           "ánh trực tiếp cấu trúc bảng vai trò trong CSDL: mỗi nhánh tương "
           "ứng một giá trị của cột ma_vai_tro, và việc phân quyền ở tầng ứng "
           "dụng chỉ là ánh xạ từ nhánh đó sang danh sách đường dẫn được phép "
           "truy cập.")
    FIGURE(doc, "figures/hinh_1_1_phan_cap_chuc_nang.png",
           "Hình 3.2. Sơ đồ phân cấp chức năng của hệ thống", width_cm=15.4)

    # ------------------------------------------------------------------
    H(doc, "3.4. Yêu cầu chức năng và phi chức năng", level=2)
    H(doc, "3.4.1. Yêu cầu chức năng", level=3)
    P(doc, "Bảng 3.2 liệt kê các yêu cầu chức năng theo nhóm, kèm dữ liệu mà "
           "chức năng đó đọc hoặc ghi. Cột cuối cùng là căn cứ để kiểm tra "
           "tính đầy đủ của thiết kế CSDL ở mục 3.6: mọi yêu cầu phải quy "
           "được về ít nhất một bảng.")
    TABLE(doc, ["Mã", "Yêu cầu chức năng", "Dữ liệu liên quan"],
          [["CN-01", "Xem trang giới thiệu thương hiệu, câu chuyện vùng trà",
            "bai_viet, danh_muc_bai_viet"],
           ["CN-02", "Tìm kiếm sản phẩm theo tên và mô tả; lọc theo danh mục, "
            "thương hiệu, khoảng giá; sắp xếp",
            "san_pham, danh_muc, thuong_hieu, bien_the_san_pham"],
           ["CN-03", "Xem chi tiết sản phẩm: nhiều ảnh, thông số, các quy cách "
            "kèm giá và tồn kho, đánh giá đã duyệt",
            "san_pham, hinh_anh_san_pham, bien_the_san_pham, danh_gia"],
           ["CN-04", "Thêm, sửa số lượng, xoá sản phẩm trong giỏ; giỏ tồn tại "
            "cả với khách chưa đăng nhập",
            "gio_hang, chi_tiet_gio_hang"],
           ["CN-05", "Đặt hàng: nhập người nhận, chọn địa chỉ đã lưu, áp mã "
            "giảm giá, chọn phương thức thanh toán",
            "don_hang, chi_tiet_don_hang, ma_giam_gia, dia_chi_giao_hang"],
           ["CN-06", "Tra cứu đơn hàng bằng mã đơn, xem dòng thời gian trạng "
            "thái", "don_hang, lich_su_trang_thai_don_hang"],
           ["CN-07", "Đánh giá sản phẩm đã mua; đánh giá chờ duyệt trước khi "
            "hiển thị", "danh_gia, san_pham"],
           ["CN-08", "Quản lý hồ sơ cá nhân, đổi mật khẩu, sổ địa chỉ nhận hàng",
            "nguoi_dung, dia_chi_giao_hang"],
           ["CN-09", "Xem lịch sử đơn và huỷ đơn khi còn ở trạng thái cho phép",
            "don_hang, lich_su_trang_thai_don_hang"],
           ["CN-10", "Nhân viên đổi trạng thái đơn theo luồng nghiệp vụ, ghi "
            "nhận thanh toán", "don_hang, lich_su_trang_thai_don_hang"],
           ["CN-11", "Quản lý sản phẩm, biến thể, ảnh, danh mục, thương hiệu",
            "san_pham, bien_the_san_pham, hinh_anh_san_pham, danh_muc, "
            "thuong_hieu"],
           ["CN-12", "Lập phiếu nhập hàng từ nhà cung cấp, cộng tồn kho",
            "phieu_nhap, chi_tiet_phieu_nhap, nha_cung_cap, bien_the_san_pham"],
           ["CN-13", "Đăng và ẩn bài viết giới thiệu theo danh mục bài viết",
            "bai_viet, danh_muc_bai_viet"],
           ["CN-14", "Thống kê doanh thu theo tháng, sản phẩm bán chạy, doanh "
            "thu theo danh mục, cảnh báo tồn kho thấp",
            "don_hang, chi_tiet_don_hang, bien_the_san_pham"],
           ["CN-15", "Quản lý người dùng, khoá tài khoản, phân quyền; xem nhật "
            "ký thao tác", "nguoi_dung, vai_tro, nhat_ky_he_thong"]],
          [1.6, 8.2, 5.2], size=9.5,
          align_cols=["c", "l", "l"],
          caption="Bảng 3.2. Danh sách yêu cầu chức năng")

    H(doc, "3.4.2. Yêu cầu phi chức năng", level=3)
    P(doc, "Các yêu cầu phi chức năng dưới đây không quyết định bảng nào "
           "được tạo, nhưng quyết định cách tạo: kiểu dữ liệu, chỉ mục, và "
           "ràng buộc.")
    TABLE(doc, ["Mã", "Yêu cầu", "Ảnh hưởng tới thiết kế CSDL"],
          [["PC-01", "Mọi văn bản tiếng Việt phải lưu và hiển thị đúng dấu",
            "Toàn bộ bảng dùng bảng mã utf8mb4, đối chiếu "
            "utf8mb4_unicode_ci"],
           ["PC-02", "Không được bán quá số lượng tồn kho",
            "Cột so_luong_ton có CHECK >= 0; tầng ứng dụng kiểm tra trước khi "
            "trừ, và thao tác trừ nằm trong một giao dịch"],
           ["PC-03", "Tổng tiền đơn hàng phải luôn khớp với các thành phần",
            "Ràng buộc CHECK biểu thức ck_don_hang_cong_thuc ở mức bảng"],
           ["PC-04", "Thành tiền từng dòng phải bằng số lượng nhân đơn giá, "
            "không cho phép ghi sai",
            "Cột sinh tự động thanh_tien (GENERATED ALWAYS AS ... STORED) ở "
            "hai bảng chi tiết"],
           ["PC-05", "Tra cứu sản phẩm theo từ khoá phải nhanh trên vài nghìn "
            "bản ghi", "Chỉ mục FULLTEXT trên san_pham(ten_san_pham, "
            "mo_ta_ngan) và bai_viet(tieu_de, tom_tat)"],
           ["PC-06", "Giá bán không được âm hoặc bằng không; giá khuyến mại "
            "phải nhỏ hơn giá niêm yết",
            "Hai CHECK riêng trên bien_the_san_pham"],
           ["PC-07", "Mã giảm giá dạng phần trăm không vượt quá 100% và không "
            "dùng quá số lượt phát hành",
            "CHECK ck_mgg_phan_tram và ck_mgg_so_luong"],
           ["PC-08", "Xoá một đơn hàng phải xoá chi tiết và lịch sử của nó, "
            "nhưng không được làm mất dữ liệu sản phẩm đang bán",
            "Khoá ngoại ON DELETE CASCADE cho bảng con, RESTRICT cho tham "
            "chiếu tới sản phẩm"],
           ["PC-09", "Người dùng bị xoá thì đơn hàng cũ vẫn phải giữ lại để "
            "đối soát", "don_hang.nguoi_dung_id cho phép NULL, ON DELETE SET "
            "NULL"],
           ["PC-10", "Mỗi người dùng chỉ có một giỏ hàng; mỗi khách vãng lai "
            "chỉ có một giỏ theo phiên",
            "Hai ràng buộc UNIQUE trên gio_hang(nguoi_dung_id) và "
            "gio_hang(ma_phien)"]],
          [1.6, 6.4, 7.0], size=9.5,
          align_cols=["c", "l", "l"],
          caption="Bảng 3.3. Yêu cầu phi chức năng và ảnh hưởng tới thiết kế")

    # ------------------------------------------------------------------
    H(doc, "3.5. Thiết kế cơ sở dữ liệu", level=2)
    H(doc, "3.5.1. Mô hình thực thể - liên kết", level=3)
    P(doc, "Từ 15 yêu cầu chức năng ở Bảng 3.2, bước đầu tiên là nhận diện "
           "thực thể. Nguyên tắc áp dụng là: một thực thể xuất hiện khi nó có "
           "vòng đời riêng và có thuộc tính riêng cần lưu; một thuộc tính "
           "được tách thành bảng riêng khi nó có thể có nhiều giá trị cho cùng "
           "một bản ghi, hoặc khi nó được tham chiếu từ nơi khác.")
    P(doc, "Áp dụng nguyên tắc đó cho thấy vài chỗ dễ nhầm. Ví dụ, “quy cách "
           "đóng gói” ban đầu được nghĩ là thuộc tính của sản phẩm. Nhưng nó "
           "có giá riêng, tồn kho riêng, mã SKU riêng và được tham chiếu từ "
           "chi tiết đơn hàng, chi tiết giỏ hàng, chi tiết phiếu nhập – bốn "
           "nơi. Vì vậy nó phải là thực thể BienTheSanPham. Ngược lại, “địa "
           "chỉ giao hàng” có vòng đời riêng (khách lưu nhiều địa chỉ, đặt một "
           "làm mặc định) nên cũng tách thành bảng, chứ không nhúng vào đơn "
           "hàng; tuy vậy đơn hàng vẫn phải chép lại nội dung địa chỉ tại thời "
           "điểm đặt, vì địa chỉ trong sổ có thể bị sửa hoặc xoá về sau.")
    P(doc, "Kết quả là 23 thực thể, chia thành bốn nhóm chức năng. Hình 3.3 "
           "trình bày mô hình thực thể - liên kết đầy đủ với khoá chính gạch "
           "chân, khoá ngoại in nghiêng, và bốn nhóm được tô màu khác nhau để "
           "dễ theo dõi đường liên kết.")
    FIGURE(doc, "figures/hinh_3_2_mo_hinh_quan_he.png",
           "Hình 3.3. Mô hình thực thể - liên kết của hệ thống (23 thực thể)",
           width_cm=16.0)

    H(doc, "3.5.2. Quy tắc chuyển mô hình ER sang mô hình quan hệ", level=3)
    P(doc, "Việc chuyển đổi tuân theo các quy tắc chuẩn, nhưng có ba chỗ được "
           "xử lý khác mặc định vì lý do nghiệp vụ. Bảng 3.4 ghi lại quy tắc "
           "áp dụng và trường hợp cụ thể trong đề tài.")
    TABLE(doc, ["Quy tắc", "Áp dụng trong đề tài"],
          [["Thực thể mạnh thành một bảng, khoá chính là khoá đại diện",
            "21 bảng dùng khoá chính là số nguyên tự tăng; riêng các bảng "
            "danh mục nhỏ (vai_tro, danh_muc, thuong_hieu, danh_muc_bai_viet, "
            "nha_cung_cap, ma_giam_gia) dùng INT UNSIGNED thay vì BIGINT để "
            "tiết kiệm không gian chỉ mục"],
           ["Quan hệ 1-nhiều: đặt khoá ngoại ở phía nhiều",
            "san_pham.danh_muc_id, bien_the_san_pham.san_pham_id, "
            "chi_tiet_don_hang.don_hang_id, hinh_anh_san_pham.san_pham_id"],
           ["Quan hệ nhiều-nhiều: tạo bảng trung gian",
            "Không phát sinh quan hệ nhiều-nhiều thuần tuý. Trường hợp gần "
            "nhất là đánh giá (người dùng - sản phẩm) nhưng bảng danh_gia "
            "mang thêm thuộc tính riêng (điểm, tiêu đề, nội dung, trạng "
            "thái) nên được thiết kế như thực thể độc lập có hai khoá ngoại"],
           ["Quan hệ 1-1: đặt khoá ngoại kèm UNIQUE ở một phía",
            "gio_hang.nguoi_dung_id có UNIQUE, bảo đảm mỗi người dùng chỉ một "
            "giỏ; gio_hang.ma_phien cũng có UNIQUE cho khách vãng lai"],
           ["Quan hệ đệ quy: khoá ngoại trỏ về chính bảng",
            "danh_muc.danh_muc_cha_id cho phép cây danh mục hai cấp; ràng buộc "
            "ON DELETE SET NULL để xoá danh mục cha không kéo theo danh mục "
            "con"],
           ["Thuộc tính đa trị: tách bảng",
            "hinh_anh_san_pham (nhiều ảnh cho một sản phẩm), "
            "dia_chi_giao_hang (nhiều địa chỉ cho một người dùng)"],
           ["Thuộc tính phức hợp: tách thành nhiều cột",
            "Địa chỉ được tách thành tinh_thanh, quan_huyen, phuong_xa, "
            "dia_chi_chi_tiet thay vì một cột văn bản, để sau này lọc theo "
            "tỉnh thành"],
           ["Quan hệ có thuộc tính riêng: nâng thành thực thể",
            "lich_su_trang_thai_don_hang mang thêm thời điểm, người thực hiện "
            "và ghi chú; chi_tiet_don_hang mang số lượng và đơn giá chụp tại "
            "thời điểm mua"]],
          [6.0, 9.0], size=9.5,
          align_cols=["l", "l"],
          caption="Bảng 3.4. Quy tắc chuyển đổi ER sang mô hình quan hệ")

    P(doc, "Hai quyết định thiết kế trong bảng trên đáng được giải thích kỹ "
           "vì chúng ảnh hưởng trực tiếp tới tính đúng đắn của dữ liệu lịch "
           "sử.")
    P(doc, "Quyết định thứ nhất: chi_tiet_don_hang chép lại ten_san_pham, "
           "ten_bien_the, ma_sku và don_gia dù những giá trị này đã có ở bảng "
           "sản phẩm. Đây là chủ ý, không phải lặp thừa. Nếu chỉ lưu "
           "bien_the_id rồi truy vấn ngược để lấy tên và giá, thì khi cửa "
           "hàng đổi giá hoặc đổi tên sản phẩm, mọi hoá đơn cũ sẽ hiển thị "
           "theo giá mới – sai lệch sổ sách ở mức không thể chấp nhận. Việc "
           "chép lại tạo ra một ảnh chụp bất biến của giao dịch.")
    P(doc, "Quyết định thứ hai: don_hang.nguoi_dung_id cho phép NULL. Yêu cầu "
           "CN-04 nói giỏ hàng phải dùng được với khách chưa đăng nhập, và "
           "yêu cầu PC-09 nói xoá người dùng không được làm mất đơn cũ. Hai "
           "yêu cầu này dẫn tới cùng một kết luận: đơn hàng phải tồn tại độc "
           "lập với tài khoản. Thay vào đó, thông tin người nhận được lưu "
           "trực tiếp trong đơn (ten_nguoi_nhan, so_dien_thoai_nhan, "
           "dia_chi_giao), nên một đơn hàng luôn tự đủ thông tin để giao.")

    H(doc, "3.5.3. Chuẩn hoá và biện luận phi chuẩn hoá", level=3)
    P(doc, "Mô hình đạt dạng chuẩn ba (3NF) ở phần lớn các bảng. Kiểm tra "
           "được thực hiện bằng cách xét từng phụ thuộc hàm không tầm thường "
           "trong mỗi bảng: mọi thuộc tính không khoá phải phụ thuộc đầy đủ "
           "vào toàn bộ khoá chính và không phụ thuộc bắc cầu qua thuộc tính "
           "không khoá khác.")
    P(doc, "Ví dụ với bảng chi_tiet_don_hang: khoá chính là id, nhưng khoá "
           "ứng viên là (don_hang_id, bien_the_id). Các thuộc tính so_luong, "
           "don_gia phụ thuộc vào cặp khoá này. Thuộc tính ten_san_pham và "
           "ma_sku về mặt lý thuyết phụ thuộc vào bien_the_id chứ không phụ "
           "thuộc vào don_hang_id – đây là vi phạm 3NF có chủ ý, đã giải thích "
           "ở trên. Tương tự với thanh_tien: nó là hàm của so_luong và "
           "don_gia, tức phụ thuộc bắc cầu, nhưng được giữ lại dưới dạng cột "
           "sinh tự động vì CSDL tự tính, không cho phép ghi sai, và tránh "
           "phải nhân lại trong mọi truy vấn báo cáo.")
    P(doc, "Bảng 3.5 tổng hợp các trường hợp phi chuẩn hoá có chủ ý kèm lý do "
           "và cách kiểm soát rủi ro.")
    TABLE(doc, ["Vị trí", "Dữ liệu lặp", "Lý do giữ", "Cách kiểm soát"],
          [["chi_tiet_don_hang", "ten_san_pham, ten_bien_the, ma_sku, don_gia",
            "Bảo toàn hoá đơn lịch sử khi sản phẩm đổi tên hoặc đổi giá",
            "Không có giao diện nào cho sửa các cột này; chỉ ghi một lần khi "
            "tạo đơn"],
           ["chi_tiet_don_hang.thanh_tien", "so_luong × don_gia",
            "Tránh tính lặp trong báo cáo; bảo đảm không lệch số",
            "Cột GENERATED ALWAYS AS ... STORED, CSDL tự tính, không nhận "
            "giá trị chèn vào"],
           ["chi_tiet_phieu_nhap.thanh_tien", "so_luong × don_gia",
            "Như trên", "Cột sinh tự động"],
           ["don_hang", "ten_nguoi_nhan, so_dien_thoai_nhan, dia_chi_giao",
            "Đơn phải tự đủ thông tin giao hàng, kể cả khi sổ địa chỉ bị sửa",
            "Chép tại thời điểm đặt hàng, không đồng bộ ngược"],
           ["san_pham.diem_danh_gia", "trung bình cột danh_gia.diem",
            "Hiển thị điểm trên danh sách sản phẩm mà không cần JOIN",
            "Chỉ cập nhật qua một hàm duy nhất trong tầng dịch vụ, gọi lại "
            "sau mỗi lần duyệt hoặc xoá đánh giá"],
           ["ma_giam_gia.da_su_dung", "số dòng don_hang dùng mã đó",
            "Kiểm tra nhanh số lượt còn lại khi khách áp mã",
            "Tăng trong cùng giao dịch tạo đơn; có CHECK da_su_dung <= "
            "so_luong để CSDL chặn vượt"]],
          [3.4, 3.6, 4.2, 3.8], size=9.5,
          align_cols=["l", "l", "l", "l"],
          caption="Bảng 3.5. Các trường hợp phi chuẩn hoá có chủ ý")

    # ------------------------------------------------------------------
    H(doc, "3.6. Từ điển dữ liệu", level=2)
    P(doc, "Mục này trình bày chi tiết 23 bảng với tổng cộng 214 cột. Với mỗi "
           "bảng, một đoạn văn nêu mục đích và những ràng buộc đáng chú ý, "
           "theo sau là bảng liệt kê từng cột: tên, kiểu dữ liệu, cho phép "
           "NULL hay không, vai trò khoá, và ghi chú. Ký hiệu ở cột khoá: PK "
           "là khoá chính, FK là khoá ngoại, UQ là ràng buộc duy nhất, GEN là "
           "cột sinh tự động.")

    td = doc_tu_dien()
    phan = [
        ("3.6.1. Nhóm bảng người dùng và phân quyền",
         ["vai_tro", "nguoi_dung", "dia_chi_giao_hang"]),
        ("3.6.2. Nhóm bảng danh mục và sản phẩm",
         ["thuong_hieu", "danh_muc", "san_pham", "hinh_anh_san_pham",
          "bien_the_san_pham"]),
        ("3.6.3. Nhóm bảng kho và nhà cung cấp",
         ["nha_cung_cap", "phieu_nhap", "chi_tiet_phieu_nhap"]),
        ("3.6.4. Nhóm bảng bán hàng",
         ["gio_hang", "chi_tiet_gio_hang", "ma_giam_gia", "don_hang",
          "chi_tiet_don_hang", "lich_su_trang_thai_don_hang", "danh_gia"]),
        ("3.6.5. Nhóm bảng nội dung và hệ thống",
         ["danh_muc_bai_viet", "bai_viet", "lien_he", "nhat_ky_he_thong",
          "anh_giao_dien"]),
    ]

    giai_thich = {
        "vai_tro": "Bảng chỉ có ba dòng nhưng là gốc của toàn bộ cơ chế phân "
                   "quyền. Cột ma_vai_tro là ràng buộc duy nhất và được dùng "
                   "làm tiền tố quyền trong Spring Security (ROLE_ADMIN, "
                   "ROLE_NHANVIEN, ROLE_KHACHHANG).",
        "nguoi_dung": "Bảng trung tâm của nhóm người dùng. Cột mat_khau lưu "
                      "chuỗi băm BCrypt độ dài 60 ký tự, không bao giờ lưu "
                      "mật khẩu gốc. Cột email có UNIQUE và là tên đăng nhập. "
                      "Ràng buộc ck_nguoi_dung_sdt kiểm tra số điện thoại "
                      "khớp mẫu ^0[0-9]{9,10}$ ngay ở mức CSDL, nên dữ liệu "
                      "rác từ mọi nguồn đều bị chặn. Cột vai_tro_id dùng ON "
                      "DELETE RESTRICT: không xoá được vai trò còn người dùng.",
        "dia_chi_giao_hang": "Sổ địa chỉ của khách. Cờ la_mac_dinh đánh dấu "
                             "địa chỉ mặc định; tầng ứng dụng bảo đảm chỉ một "
                             "địa chỉ mặc định cho mỗi người dùng bằng cách "
                             "bỏ cờ ở tất cả các dòng khác trước khi đặt cờ "
                             "mới, trong cùng một giao dịch.",
        "thuong_hieu": "Ba thương hiệu trà trong hệ thống. Cột slug dùng cho "
                       "đường dẫn thân thiện, logo_url trỏ tới tệp trong "
                       "thư mục tĩnh.",
        "danh_muc": "Cây danh mục hai cấp nhờ khoá ngoại tự tham chiếu "
                    "danh_muc_cha_id. Ràng buộc ON DELETE SET NULL cho phép "
                    "xoá danh mục cha mà không xoá danh mục con; cột thu_tu "
                    "quyết định thứ tự hiển thị trên menu.",
        "san_pham": "Bảng mô tả phần thông tin dùng chung của sản phẩm, không "
                    "chứa giá bán và tồn kho – hai thứ đó nằm ở bảng biến "
                    "thể. Cột gia_niem_yet là giá tham chiếu để hiển thị "
                    "“giá gốc” khi có khuyến mại. Cột diem_danh_gia lưu giá "
                    "trị trung bình đã tính sẵn, có CHECK trong khoảng 0 đến "
                    "5. Chỉ mục FULLTEXT trên hai cột ten_san_pham và "
                    "mo_ta_ngan phục vụ tìm kiếm từ khoá.",
        "hinh_anh_san_pham": "Mỗi sản phẩm có nhiều ảnh. Cờ la_anh_chinh xác "
                             "định ảnh đại diện hiển thị ở danh sách; cột "
                             "thu_tu sắp xếp thư viện ảnh ở trang chi tiết.",
        "bien_the_san_pham": "Đây là bảng chịu tải chính của nghiệp vụ bán "
                             "hàng: mỗi dòng là một quy cách đóng gói cụ thể "
                             "với mã SKU, giá bán, giá khuyến mại và số lượng "
                             "tồn riêng. Ràng buộc ck_bien_the_gia_km bảo "
                             "đảm giá khuyến mại luôn nhỏ hơn giá bán và lớn "
                             "hơn 0, nên không thể tạo ra khuyến mại vô lý. "
                             "Bốn bảng chi tiết đều tham chiếu tới đây với ON "
                             "DELETE RESTRICT, nghĩa là không xoá được một "
                             "biến thể đã từng phát sinh giao dịch.",
        "nha_cung_cap": "Nhà cung cấp trà, lưu mã số thuế và người liên hệ. "
                        "Được tham chiếu bởi phiếu nhập với ON DELETE RESTRICT.",
        "phieu_nhap": "Chứng từ nhập kho. Cột tong_tien lưu tổng giá trị lô "
                      "hàng; trạng thái đi theo NHAP, DA_DUYET, HUY. Khi "
                      "phiếu được duyệt, tầng ứng dụng cộng số lượng vào "
                      "bien_the_san_pham.so_luong_ton.",
        "chi_tiet_phieu_nhap": "Chi tiết từng mặt hàng trong phiếu nhập. Cột "
                               "thanh_tien là cột sinh tự động bằng so_luong "
                               "nhân don_gia, do CSDL tính nên không thể "
                               "lệch.",
        "gio_hang": "Hai ràng buộc UNIQUE giải quyết hai tình hu���ng khác "
                    "nhau: nguoi_dung_id cho người đã đăng nhập, ma_phien "
                    "cho khách vãng lai. Hai cột đều cho phép NULL, và một "
                    "CHECK kiểu “đúng một trong hai khác NULL” không khai "
                    "báo được vì MySQL không cho CHECK tham chiếu cột có "
                    "hành động tham chiếu; ràng buộc này do tầng ứng dụng "
                    "bảo đảm.",
        "chi_tiet_gio_hang": "Một dòng cho mỗi biến thể trong giỏ. Ràng buộc "
                             "UNIQUE trên cặp (gio_hang_id, bien_the_id) "
                             "khiến thao tác thêm trùng sản phẩm phải cộng "
                             "dồn số lượng thay vì tạo dòng mới.",
        "ma_giam_gia": "Mã khuyến mại với hai loại giảm: PHAN_TRAM và "
                       "SO_TIEN. Bốn ràng buộc CHECK kiểm tra ngày kết thúc "
                       "sau ngày bắt đầu, giá trị dương, phần trăm không "
                       "vượt 100, và số lượt đã dùng không vượt số lượt "
                       "phát hành (trừ trường hợp so_luong bằng 0 nghĩa là "
                       "không giới hạn).",
        "don_hang": "Bảng trung tâm của nghiệp vụ bán hàng. Ràng buộc quan "
                    "trọng nhất là ck_don_hang_cong_thuc, một CHECK biểu "
                    "thức ở mức bảng: tong_thanh_toan phải bằng tong_tien_hang "
                    "trừ tien_giam_gia cộng phi_van_chuyen. Nhờ ràng buộc "
                    "này, không một đường ghi nào – kể cả thao tác tay trên "
                    "công cụ quản trị CSDL – tạo ra được đơn hàng có tổng "
                    "tiền sai. Cột nguoi_dung_id cho phép NULL để giữ đơn của "
                    "khách vãng lai và đơn của người dùng đã bị xoá.",
        "chi_tiet_don_hang": "Ảnh chụp các mặt hàng tại thời điểm mua, kèm "
                             "tên và giá đã chép lại. Ràng buộc ON DELETE "
                             "RESTRICT tới bien_the_san_pham ngăn việc xoá "
                             "biến thể còn nằm trong đơn.",
        "lich_su_trang_thai_don_hang": "Bảng giải quyết điểm hỏng thứ hai của "
                                       "cách làm bằng bảng tính: mỗi lần đổi "
                                       "trạng thái là một dòng mới, ghi lại "
                                       "trạng thái cũ, trạng thái mới, người "
                                       "thực hiện và thời điểm. Đây là dữ "
                                       "liệu chỉ ghi thêm, không sửa.",
        "danh_gia": "Đánh giá của khách cho sản phẩm đã mua. Cột diem có "
                    "CHECK trong khoảng 1 đến 5. Cột trang_thai đi theo "
                    "CHO_DUYET, DA_DUYET, TU_CHOI để nội dung không phù hợp "
                    "không hiện ra ngay. Khoá ngoại don_hang_id cho phép NULL "
                    "và ON DELETE SET NULL, vì đánh giá vẫn nên tồn tại dù "
                    "đơn hàng bị xoá.",
        "danh_muc_bai_viet": "Phân loại bài viết giới thiệu: câu chuyện "
                             "thương hiệu, kiến thức về trà, tin tức và ưu "
                             "đãi.",
        "bai_viet": "Nội dung giới thiệu. Cột slug dùng cho đường dẫn, "
                    "noi_dung lưu HTML. Chỉ mục FULLTEXT trên tieu_de và "
                    "tom_tat phục vụ tìm bài. Khoá ngoại tac_gia_id dùng ON "
                    "DELETE SET NULL để bài viết không mất khi tài khoản tác "
                    "giả bị xoá.",
        "lien_he": "Hộp thư liên hệ từ trang Liên hệ. Trạng thái đi theo MOI, "
                   "DA_PHAN_HOI, DA_DONG để nhân viên theo dõi việc xử lý.",
        "nhat_ky_he_thong": "Nhật ký thao tác quản trị: hành động, bảng tác "
                            "động, khoá chính bị tác động, dữ liệu cũ và "
                            "mới dưới dạng JSON, địa chỉ IP và thời gian. "
                            "Phục vụ truy vết khi cần biết ai đã sửa gì.",
    }

    so_bang = 6          # Bảng 3.1..3.5 đã dùng; từ điển chiếm 3.6..3.27
    for tieu_de, ds_bang in phan:
        H(doc, tieu_de, level=3)
        for ten in ds_bang:
            if ten not in td:
                continue
            info = td[ten]
            P(doc, info.get("mo_ta", ""))
            if ten in giai_thich:
                P(doc, giai_thich[ten])
            rows = []
            for c in info["cot"]:
                khoa = c.get("khoa", "") or ""
                if c.get("extra", "") and "GENERATED" in c.get("extra", "").upper():
                    khoa = (khoa + " GEN").strip()
                ghi = c.get("ghi_chu", "") or ""
                if c.get("mac_dinh", ""):
                    ghi = (ghi + "; mặc định " + c["mac_dinh"]).strip("; ")
                rows.append([c["ten"], c["kieu"], c.get("null", "Không"),
                             khoa, ghi])
            TABLE(doc, ["Cột", "Kiểu dữ liệu", "NULL", "Khoá", "Ghi chú"],
                  rows, [3.5, 3.5, 1.5, 1.6, 4.9], size=9,
                  align_cols=["l", "l", "c", "c", "l"],
                  caption="Bảng 3.%d. Cấu trúc bảng %s" % (so_bang, ten))
            so_bang += 1

    # ------------------------------------------------------------------
    H(doc, "3.7. Ràng buộc toàn vẹn và chỉ mục", level=2)
    P(doc, "Phần này tổng hợp ba cơ chế bảo vệ dữ liệu đã khai báo trong "
           "CSDL: khoá ngoại, ràng buộc CHECK và chỉ mục. Con số dưới đây lấy "
           "trực tiếp từ information_schema của CSDL đã tạo, không phải số "
           "liệu ước lượng.")
    TABLE(doc, ["Loại", "Số lượng", "Vai trò"],
          [["Bảng", "23", "Toàn bộ dùng engine InnoDB, bảng mã utf8mb4"],
           ["Cột", "214", "Trong đó 53 cột có giá trị mặc định"],
           ["Khoá ngoại", "26", "Bảo đảm tính tham chiếu giữa các bảng"],
           ["Ràng buộc CHECK", "24", "Kiểm tra miền giá trị và biểu thức "
            "nghiệp vụ ở mức CSDL"],
           ["Chỉ mục", "79", "Bao gồm khoá chính, duy nhất, thường và 2 chỉ "
            "mục FULLTEXT"],
           ["Cột sinh tự động", "2", "thanh_tien ở chi_tiet_don_hang và "
            "chi_tiet_phieu_nhap"]],
          [4.0, 2.6, 8.4], size=10,
          align_cols=["l", "c", "l"],
          caption="Bảng 3.29. Thống kê ràng buộc và chỉ mục của CSDL")

    H(doc, "3.7.1. Khoá ngoại", level=3)
    P(doc, "26 khoá ngoại được khai báo với hành động tham chiếu chọn theo "
           "ngữ nghĩa nghiệp vụ chứ không theo mặc định. Bảng 3.30 liệt kê "
           "toàn bộ, nhóm theo hành động xoá.")
    fk = [
        ["bai_viet", "tac_gia_id", "nguoi_dung", "SET NULL"],
        ["bai_viet", "danh_muc_bai_viet_id", "danh_muc_bai_viet", "SET NULL"],
        ["bien_the_san_pham", "san_pham_id", "san_pham", "CASCADE"],
        ["chi_tiet_don_hang", "bien_the_id", "bien_the_san_pham", "RESTRICT"],
        ["chi_tiet_don_hang", "don_hang_id", "don_hang", "CASCADE"],
        ["chi_tiet_gio_hang", "bien_the_id", "bien_the_san_pham", "CASCADE"],
        ["chi_tiet_gio_hang", "gio_hang_id", "gio_hang", "CASCADE"],
        ["chi_tiet_phieu_nhap", "bien_the_id", "bien_the_san_pham", "RESTRICT"],
        ["chi_tiet_phieu_nhap", "phieu_nhap_id", "phieu_nhap", "CASCADE"],
        ["danh_gia", "don_hang_id", "don_hang", "SET NULL"],
        ["danh_gia", "nguoi_dung_id", "nguoi_dung", "CASCADE"],
        ["danh_gia", "san_pham_id", "san_pham", "CASCADE"],
        ["danh_muc", "danh_muc_cha_id", "danh_muc", "SET NULL"],
        ["dia_chi_giao_hang", "nguoi_dung_id", "nguoi_dung", "CASCADE"],
        ["don_hang", "ma_giam_gia_id", "ma_giam_gia", "SET NULL"],
        ["don_hang", "nguoi_dung_id", "nguoi_dung", "SET NULL"],
        ["gio_hang", "nguoi_dung_id", "nguoi_dung", "CASCADE"],
        ["hinh_anh_san_pham", "san_pham_id", "san_pham", "CASCADE"],
        ["lich_su_trang_thai_don_hang", "don_hang_id", "don_hang", "CASCADE"],
        ["lich_su_trang_thai_don_hang", "nguoi_dung_id", "nguoi_dung",
         "SET NULL"],
        ["nguoi_dung", "vai_tro_id", "vai_tro", "RESTRICT"],
        ["nhat_ky_he_thong", "nguoi_dung_id", "nguoi_dung", "SET NULL"],
        ["phieu_nhap", "nha_cung_cap_id", "nha_cung_cap", "RESTRICT"],
        ["phieu_nhap", "nguoi_dung_id", "nguoi_dung", "RESTRICT"],
        ["san_pham", "danh_muc_id", "danh_muc", "RESTRICT"],
        ["san_pham", "thuong_hieu_id", "thuong_hieu", "RESTRICT"],
    ]
    TABLE(doc, ["Bảng con", "Cột khoá ngoại", "Trỏ tới bảng", "Khi xoá"],
          fk, [4.6, 4.6, 3.6, 2.2], size=9,
          align_cols=["l", "l", "l", "c"],
          caption="Bảng 3.30. Danh sách 26 khoá ngoại")

    P(doc, "Ba hành động được dùng có chủ đích. CASCADE xuất hiện ở những "
           "quan hệ mà bảng con không có ý nghĩa độc lập: chi tiết đơn hàng "
           "không tồn tại nếu không có đơn hàng. RESTRICT xuất hiện ở những "
           "quan hệ bảo vệ dữ liệu giao dịch: không xoá được một biến thể sản "
           "phẩm đã từng bán. SET NULL xuất hiện ở những quan hệ mà bảng con "
           "phải sống tiếp: bài viết vẫn còn khi tác giả bị xoá, đơn hàng vẫn "
           "còn khi tài khoản người mua bị xoá.")

    H(doc, "3.7.2. Ràng buộc CHECK", level=3)
    P(doc, "24 ràng buộc CHECK chia thành ba nhóm. Nhóm thứ nhất kiểm tra "
           "miền giá trị số: giá bán dương, tồn kho không âm, điểm đánh giá "
           "từ 1 đến 5, phần trăm giảm không vượt 100. Nhóm thứ hai kiểm tra "
           "định dạng: số điện thoại phải khớp mẫu ^0[0-9]{9,10}$ trên năm "
           "bảng khác nhau. Nhóm thứ ba kiểm tra quan hệ giữa các cột trong "
           "cùng một dòng, và đây là nhóm có giá trị nhất.")
    P(doc, "Ràng buộc ck_don_hang_cong_thuc là ví dụ tiêu biểu cho nhóm thứ "
           "ba. Nó phát biểu rằng tổng thanh toán phải bằng tổng tiền hàng "
           "trừ tiền giảm giá cộng phí vận chuyển. Vì MySQL 8 cho phép CHECK "
           "tham chiếu nhiều cột của cùng một dòng, ràng buộc này thay thế "
           "được một phần đáng kể mã kiểm tra ở tầng ứng dụng, và quan trọng "
           "hơn, nó vẫn có hiệu lực với những thao tác không đi qua ứng dụng.")
    CODE(doc, """-- Ràng buộc biểu thức bảo vệ tính đúng đắn của tổng tiền
CONSTRAINT ck_don_hang_cong_thuc CHECK (
    tong_thanh_toan = tong_tien_hang - tien_giam_gia + phi_van_chuyen
),
-- Mã giảm giá: ngày kết thúc phải sau ngày bắt đầu
CONSTRAINT ck_mgg_ngay CHECK (ngay_ket_thuc > ngay_bat_dau),
-- Giá khuyến mại phải nhỏ hơn giá bán và lớn hơn 0
CONSTRAINT ck_bien_the_gia_km CHECK (
    gia_khuyen_mai IS NULL
    OR (gia_khuyen_mai > 0 AND gia_khuyen_mai < gia_ban)
),""", caption="Trích ba ràng buộc CHECK tiêu biểu", lang="sql")

    H(doc, "3.7.3. Chỉ mục", level=3)
    P(doc, "76 chỉ mục không chỉ gồm khoá chính và khoá ngoại – InnoDB tự tạo "
           "chỉ mục cho khoá ngoại – mà còn các chỉ mục phục vụ truy vấn cụ "
           "thể. Bảng 3.31 liệt kê những chỉ mục được thêm có chủ đích, kèm "
           "truy vấn mà chúng phục vụ.")
    TABLE(doc, ["Bảng", "Chỉ mục", "Truy vấn được phục vụ"],
          [["san_pham", "idx_sp_trang_thai_ngay (trang_thai, ngay_tao)",
            "Danh sách sản phẩm đang bán, sắp xếp mới nhất trước"],
           ["san_pham", "ft_sp_tim_kiem FULLTEXT (ten_san_pham, mo_ta_ngan)",
            "Tìm kiếm từ khoá bằng MATCH ... AGAINST"],
           ["san_pham", "idx_sp_danh_muc (danh_muc_id, trang_thai)",
            "Lọc sản phẩm theo danh mục"],
           ["san_pham", "idx_sp_noi_bat (noi_bat, trang_thai)",
            "Khối sản phẩm nổi bật ở trang chủ"],
           ["bien_the_san_pham", "uk_sku UNIQUE (ma_sku)",
            "Tra biến thể theo mã SKU"],
           ["bien_the_san_pham", "idx_bt_ton (so_luong_ton, so_luong_toi_thieu)",
            "Cảnh báo sắp hết hàng"],
           ["don_hang", "idx_dh_nguoi_dung (nguoi_dung_id, ngay_dat)",
            "Lịch sử đơn của một khách"],
           ["don_hang", "idx_dh_trang_thai (trang_thai, ngay_dat)",
            "Hàng đợi xử lý đơn theo trạng thái"],
           ["don_hang", "uk_ma_don UNIQUE (ma_don_hang)", "Tra cứu đơn bằng mã"],
           ["chi_tiet_don_hang", "idx_ctdh_don (don_hang_id)",
            "Nạp chi tiết của một đơn"],
           ["chi_tiet_don_hang", "idx_ctdh_bien_the (bien_the_id)",
            "Thống kê sản phẩm bán chạy"],
           ["danh_gia", "idx_dg_san_pham (san_pham_id, trang_thai, ngay_tao)",
            "Đánh giá đã duyệt của một sản phẩm"],
           ["bai_viet", "uk_bv_slug UNIQUE (slug)",
            "Tra bài viết theo đường dẫn"],
           ["bai_viet", "ft_bv_tim_kiem FULLTEXT (tieu_de, tom_tat)",
            "Tìm bài viết theo từ khoá"],
           ["ma_giam_gia", "uk_mgg_ma UNIQUE (ma)", "Kiểm tra mã khi khách áp"],
           ["gio_hang", "uk_gh_nguoi_dung UNIQUE (nguoi_dung_id)",
            "Mỗi người dùng một giỏ"],
           ["gio_hang", "uk_gh_phien UNIQUE (ma_phien)",
            "Mỗi phiên khách vãng lai một giỏ"],
           ["chi_tiet_gio_hang", "uk_ctgh (gio_hang_id, bien_the_id)",
            "Chống trùng dòng trong giỏ"]],
          [3.4, 6.4, 5.2], size=9,
          align_cols=["l", "l", "l"],
          caption="Bảng 3.31. Các chỉ mục được tạo có chủ đích")

    # ------------------------------------------------------------------
    H(doc, "3.8. Thiết kế lớp đối tượng và luồng xử lý", level=2)
    P(doc, "Phần trước mô tả dữ liệu được lưu như thế nào; phần này mô tả dữ "
           "liệu được đọc và ghi qua những lớp nào. Hình 3.4 trình bày biểu "
           "đồ lớp rút gọn, chỉ giữ các lớp tham gia trực tiếp vào nghiệp vụ "
           "bán hàng để sơ đồ còn đọc được khi in.")
    FIGURE(doc, "figures/hinh_3_3_bieu_do_lop.png",
           "Hình 3.4. Biểu đồ lớp rút gọn của tầng nghiệp vụ", width_cm=15.8)

    P(doc, "Một điểm thiết kế đáng chú ý là các quy tắc tính toán được tách "
           "khỏi lớp thực thể. Lớp thực thể do công cụ sinh ra chỉ chứa thuộc "
           "tính và phương thức truy cập, nên đặt công thức vào đó sẽ bị ghi "
           "đè mỗi lần sinh lại mã. Vì vậy các quy tắc nằm trong ba lớp tiện "
           "ích riêng: DonHangNghiepVu cho công thức tổng tiền và luồng trạng "
           "thái, BienTheSanPhamNghiepVu cho giá hiện hành và cảnh báo tồn "
           "kho, MaGiamGiaTinhToan cho việc tính số tiền được giảm.")
    CODE(doc, """public final class DonHangNghiepVu {

    /** Tính lại tổng tiền theo đúng công thức của ràng buộc
     *  ck_don_hang_cong_thuc, và kẹp tiền giảm không vượt tổng hàng. */
    public static void tinhLaiTongTien(DonHang dh) {
        BigDecimal hang  = dh.getTongTienHang();
        BigDecimal giam  = dh.getTienGiamGia();
        BigDecimal ship  = dh.getPhiVanChuyen();
        if (giam.compareTo(hang) > 0) {      // không giảm quá giá trị hàng
            giam = hang;
            dh.setTienGiamGia(giam);
        }
        dh.setTongThanhToan(hang.subtract(giam).add(ship));
    }

    /** Chỉ cho huỷ khi đơn chưa rời khỏi kho. */
    public static boolean coTheHuy(DonHang dh) {
        return dh.getTrangThai() == TrangThaiDonHang.CHO_XAC_NHAN
            || dh.getTrangThai() == TrangThaiDonHang.DA_XAC_NHAN;
    }
}""", caption="Lớp DonHangNghiepVu - công thức tổng tiền khớp ràng buộc CSDL",
         lang="java")

    P(doc, "Hình 3.5 mô tả trình tự xử lý khi khách bấm nút đặt hàng. Điểm "
           "cần lưu ý là toàn bộ thao tác từ kiểm tra tồn kho, trừ kho, tạo "
           "đơn, ghi chi tiết, tăng lượt dùng mã giảm giá đến xoá giỏ nằm "
           "trong một giao dịch duy nhất. Nếu bất kỳ bước nào thất bại – ví "
           "dụ hai khách đặt cùng lúc và người thứ hai không còn đủ hàng – "
           "toàn bộ được cuộn lại, nên không bao giờ tồn tại trạng thái nửa "
           "vời như đơn đã tạo mà kho chưa trừ.")
    FIGURE(doc, "figures/hinh_3_4_tuan_tu_dat_hang.png",
           "Hình 3.5. Biểu đồ tuần tự luồng đặt hàng", width_cm=15.6)

    NOTE_BOX(doc, "Vì sao phải kiểm tra tồn kho hai lần",
             "Tầng ứng dụng kiểm tra tồn kho trước khi trừ để trả về thông "
             "báo thân thiện cho người dùng. Nhưng bản thân cột so_luong_ton "
             "cũng có ràng buộc CHECK >= 0, nên nếu hai giao dịch chạy song "
             "song và cùng vượt qua bước kiểm tra đầu tiên, giao dịch thứ hai "
             "vẫn bị CSDL từ chối ở bước ghi. Đây là nguyên tắc phòng thủ "
             "nhiều lớp: kiểm tra ở tầng ứng dụng để có thông báo tốt, kiểm "
             "tra ở tầng CSDL để có tính đúng đắn.")
