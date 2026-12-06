# -*- coding: utf-8 -*-
"""Chương 3 theo MAU-BAO-CAO-CONG-NGHE-JAVA.pdf.

Mỗi mục trong chương này gồm: ảnh chụp giao diện, một đoạn văn giải thích
nghiệp vụ đằng sau màn hình đó, và danh sách các thành phần có trên màn hình
theo đúng kiểu mẫu (bullet `•`).
"""
from docx.shared import Cm
from docx_lib import P, RICH, BULLETS, TABLE
from mau_lib import HINH_VE, BANG_VE

GD = "figures/giao-dien/%s.png"


def _muc(doc, text, cap=2, page_break=False):
    if page_break:
        doc.add_page_break()
    return doc.add_heading(text, level=cap)


def _bullet(doc, items, indent=1.0):
    BULLETS(doc, items, char="\u2022", indent=indent, space_after=3,
            giu=True)


# ------------------------------------------------------------------ trang khách
def _phan_31(doc):
    _muc(doc, "3.1. Các chức năng đã hoàn thiện", 2)
    P(doc, "Chương này trình bày kết quả chạy thật của hệ thống, chụp trực "
           "tiếp từ ứng dụng đang hoạt động trên máy phát triển. Mỗi mục gồm "
           "ảnh chụp một màn hình, phần giải thích nghiệp vụ mà màn hình đó "
           "thể hiện, và danh sách các thành phần có mặt trên màn hình để "
           "người đọc đối chiếu với phần phân tích ở Chương 2. Tất cả ảnh "
           "được chụp ở cùng một độ phân giải và cùng một bộ dữ liệu mẫu gồm "
           "mười sản phẩm, hai mươi lăm ảnh, tám bài viết và mười tài khoản.")

    # ------------------------------------------------------------ 3.1.1
    _muc(doc, "3.1.1. TRANG CHỦ", 3)
    P(doc, "Trang chủ là màn hình đầu tiên khách nhìn thấy, nên nó phải trả "
           "lời được ba câu hỏi trong vòng vài giây: cửa hàng này bán gì, có "
           "đáng tin không, và nên xem tiếp ở đâu. Khối ảnh lớn ở đầu trang "
           "làm nhiệm vụ thứ nhất và thứ hai; ba ô thống kê ngay dưới củng cố "
           "độ tin cậy bằng những con số cụ thể; các khối phía dưới dẫn khách "
           "đi tiếp vào sản phẩm, dòng trà và bài viết.")
    P(doc, "Toàn bộ ảnh trong khối đầu trang được lấy từ bảng anh_giao_dien "
           "chứ không viết cứng trong khuôn mẫu. Nhờ vậy khi thương hiệu có bộ "
           "ảnh mới, quản trị viên chỉ cần vào trang Hình ảnh của khu quản "
           "trị, chọn nhóm ảnh giao diện và tải ảnh lên; website đổi ngay sau "
           "khi tải lại mà không cần triển khai lại mã nguồn.")
    HINH_VE(doc, GD % "01-trang-chu", "Giao diện trang chủ", width_cm=15.4)
    _bullet(doc, [
        "Khối ảnh lớn : ảnh nền , tên dòng trà , dòng mô tả phụ",
        "Ba ô thống kê : số dòng trà , số năm hoạt động , thời gian giao hàng",
        "Khối sản phẩm nổi bật : ảnh , tên , giá , nút xem chi tiết",
        "Khối ba dòng trà : logo thương hiệu , tên dòng trà , mô tả , nút xem",
        "Khối bài viết mới : ba bài gần nhất kèm ảnh đại diện và ngày đăng",
        "Thanh điều hướng : sản phẩm , thương hiệu , bài viết , giới thiệu , "
        "liên hệ , ô tìm kiếm , giỏ hàng , tài khoản",
        "Chân trang : thông tin cửa hàng , liên kết nhanh , bản quyền",
    ])

    # ------------------------------------------------------------ 3.1.2
    _muc(doc, "3.1.2. DANH SÁCH SẢN PHẨM", 3)
    P(doc, "Trang danh sách sản phẩm là nơi khách thu hẹp lựa chọn. Cột bên "
           "trái là cây danh mục hai cấp lấy từ bảng danh_muc; khi khách chọn "
           "một danh mục gốc, hệ thống dùng truy vấn đệ quy để lấy cả sản phẩm "
           "thuộc các danh mục con, nên khách không phải bấm vào từng nhánh.")
    P(doc, "Phần lưới bên phải hiển thị mỗi sản phẩm bằng một thẻ gồm ảnh "
           "chính, tên, tên thương hiệu, giá của biến thể rẻ nhất và nhãn "
           "trạng thái. Sản phẩm hết hàng vẫn hiện nhưng có nhãn riêng để "
           "khách biết trước khi bấm vào. Bộ đếm kết quả ở đầu lưới cho biết "
           "đang có bao nhiêu sản phẩm khớp với bộ lọc hiện tại.")
    HINH_VE(doc, GD % "02-danh-sach-san-pham",
            "Giao diện danh sách sản phẩm", width_cm=15.4)
    _bullet(doc, [
        "Cây danh mục : danh mục gốc , danh mục con , mục tất cả sản phẩm",
        "Bộ lọc thương hiệu : danh sách thương hiệu kèm số lượng sản phẩm",
        "Sắp xếp : theo mức độ nổi bật , giá tăng dần , giá giảm dần",
        "Thẻ sản phẩm : ảnh , tên , thương hiệu , giá , nhãn trạng thái",
        "Số lượng kết quả và thanh phân trang",
        "Ô tìm kiếm ở thanh điều hướng",
    ])

    # ------------------------------------------------------------ 3.1.3
    _muc(doc, "3.1.3. CHI TIẾT SẢN PHẨM", 3)
    P(doc, "Trang chi tiết là nơi khách quyết định mua. Ảnh lớn bên trái lấy "
           "ảnh có cờ ảnh chính, dải ảnh nhỏ bên dưới cho phép đổi ảnh lớn "
           "bằng một đoạn mã JavaScript ngắn không cần tải lại trang. Bên "
           "phải là tên sản phẩm, thương hiệu, điểm đánh giá trung bình và số "
           "lượt xem.")
    P(doc, "Phần chọn biến thể là phần quan trọng nhất về mặt dữ liệu, vì mỗi "
           "lựa chọn tương ứng với một dòng trong bảng bien_the_san_pham có "
           "mã SKU, giá và tồn kho riêng. Những biến thể có số lượng tồn bằng "
           "không được làm mờ và gắn thuộc tính không cho chọn, nên khách "
           "không thể thêm vào giỏ một món đã hết. Nếu sản phẩm không còn "
           "biến thể nào đang bán, nút thêm vào giỏ bị vô hiệu hoá và hiện "
           "dòng thông báo tạm hết hàng.")
    HINH_VE(doc, GD % "03-chi-tiet-san-pham",
            "Giao diện chi tiết sản phẩm", width_cm=15.4)
    _bullet(doc, [
        "Thư viện ảnh : ảnh lớn , dải ảnh nhỏ , ảnh chính đứng đầu",
        "Thông tin chung : tên sản phẩm , thương hiệu , điểm đánh giá , "
        "lượt xem",
        "Chọn biến thể : tên quy cách , khối lượng , giá bán , giá khuyến mại "
        ", tồn kho",
        "Ô số lượng kèm hai nút tăng và giảm",
        "Nút thêm vào giỏ , nút xem giỏ hàng",
        "Khối thông tin chi tiết : thành phần , hương vị , xuất xứ , quy cách "
        "đóng gói , nhiệt độ pha , hướng dẫn bảo quản",
        "Khối đánh giá : số sao , tiêu đề , nội dung , người viết , ngày",
        "Khối sản phẩm cùng danh mục",
    ])

    # ------------------------------------------------------------ 3.1.4
    _muc(doc, "3.1.4. GIỎ HÀNG", 3)
    P(doc, "Giỏ hàng được lưu trong cơ sở dữ liệu, gồm một bản ghi trong bảng "
           "gio_hang và nhiều bản ghi trong bảng chi_tiet_gio_hang. Mỗi dòng "
           "chi tiết trỏ tới một biến thể sản phẩm, nên giá hiển thị là giá "
           "của đúng quy cách khách đã chọn chứ không phải giá chung của sản "
           "phẩm.")
    P(doc, "Khi khách bấm nút tăng hoặc giảm số lượng, trang được gửi lại và "
           "hệ thống kiểm tra số lượng mới không vượt quá tồn kho hiện tại; "
           "nếu vượt, số lượng giữ nguyên và một dòng thông báo xuất hiện ở "
           "đầu trang. Đây là lớp kiểm tra phía máy chủ, không chỉ dựa vào "
           "việc giới hạn nút bấm trên giao diện.")
    HINH_VE(doc, GD % "04-gio-hang", "Giao diện giỏ hàng", width_cm=15.4)
    _bullet(doc, [
        "Bảng sản phẩm : ảnh , tên , quy cách , đơn giá , số lượng , thành "
        "tiền",
        "Nút tăng , nút giảm , nút xoá từng dòng",
        "Khối tổng kết : tạm tính , phí vận chuyển , tổng cộng",
        "Nút tiếp tục mua hàng , nút tiến hành thanh toán",
        "Thông báo khi giỏ hàng rỗng kèm liên kết về trang sản phẩm",
    ])

    # ------------------------------------------------------------ 3.1.5
    _muc(doc, "3.1.5. THANH TOÁN", 3)
    P(doc, "Trang thanh toán thu thông tin người nhận, địa chỉ giao hàng, "
           "phương thức thanh toán và mã giảm giá. Khách đã có địa chỉ lưu "
           "sẵn chỉ cần chọn từ danh sách; khách mới nhập trực tiếp vào biểu "
           "mẫu. Tổng tiền được tính lại ở máy chủ ngay trước khi tạo đơn, "
           "không tin vào con số hiển thị trên trình duyệt.")
    P(doc, "Khi khách xác nhận, hệ thống thực hiện một loạt thao tác trong "
           "cùng một giao dịch: tạo đơn hàng, sao chép từng dòng giỏ hàng "
           "thành chi tiết đơn hàng kèm đơn giá tại thời điểm mua, trừ tồn "
           "kho của từng biến thể, ghi dòng lịch sử trạng thái đầu tiên và "
           "xoá giỏ hàng. Nếu bất kỳ bước nào thất bại, toàn bộ được hoàn "
           "tác, nên không bao giờ có chuyện trừ tồn kho mà không có đơn "
           "hàng, hoặc có đơn hàng mà giỏ vẫn còn nguyên.")
    HINH_VE(doc, GD % "05-thanh-toan", "Giao diện thanh toán", width_cm=15.4)
    _bullet(doc, [
        "Khối thông tin người nhận : họ tên , số điện thoại , email",
        "Khối địa chỉ : tỉnh thành , quận huyện , phường xã , địa chỉ chi tiết",
        "Danh sách địa chỉ đã lưu kèm nút chọn địa chỉ mặc định",
        "Phương thức thanh toán : khi nhận hàng , chuyển khoản",
        "Ô nhập mã giảm giá kèm nút áp dụng",
        "Khối tóm tắt đơn : danh sách sản phẩm , tạm tính , tiền giảm , phí "
        "vận chuyển , tổng thanh toán",
        "Nút đặt hàng",
    ])


# ------------------------------------------------------------------ nội dung
def _phan_32(doc):
    _muc(doc, "3.1.6. BÀI VIẾT", 3, page_break=True)
    P(doc, "Mục bài viết chia thành hai trang: trang danh sách và trang chi "
           "tiết. Trang danh sách nhóm bài theo danh mục bài viết, mỗi thẻ "
           "gồm ảnh đại diện, tiêu đề, tóm tắt, tên danh mục, ngày đăng và số "
           "lượt xem. Chỉ những bài có trạng thái đã đăng được truy vấn ra; "
           "bài nháp và bài đang ẩn vẫn nằm trong cơ sở dữ liệu nhưng không "
           "xuất hiện với khách.")
    P(doc, "Trang chi tiết hiển thị ảnh đại diện khổ rộng, tiêu đề, thông tin "
           "tác giả cùng ngày đăng, rồi nội dung bài viết. Mỗi lần mở, hệ "
           "thống tăng cột luot_xem lên một đơn vị bằng một câu lệnh cập nhật "
           "riêng, không tải toàn bộ thực thể lên rồi ghi lại. Cuối bài là "
           "khối bài viết liên quan cùng danh mục, do hệ thống tự chọn bằng "
           "truy vấn loại trừ chính bài đang đọc.")
    HINH_VE(doc, GD % "06-bai-viet", "Giao diện danh sách bài viết",
            width_cm=15.4)
    _bullet(doc, [
        "Danh mục bài viết : kiến thức trà , cách pha trà , lợi ích sức khoẻ , "
        "tin thương hiệu",
        "Thẻ bài viết : ảnh đại diện , tiêu đề , tóm tắt , danh mục , ngày "
        "đăng , lượt xem",
        "Thanh phân trang",
    ])
    HINH_VE(doc, GD % "07-chi-tiet-bai-viet", "Giao diện chi tiết bài viết",
            width_cm=15.4)
    _bullet(doc, [
        "Ảnh đại diện khổ rộng",
        "Tiêu đề , tên danh mục , tên tác giả , ngày đăng , số lượt xem",
        "Nội dung bài viết",
        "Khối bài viết liên quan : ảnh , tiêu đề , ngày đăng",
    ])

    # ------------------------------------------------------------ 3.1.7
    _muc(doc, "3.1.7. GIỚI THIỆU VÀ LIÊN HỆ", 3)
    P(doc, "Trang giới thiệu kể câu chuyện của thương hiệu qua ba khối: khối "
           "sứ mệnh có ảnh và ba ô chỉ số, khối ba dòng trà lấy trực tiếp từ "
           "bảng thuong_hieu cùng cột mô tả, và khối quy trình sản xuất. Trước "
           "đây ba thẻ dòng trà được viết cứng trong khuôn mẫu, nhưng khi "
           "quản trị viên thêm một dòng trà mới thì trang không cập nhật; nay "
           "trang đọc từ cơ sở dữ liệu nên thêm dòng trà chỉ cần thêm một bản "
           "ghi.")
    P(doc, "Trang liên hệ gồm biểu mẫu gửi ý kiến và khối thông tin cửa hàng. "
           "Biểu mẫu ghi vào bảng lien_he với trạng thái mặc định là chưa xử "
           "lý; mỗi lần khách gửi, một dòng mới xuất hiện trong danh sách liên "
           "hệ của khu quản trị để nhân viên đánh dấu đã xử lý. Ảnh bản đồ "
           "trong khối thông tin cũng lấy từ bảng anh_giao_dien, nên thay được "
           "khi showroom chuyển địa điểm.")
    HINH_VE(doc, GD % "08-gioi-thieu", "Giao diện trang giới thiệu",
            width_cm=15.4)
    _bullet(doc, [
        "Khối sứ mệnh : ảnh , đoạn giới thiệu , ba ô chỉ số",
        "Khối ba dòng trà : logo , tên dòng trà , xuất xứ , mô tả",
        "Khối quy trình sản xuất : bốn bước kèm mô tả ngắn",
    ])
    HINH_VE(doc, GD % "09-lien-he", "Giao diện trang liên hệ", width_cm=15.4)
    _bullet(doc, [
        "Biểu mẫu liên hệ : họ tên , email , số điện thoại , chủ đề , nội dung "
        ", nút gửi",
        "Khối thông tin cửa hàng : địa chỉ , điện thoại , email , giờ mở cửa",
        "Ảnh bản đồ showroom",
    ])

    # ------------------------------------------------------------ 3.1.8
    _muc(doc, "3.1.8. TRA CỨU ĐƠN HÀNG", 3)
    P(doc, "Khách tra cứu đơn mà không cần đăng nhập, nhưng phải nhập đúng cả "
           "mã đơn và số điện thoại đặt hàng. Việc đòi hai thông tin cùng lúc "
           "là để tránh người lạ đoán mã đơn rồi xem được đơn của người khác, "
           "vì mã đơn thường có dạng tuần tự nên rất dễ đoán.")
    P(doc, "Kết quả tra cứu hiển thị danh sách sản phẩm trong đơn, tổng tiền, "
           "trạng thái hiện tại và toàn bộ lịch sử chuyển trạng thái kèm thời "
           "điểm và ghi chú. Phần lịch sử này lấy từ bảng "
           "lich_su_trang_thai_don_hang chứ không phải từ một cột trạng thái "
           "duy nhất, nên khách thấy được đơn mình đã đi qua những bước nào.")
    HINH_VE(doc, GD % "10-tra-cuu-don", "Giao diện tra cứu đơn hàng",
            width_cm=15.4)
    _bullet(doc, [
        "Biểu mẫu tra cứu : mã đơn hàng , số điện thoại , nút tra cứu",
        "Khối kết quả : mã đơn , ngày đặt , trạng thái hiện tại , tổng tiền",
        "Bảng sản phẩm trong đơn : ảnh , tên , quy cách , số lượng , đơn giá",
        "Dòng thời gian trạng thái : trạng thái cũ , trạng thái mới , thời "
        "điểm , ghi chú",
    ])

    # ------------------------------------------------------------ 3.1.9
    _muc(doc, "3.1.9. ĐĂNG NHẬP VÀ ĐĂNG KÝ", 3)
    P(doc, "Hai trang xác thực dùng chung một bố cục hai cột: cột trái là ảnh "
           "lấy từ bảng anh_giao_dien, cột phải là biểu mẫu. Ảnh bên trái "
           "không chỉ để trang đẹp mà còn là chỗ đặt câu giới thiệu ngắn về "
           "thương hiệu, và có thể thay bằng bộ ảnh mùa vụ mà không phải sửa "
           "khuôn mẫu.")
    P(doc, "Biểu mẫu đăng ký kiểm tra bốn điều kiện trước khi tạo tài khoản: "
           "email chưa được dùng, số điện thoại chưa được dùng, mật khẩu dài "
           "ít nhất tám ký tự, và hai lần nhập mật khẩu khớp nhau. Mỗi điều "
           "kiện thất bại trả về một thông báo riêng thay vì một câu chung "
           "chung, để khách biết chính xác cần sửa gì. Mật khẩu được băm bằng "
           "BCrypt trước khi lưu, nên ngay cả người quản trị cơ sở dữ liệu "
           "cũng không đọc được mật khẩu gốc.")
    HINH_VE(doc, GD % "11-dang-nhap", "Giao diện đăng nhập", width_cm=15.4)
    _bullet(doc, [
        "Cột ảnh : ảnh nền , câu giới thiệu thương hiệu",
        "Biểu mẫu đăng nhập : email , mật khẩu , nút đăng nhập",
        "Liên kết đăng ký tài khoản mới",
    ])
    HINH_VE(doc, GD % "12-dang-ky", "Giao diện đăng ký", width_cm=15.4)
    _bullet(doc, [
        "Biểu mẫu đăng ký : họ tên , email , số điện thoại , mật khẩu , nhập "
        "lại mật khẩu , nút tạo tài khoản",
        "Dòng thông báo lỗi tương ứng với từng điều kiện không đạt",
        "Liên kết quay về trang đăng nhập",
    ])


# ------------------------------------------------------------------ quản trị
def _phan_33(doc):
    _muc(doc, "3.2. Khu vực quản trị", 2, page_break=True)
    P(doc, "Khu vực quản trị gồm mười hai trang, chỉ tài khoản có vai trò quản "
           "trị viên hoặc nhân viên mới truy cập được. Việc chặn không chỉ "
           "dựa vào việc ẩn đường dẫn trên giao diện mà được cấu hình ở tầng "
           "bảo mật: mọi đường dẫn bắt đầu bằng /quan-tri đều yêu cầu xác "
           "thực và yêu cầu một trong hai vai trò đó. Khách hàng chưa đăng "
           "nhập bị chuyển về trang đăng nhập kèm tham số quay lại, còn khách "
           "đã đăng nhập nhưng sai vai trò bị trả về trang chủ.")

    # ------------------------------------------------------------ 3.2.1
    _muc(doc, "3.2.1. BẢNG ĐIỀU KHIỂN", 3)
    P(doc, "Trang tổng quan là màn hình đầu tiên sau khi đăng nhập. Bốn ô số "
           "liệu lớn cho biết doanh thu trong tháng, số đơn hàng, số sản phẩm "
           "đang bán và số bài viết đã đăng. Bên dưới là bảng phân bố đơn hàng "
           "theo bảy trạng thái, giúp nhân viên thấy ngay còn bao nhiêu đơn "
           "đang chờ xác nhận và bao nhiêu đơn đang giao.")
    P(doc, "Khối cảnh báo tồn kho liệt kê những biến thể có số lượng tồn nhỏ "
           "hơn hoặc bằng ngưỡng cảnh báo đã khai báo riêng cho từng biến "
           "thể. Cách làm này tốt hơn một ngưỡng chung cho mọi sản phẩm, vì "
           "một hộp quà cao cấp nhập số lượng ít không thể dùng cùng ngưỡng "
           "với một gói trà bán hàng ngày.")
    P(doc, "Toàn bộ các con số trên trang này được tính bằng truy vấn đếm và "
           "truy vấn tổng hợp chạy trực tiếp trên cơ sở dữ liệu mỗi lần mở "
           "trang, không lưu sẵn vào một bảng thống kê. Nhờ vậy con số luôn "
           "khớp với dữ liệu thật, đổi lại trang cần thêm vài truy vấn — một "
           "sự đánh đổi hợp lý ở quy mô dữ liệu của đề tài.")
    HINH_VE(doc, GD % "13-quan-tri-tong-quan",
            "Giao diện bảng điều khiển quản trị", width_cm=15.4)
    _bullet(doc, [
        "Bốn ô số liệu : doanh thu tháng , số đơn hàng , sản phẩm đang bán , "
        "bài viết đã đăng",
        "Bảng phân bố đơn hàng theo bảy trạng thái kèm số lượng",
        "Khối cảnh báo tồn kho : tên sản phẩm , quy cách , số lượng còn lại",
        "Thanh bên : mười hai mục chức năng , thông tin tài khoản đang đăng "
        "nhập , nút đăng xuất",
    ])

    # ------------------------------------------------------------ 3.2.2
    _muc(doc, "3.2.2. QUẢN LÝ ĐƠN HÀNG", 3)
    P(doc, "Danh sách đơn hàng có ô tìm theo mã đơn hoặc tên khách và bộ lọc "
           "theo trạng thái. Mỗi dòng hiển thị mã đơn, tên khách, tổng tiền, "
           "trạng thái và ngày đặt; nhãn trạng thái dùng màu khác nhau để "
           "nhân viên quét nhanh mà không phải đọc từng chữ.")
    P(doc, "Trang chi tiết đơn là nơi xử lý nghiệp vụ thật. Nhân viên chọn "
           "trạng thái mới từ danh sách và bấm cập nhật; hệ thống ghi thêm "
           "một dòng vào bảng lịch sử kèm người thực hiện và ghi chú, chứ "
           "không ghi đè lên trạng thái cũ. Nhờ vậy khi cần truy trách nhiệm "
           "hoặc kiểm tra một đơn bị kẹt ở đâu, luôn có dấu vết đầy đủ. Đơn "
           "ở trạng thái đã giao có thêm nút đánh dấu đã thanh toán, dùng cho "
           "các đơn thanh toán khi nhận hàng.")
    HINH_VE(doc, GD % "14-quan-tri-don-hang",
            "Giao diện danh sách đơn hàng", width_cm=15.4)
    _bullet(doc, [
        "Ô tìm kiếm theo mã đơn hoặc tên khách",
        "Bộ lọc trạng thái : chờ xác nhận , đã xác nhận , đang giao , đã giao "
        ", đã huỷ , hoàn trả , giao thất bại",
        "Bảng đơn hàng : mã đơn , khách hàng , tổng tiền , trạng thái , ngày "
        "đặt , nút xem",
        "Thanh phân trang",
    ])
    HINH_VE(doc, GD % "15-quan-tri-chi-tiet-don",
            "Giao diện chi tiết đơn hàng", width_cm=15.4)
    _bullet(doc, [
        "Khối người nhận : họ tên , số điện thoại , địa chỉ giao hàng",
        "Bảng sản phẩm : ảnh , tên , quy cách , số lượng , đơn giá , thành "
        "tiền",
        "Khối tổng kết : tiền hàng , tiền giảm , phí vận chuyển , tổng thanh "
        "toán",
        "Danh sách chọn trạng thái mới , ô ghi chú , nút cập nhật trạng thái",
        "Nút đánh dấu đã thanh toán",
        "Dòng thời gian lịch sử trạng thái kèm người thực hiện",
    ])

    # ------------------------------------------------------------ 3.2.3
    _muc(doc, "3.2.3. QUẢN LÝ SẢN PHẨM", 3)
    P(doc, "Danh sách sản phẩm trong khu quản trị hiển thị ảnh chính thu nhỏ, "
           "mã sản phẩm, tên, danh mục, thương hiệu, giá và trạng thái. Nút "
           "thêm mới đưa sang biểu mẫu tạo sản phẩm; nút sửa trên từng dòng "
           "đưa sang biểu mẫu chỉnh sửa dùng chung khuôn với biểu mẫu tạo.")
    P(doc, "Khi tạo sản phẩm mới, hệ thống tự sinh mã theo mẫu OL- kèm ba chữ "
           "số bằng cách đọc mã lớn nhất hiện có rồi cộng một, và tự sinh "
           "đường dẫn từ tên sau khi bỏ dấu tiếng Việt. Nếu đường dẫn đã tồn "
           "tại, hệ thống tự thêm hậu tố số thay vì báo lỗi, vì hai sản phẩm "
           "khác nhau hoàn toàn có thể trùng tên sau khi bỏ dấu. Biểu mẫu bắt "
           "buộc chọn danh mục và thương hiệu vì đây là hai khoá ngoại không "
           "được phép rỗng ở mức cơ sở dữ liệu.")
    HINH_VE(doc, GD % "16-quan-tri-san-pham",
            "Giao diện danh sách sản phẩm trong khu quản trị", width_cm=15.4)
    _bullet(doc, [
        "Ô tìm kiếm theo tên sản phẩm",
        "Nút thêm sản phẩm",
        "Bảng sản phẩm : ảnh , mã , tên , danh mục , thương hiệu , giá , trạng "
        "thái , nút sửa",
        "Thanh phân trang",
    ])
    HINH_VE(doc, GD % "17-quan-tri-sua-san-pham",
            "Giao diện chỉnh sửa sản phẩm", width_cm=15.4)
    _bullet(doc, [
        "Khối thông tin chung : mã sản phẩm , tên , đường dẫn , danh mục , "
        "thương hiệu , giá niêm yết , trạng thái , cờ nổi bật",
        "Khối mô tả : mô tả ngắn , mô tả chi tiết , thành phần , hương vị , "
        "xuất xứ , quy cách đóng gói , nhiệt độ pha , hướng dẫn bảo quản",
        "Bảng biến thể : mã SKU , tên quy cách , khối lượng , giá bán , giá "
        "khuyến mại , tồn kho , nút xoá",
        "Biểu mẫu thêm biến thể",
        "Nút lưu thay đổi , nút quay lại danh sách",
    ])
    HINH_VE(doc, GD % "23-quan-tri-tao-san-pham",
            "Giao diện thêm sản phẩm mới", width_cm=15.4)
    _bullet(doc, [
        "Mã sản phẩm tự sinh kèm gợi ý định dạng",
        "Đường dẫn tự sinh từ tên sản phẩm",
        "Danh sách chọn danh mục có phân cấp , danh sách chọn thương hiệu",
        "Khung tải ảnh : kéo thả , bấm để chọn , xem trước , ô mô tả ảnh",
        "Khối biến thể đầu tiên : tên quy cách , khối lượng , giá bán , tồn "
        "kho",
        "Nút thêm sản phẩm , nút huỷ",
    ])

    # ------------------------------------------------------------ 3.2.4
    _muc(doc, "3.2.4. QUẢN LÝ BÀI VIẾT", 3)
    P(doc, "Danh sách bài viết hiển thị tiêu đề, danh mục, tác giả, lượt xem, "
           "ngày đăng và trạng thái. Mỗi dòng có hai thao tác: đổi trạng thái "
           "nhanh bằng danh sách chọn ngay trên dòng, và mở biểu mẫu sửa để "
           "chỉnh nội dung. Thao tác đổi trạng thái nhanh là thao tác dùng "
           "nhiều nhất trong thực tế, nên nó được đặt ngay trên danh sách "
           "thay vì bắt người dùng mở từng bài.")
    P(doc, "Biểu mẫu thêm và sửa dùng chung một khuôn, khác nhau ở chỗ có "
           "điền sẵn dữ liệu hay không. Tác giả của bài được lấy từ tài khoản "
           "đang đăng nhập chứ không cho chọn, vì việc cho chọn sẽ tạo ra khả "
           "năng gán bài cho người khác. Ngày đăng do hệ thống đặt khi bài "
           "chuyển sang trạng thái đã đăng, và được xoá về rỗng nếu bài bị "
           "chuyển ngược lại trạng thái nháp — nhờ vậy ngày đăng luôn phản "
           "ánh lần đăng gần nhất.")
    HINH_VE(doc, GD % "21-quan-tri-bai-viet",
            "Giao diện danh sách bài viết trong khu quản trị", width_cm=15.4)
    _bullet(doc, [
        "Nút thêm bài viết",
        "Bảng bài viết : tiêu đề , danh mục , tác giả , lượt xem , ngày đăng , "
        "trạng thái , nút sửa",
        "Danh sách chọn trạng thái ngay trên từng dòng",
        "Thanh phân trang",
    ])
    HINH_VE(doc, GD % "24-quan-tri-tao-bai-viet",
            "Giao diện thêm bài viết mới", width_cm=15.4)
    _bullet(doc, [
        "Ô tiêu đề , ô đường dẫn , danh sách chọn danh mục bài viết",
        "Ô tóm tắt , vùng soạn nội dung",
        "Khung tải ảnh đại diện kèm ảnh hiện tại nếu đang sửa",
        "Khối thông tin : lượt xem , tác giả , ngày tạo , ngày đăng , liên kết "
        "xem trên trang khách",
        "Nút lưu bài viết , nút huỷ",
    ])


def _phan_34(doc):
    _muc(doc, "3.2.5. QUẢN LÝ ĐÁNH GIÁ VÀ LIÊN HỆ", 3, page_break=True)
    P(doc, "Trang đánh giá hiển thị mọi đánh giá kèm tên sản phẩm, tên người "
           "viết, số sao và nội dung. Đánh giá mới ở trạng thái chờ duyệt và "
           "không hiện trên trang sản phẩm cho tới khi nhân viên duyệt. Thao "
           "tác duyệt và thao tác xoá đều làm hệ thống tính lại điểm trung "
           "bình của sản phẩm liên quan, để điểm hiển thị cho khách luôn khớp "
           "với tập đánh giá đã duyệt chứ không phải toàn bộ đánh giá.")
    P(doc, "Trang liên hệ liệt kê các ý kiến khách gửi kèm trạng thái đã xử "
           "lý hay chưa. Nhân viên đọc nội dung, xử lý xong thì đánh dấu để "
           "danh sách chỉ còn những việc thực sự cần làm.")
    HINH_VE(doc, GD % "18-quan-tri-danh-gia",
            "Giao diện quản lý đánh giá", width_cm=15.4)
    _bullet(doc, [
        "Bảng đánh giá : sản phẩm , người viết , số sao , tiêu đề , nội dung , "
        "trạng thái",
        "Nút duyệt , nút xoá từng dòng",
        "Thanh phân trang",
    ])
    HINH_VE(doc, GD % "19-quan-tri-lien-he",
            "Giao diện quản lý liên hệ", width_cm=15.4)
    _bullet(doc, [
        "Bảng liên hệ : họ tên , email , số điện thoại , chủ đề , nội dung , "
        "trạng thái",
        "Nút đánh dấu đã xử lý , nút xoá",
        "Thanh phân trang",
    ])

    # ------------------------------------------------------------ 3.2.6
    _muc(doc, "3.2.6. QUẢN LÝ NGƯỜI DÙNG", 3)
    P(doc, "Trang người dùng liệt kê mọi tài khoản kèm ảnh đại diện hoặc chữ "
           "cái đầu của họ tên, email, số điện thoại, vai trò, trạng thái và "
           "ngày tạo. Mỗi dòng có hai danh sách chọn để đổi vai trò và đổi "
           "trạng thái, cùng một nút lưu; cách bố trí này cho phép xử lý nhanh "
           "trường hợp phổ biến nhất là khoá một tài khoản đang có dấu hiệu "
           "bất thường.")
    P(doc, "Chức năng tạo tài khoản mới cho phép chọn vai trò ngay khi tạo, "
           "khác với luồng đăng ký của khách luôn gán vai trò khách hàng. Mật "
           "khẩu do quản trị viên đặt cũng được kiểm tra độ dài và được băm "
           "trước khi lưu, không có ngoại lệ nào cho phép lưu mật khẩu dạng "
           "thô. Ngoài ra còn có thao tác đặt lại mật khẩu cho trường hợp "
           "khách quên, giúp nhân viên hỗ trợ qua điện thoại mà không cần "
           "truy cập cơ sở dữ liệu.")
    HINH_VE(doc, GD % "20-quan-tri-nguoi-dung",
            "Giao diện quản lý người dùng", width_cm=15.4)
    _bullet(doc, [
        "Ô tìm kiếm theo họ tên",
        "Nút thêm tài khoản",
        "Bảng người dùng : ảnh đại diện hoặc chữ cái đầu , họ tên , email , số "
        "điện thoại , vai trò , trạng thái , ngày tạo",
        "Danh sách chọn vai trò , danh sách chọn trạng thái , nút lưu",
        "Thanh phân trang",
    ])

    # ------------------------------------------------------------ 3.2.7
    _muc(doc, "3.2.7. QUẢN LÝ HÌNH ẢNH", 3)
    P(doc, "Đây là trang được thêm vào sau cùng và giải quyết một vấn đề thực "
           "tế: trước đây muốn thay ảnh trên website phải sửa mã nguồn rồi "
           "triển khai lại. Nay toàn bộ vị trí dùng ảnh được gom vào một "
           "trang, chia thành năm nhóm: ảnh sản phẩm, ảnh bài viết, logo "
           "thương hiệu, ảnh người dùng và ảnh giao diện. Mỗi nhóm hiển thị "
           "các bản ghi có ảnh hoặc đang trống, kèm khung tải ảnh riêng.")
    P(doc, "Nhóm ảnh giao diện gồm năm vị trí cố định là ảnh bìa trang chủ, "
           "ảnh khối sứ mệnh, bản đồ showroom, ảnh cột trái trang đăng nhập và "
           "ảnh cột trái trang đăng ký. Mỗi vị trí có ảnh mặc định đóng gói "
           "sẵn trong ứng dụng, nên khi chưa có ai tải lên thì website vẫn "
           "hiển thị bình thường; khi quản trị viên tải ảnh mới, ảnh đó được "
           "dùng thay cho ảnh mặc định, và nút gỡ ảnh đưa vị trí đó trở về ảnh "
           "mặc định.")
    P(doc, "Mọi ảnh tải lên đều đi qua bốn lớp kiểm tra ở phía máy chủ: dung "
           "lượng không quá năm megabyte, phần mở rộng thuộc nhóm ảnh cho "
           "phép, kiểu nội dung khai báo phải khớp với phần mở rộng, và tệp "
           "phải giải mã được thành ảnh thật với kích thước trong giới hạn "
           "hợp lý. Lớp cuối là lớp quan trọng nhất vì nó chặn được trường hợp "
           "một tệp văn bản được gắn vài byte đầu giả làm ảnh. Tên tệp luôn "
           "được sinh lại bằng chuỗi định danh duy nhất, nên tên gốc do người "
           "dùng đặt không bao giờ được dùng làm đường dẫn trên đĩa.")
    HINH_VE(doc, GD % "22-quan-tri-hinh-anh",
            "Giao diện quản lý hình ảnh", width_cm=15.4)
    _bullet(doc, [
        "Năm nhóm ảnh : sản phẩm , bài viết , thương hiệu , người dùng , giao "
        "diện",
        "Ô tìm kiếm lọc theo tên hoặc mã vị trí",
        "Mỗi bản ghi : ảnh hiện tại hoặc khung trống , tên , mã vị trí , ghi "
        "chú , nhãn ảnh tự tải hoặc ảnh mặc định",
        "Khung tải ảnh : kéo thả , bấm để chọn , xem trước , ô mô tả ảnh , nút "
        "tải lên",
        "Nút gỡ ảnh , ô sửa mô tả , nút lưu mô tả",
    ])


# ------------------------------------------------------------------ kiến trúc
def _phan_35(doc):
    _muc(doc, "3.3. Kiến trúc tổng quát của ứng dụng", 2, page_break=True)
    P(doc, "Ứng dụng được tổ chức theo mô hình ba tầng quen thuộc của Spring "
           "Boot, mỗi tầng có trách nhiệm riêng và chỉ giao tiếp với tầng kề "
           "nó. Cách chia này không phải hình thức: nó quyết định chỗ nào được "
           "phép biết về cơ sở dữ liệu và chỗ nào không, nhờ vậy việc sửa một "
           "câu truy vấn không kéo theo việc sửa khuôn mẫu hiển thị.")
    P(doc, "Tầng trình bày gồm các khuôn mẫu Thymeleaf và các tệp tĩnh. Khuôn "
           "mẫu nhận dữ liệu đã chuẩn bị sẵn từ tầng điều khiển và chỉ làm "
           "nhiệm vụ hiển thị; mọi phép tính hiển thị phức tạp như định dạng "
           "tiền tệ hay chuyển nhãn trạng thái sang màu đều được đưa vào lớp "
           "dùng chung để khuôn mẫu ngắn và dễ đọc.")
    P(doc, "Tầng điều khiển gồm các lớp có chú thích @Controller, chia thành "
           "ba nhóm theo đối tượng phục vụ: nhóm trang khách, nhóm tài khoản "
           "khách hàng và nhóm quản trị. Mỗi phương thức xử lý một đường dẫn "
           "cụ thể, đọc tham số, gọi tầng nghiệp vụ, đưa kết quả vào mô hình "
           "rồi trả về tên khuôn mẫu. Việc chuyển hướng sau khi ghi dữ liệu "
           "luôn dùng chuyển hướng thay vì trả thẳng trang, để bấm tải lại "
           "trên trình duyệt không gửi lại biểu mẫu.")
    P(doc, "Tầng nghiệp vụ gồm các lớp có chú thích @Service, là nơi duy nhất "
           "chứa quy tắc nghiệp vụ. Ví dụ quy tắc một sản phẩm chỉ có một ảnh "
           "chính, quy tắc không cho xoá sản phẩm đã phát sinh đơn hàng, quy "
           "tắc tính lại điểm đánh giá sau khi duyệt — tất cả nằm ở tầng này "
           "chứ không rải rác trong các lớp điều khiển. Các phương thức có "
           "nhiều bước ghi dữ liệu được đánh dấu @Transactional để bảo đảm "
           "tính nguyên tử.")
    P(doc, "Tầng truy cập dữ liệu gồm các giao diện kế thừa JpaRepository, mỗi "
           "giao diện ứng với một thực thể. Phần lớn truy vấn được sinh tự "
           "động từ tên phương thức theo quy ước của Spring Data, ví dụ "
           "findByTrangThaiTrueOrderByIdAsc. Những truy vấn phức tạp như tìm "
           "theo chỉ mục toàn văn hoặc lấy sản phẩm theo cả cây danh mục được "
           "viết bằng chú thích @Query với câu lệnh JPQL hoặc câu lệnh SQL "
           "gốc, vì viết bằng tên phương thức sẽ dài và khó đọc.")
    HINH_VE(doc, "figures/hinh_2_1_kien_truc.png",
            "Kiến trúc tổng quát của ứng dụng", width_cm=15.4)
    _bullet(doc, [
        "Tầng trình bày : khuôn mẫu Thymeleaf , tệp CSS , tệp JavaScript , "
        "tài nguyên ảnh",
        "Tầng điều khiển : điều khiển trang khách , điều khiển tài khoản , "
        "điều khiển quản trị",
        "Tầng nghiệp vụ : dịch vụ sản phẩm , dịch vụ đơn hàng , dịch vụ bài "
        "viết , dịch vụ người dùng , dịch vụ lưu trữ tệp",
        "Tầng truy cập dữ liệu : hai mươi hai giao diện kho dữ liệu",
        "Cơ sở dữ liệu MySQL gồm hai mươi ba bảng",
        "Thành phần dùng chung : lớp tư vấn mô hình toàn cục , lớp xử lý lỗi "
        "tải tệp , lớp cấu hình bảo mật , lớp cấu hình ánh xạ tài nguyên tĩnh",
    ])


def chuong_3(doc):
    doc.add_page_break()
    _muc(doc, "CHƯƠNG 3: KẾT QUẢ ĐẠT ĐƯỢC", 1)
    _phan_31(doc)
    _phan_32(doc)
    _phan_33(doc)
    _phan_34(doc)
    _phan_35(doc)
