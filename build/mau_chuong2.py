# -*- coding: utf-8 -*-
"""Chương 2 theo MAU-BAO-CAO-CONG-NGHE-JAVA.pdf."""
from docx.shared import Cm
from docx_lib import P, RICH, BULLETS, TABLE
from mau_lib import HINH_VE, BANG_VE

QH = "figures/quan-he/%s.png"


def _muc(doc, text, cap=2, page_break=False):
    if page_break:
        doc.add_page_break()
    return doc.add_heading(text, level=cap)


def _bullet(doc, items, indent=1.0):
    BULLETS(doc, items, char="\u2022", indent=indent, space_after=3)


# --------------------------------------------------------------------- 2.1
def _phan_21(doc):
    _muc(doc, "2.1. Chức năng ứng dụng", 2)
    P(doc, "Trước khi bắt tay vào thiết kế cơ sở dữ liệu, chúng em đã liệt kê "
           "toàn bộ các chức năng mà website cần có. Danh sách này được xây "
           "dựng theo hai hướng: đi từ nhu cầu của khách hàng khi mua trà, và "
           "đi từ nhu cầu của người quản trị khi vận hành cửa hàng. Mỗi chức "
           "năng sau đó được đối chiếu với một nhóm bảng dữ liệu để bảo đảm "
           "không có chức năng nào cần lưu trữ mà lại thiếu bảng.")

    _muc(doc, "2.1.1. Đăng nhập, đăng ký và quên mật khẩu", 3)
    P(doc, "Khách hàng có thể tự tạo tài khoản bằng họ tên, email, số điện "
           "thoại và mật khẩu. Hệ thống kiểm tra email và số điện thoại chưa "
           "được dùng bởi tài khoản khác, yêu cầu mật khẩu dài ít nhất tám "
           "ký tự và hai lần nhập phải khớp nhau. Sau khi tạo, tài khoản được "
           "gán vai trò KHACHHANG và đánh dấu đã xác thực bằng email.")
    P(doc, "Chức năng đăng nhập dùng cơ chế xác thực của Spring Security. "
           "Người dùng nhập email và mật khẩu, hệ thống đối chiếu mật khẩu đã "
           "băm bằng BCrypt lưu trong cột mat_khau của bảng nguoi_dung. Nếu "
           "đúng, một phiên làm việc được tạo và người dùng được đưa về trang "
           "trước đó. Ba vai trò ADMIN, NHANVIEN và KHACHHANG quyết định "
           "người đó được vào khu vực nào: hai vai trò đầu vào được trang "
           "quản trị, vai trò thứ ba chỉ vào được khu vực khách hàng.")

    _muc(doc, "2.1.2. Trang chủ", 3)
    P(doc, "Trang chủ là nơi giới thiệu thương hiệu và dẫn khách đi tiếp. "
           "Trang gồm một khối ảnh lớn ở đầu, ba ô thống kê ngắn về số dòng "
           "trà, số năm hoạt động và thời gian giao hàng, khối sản phẩm nổi "
           "bật lấy từ những sản phẩm có cột noi_bat bằng đúng, khối giới "
           "thiệu ba dòng trà chủ lực lấy từ bảng thuong_hieu, và khối bài "
           "viết mới nhất lấy từ bảng bai_viet sắp xếp theo ngay_dang giảm "
           "dần. Toàn bộ ảnh trong khối đầu trang và ảnh nền các khối khác "
           "được quản trị viên thay trực tiếp từ khu quản trị, không phải "
           "sửa mã nguồn.")

    _muc(doc, "2.1.3. Danh mục và tìm kiếm sản phẩm", 3)
    P(doc, "Trang danh sách sản phẩm cho phép duyệt theo cây danh mục hai "
           "cấp. Những danh mục gốc gồm Trà Ô Long, Quà tặng trà và Phụ kiện "
           "trà; dưới Trà Ô Long có các danh mục con là túi lọc, lá rời và "
           "ướp hương; dưới Quà tặng trà có hộp quà Tết và hộp quà doanh "
           "nghiệp. Khi chọn một danh mục gốc, hệ thống lấy cả sản phẩm của "
           "các danh mục con bằng một truy vấn đệ quy, nhờ vậy khách không "
           "phải bấm vào từng danh mục con.")
    P(doc, "Bộ lọc phụ cho phép lọc theo thương hiệu và sắp xếp theo giá "
           "tăng dần, giảm dần hoặc theo mức độ nổi bật. Ô tìm kiếm ở đầu "
           "trang dùng chỉ mục FULLTEXT trên hai cột ten_san_pham và "
           "mo_ta_ngan, kết hợp với điều kiện lọc theo trạng thái đang bán. "
           "Cách này cho kết quả nhanh hơn so với việc dùng mệnh đề LIKE "
           "trên toàn bộ mười nghìn bản ghi, và cho phép tìm theo từ khoá "
           "nằm giữa tên sản phẩm.")

    _muc(doc, "2.1.4. Chi tiết sản phẩm", 3)
    P(doc, "Trang chi tiết hiển thị thư viện ảnh của sản phẩm, trong đó ảnh "
           "có cột la_anh_chinh bằng đúng được đưa lên đầu tiên nhờ mệnh đề "
           "sắp xếp trong ánh xạ của thực thể. Bên cạnh ảnh là tên sản phẩm, "
           "tên thương hiệu, điểm đánh giá trung bình và số lượt xem. Phần "
           "dưới liệt kê các biến thể theo từng quy cách đóng gói, mỗi biến "
           "thể có giá bán riêng và số lượng tồn riêng; biến thể hết hàng bị "
           "làm mờ và không chọn được.")
    P(doc, "Các thông tin mô tả như thành phần, hương vị, xuất xứ, quy cách "
           "đóng gói, nhiệt độ pha và hướng dẫn bảo quản được trình bày "
           "thành các khối riêng để khách dễ tra cứu. Cuối trang là phần "
           "đánh giá của khách đã mua, mỗi đánh giá gồm số sao, tiêu đề và "
           "nội dung, và một khối sản phẩm cùng danh mục để gợi ý.")

    _muc(doc, "2.1.5. Giỏ hàng và đặt hàng", 3)
    P(doc, "Giỏ hàng được lưu trong cơ sở dữ liệu chứ không chỉ trong phiên "
           "làm việc, nhờ vậy khách đóng trình duyệt rồi mở lại vẫn thấy hàng "
           "đã chọn. Mỗi tài khoản có đúng một giỏ hàng, mỗi dòng trong giỏ "
           "trỏ tới một biến thể sản phẩm và ghi số lượng. Khi khách thêm một "
           "biến thể đã có trong giỏ, hệ thống cộng dồn số lượng thay vì tạo "
           "dòng mới, và kiểm tra số lượng cộng dồn không vượt quá tồn kho.")
    P(doc, "Trang thanh toán yêu cầu chọn địa chỉ giao hàng đã lưu hoặc nhập "
           "địa chỉ mới, chọn phương thức thanh toán và có thể nhập mã giảm "
           "giá. Khi xác nhận, hệ thống tạo bản ghi trong bảng don_hang, sao "
           "chép từng dòng giỏ hàng sang bảng chi_tiet_don_hang kèm đơn giá "
           "tại thời điểm mua, trừ số lượng tồn của từng biến thể, ghi một "
           "dòng vào bảng lich_su_trang_thai_don_hang và xoá giỏ hàng. Toàn "
           "bộ các bước này nằm trong một giao dịch, nên nếu một bước thất "
           "bại thì không có đơn hàng nửa vời nào được ghi lại.")

    _muc(doc, "2.1.6. Tra cứu đơn hàng", 3)
    P(doc, "Khách không cần đăng nhập vẫn tra được tình trạng đơn bằng mã đơn "
           "hàng và số điện thoại đặt hàng. Hệ thống đối chiếu cả hai thông "
           "tin để tránh việc người lạ đoán mã đơn rồi xem được đơn của "
           "người khác. Kết quả trả về gồm danh sách sản phẩm trong đơn, "
           "tổng tiền, trạng thái hiện tại và lịch sử chuyển trạng thái kèm "
           "thời điểm và ghi chú của từng bước.")

    _muc(doc, "2.1.7. Bài viết nội dung", 3)
    P(doc, "Website có một mục bài viết riêng, chia theo danh mục như kiến "
           "thức trà, cách pha trà, lợi ích sức khoẻ và tin thương hiệu. Mỗi "
           "bài viết có tiêu đề, đường dẫn thân thiện, ảnh đại diện, tóm tắt "
           "và nội dung đầy đủ. Bài viết được đánh số lượt xem mỗi lần có "
           "người mở, và ở cuối mỗi bài có danh sách bài viết liên quan cùng "
           "danh mục do hệ thống tự chọn. Chỉ những bài có trạng thái đã đăng "
           "mới hiển thị với khách; bài ở trạng thái nháp hoặc đang ẩn vẫn "
           "lưu trong cơ sở dữ liệu để quản trị viên xem lại.")

    _muc(doc, "2.1.8. Liên hệ và đánh giá", 3)
    P(doc, "Trang liên hệ hiển thị địa chỉ showroom, số điện thoại, email, "
           "giờ mở cửa và một bản đồ minh hoạ do quản trị viên tự thay ảnh. "
           "Biểu mẫu liên hệ ghi lại họ tên, email, số điện thoại, chủ đề và "
           "nội dung vào bảng lien_he, kèm trạng thái mặc định là chưa xử lý "
           "để nhân viên theo dõi.")
    P(doc, "Khách đã mua hàng có thể gửi đánh giá cho từng sản phẩm. Đánh "
           "giá mới ở trạng thái chờ duyệt và chỉ hiển thị sau khi quản trị "
           "viên đồng ý, nhờ vậy ngăn được nội dung quảng cáo hoặc xúc phạm. "
           "Sau mỗi lần duyệt hoặc xoá, hệ thống tính lại điểm trung bình của "
           "sản phẩm từ các đánh giá đã duyệt và ghi vào cột diem_danh_gia.")

    _muc(doc, "2.1.9. Hồ sơ khách hàng", 3)
    P(doc, "Mỗi khách hàng có một trang hồ sơ gồm bốn phần: thông tin cá "
           "nhân, ảnh đại diện, danh sách địa chỉ giao hàng và lịch sử đơn "
           "hàng. Khách sửa được họ tên, số điện thoại, giới tính và ngày "
           "sinh; đổi ảnh đại diện bằng cách tải ảnh lên; thêm hoặc xoá địa "
           "chỉ giao hàng; và đổi mật khẩu sau khi nhập đúng mật khẩu hiện "
           "tại. Mọi thao tác đều xác định người dùng từ phiên đăng nhập chứ "
           "không từ tham số trên đường dẫn, nên không thể sửa hộ hồ sơ của "
           "người khác.")

    _muc(doc, "2.1.10. Bảng điều khiển quản trị", 3)
    P(doc, "Trang tổng quan dành cho quản trị viên và nhân viên, hiển thị "
           "doanh thu trong tháng, số đơn hàng theo từng trạng thái, số "
           "lượng sản phẩm đang bán, số lượng bài viết, số đánh giá chờ "
           "duyệt và danh sách biến thể sắp hết hàng. Các con số này được "
           "tính bằng truy vấn đếm và truy vấn tổng hợp trực tiếp trên cơ sở "
           "dữ liệu, không lưu sẵn, nhờ vậy luôn khớp với dữ liệu thật.")

    _muc(doc, "2.1.11. Quản lý đơn hàng", 3)
    P(doc, "Danh sách đơn hàng có bộ lọc theo trạng thái và ô tìm theo mã "
           "đơn hoặc tên khách. Trang chi tiết đơn hiển thị thông tin người "
           "nhận, danh sách sản phẩm kèm số lượng và đơn giá, tiền hàng, "
           "tiền giảm, phí vận chuyển và tổng thanh toán. Nhân viên chuyển "
           "đơn sang trạng thái kế tiếp bằng một danh sách chọn; mỗi lần "
           "chuyển, hệ thống ghi thêm một dòng vào bảng lịch sử trạng thái "
           "kèm người thực hiện, nên luôn truy được ai đã làm gì và khi nào. "
           "Đơn đã giao còn có thêm thao tác đánh dấu đã thanh toán.")

    _muc(doc, "2.1.12. Quản lý sản phẩm và biến thể", 3)
    P(doc, "Đây là phần nghiệp vụ nhiều bảng nhất. Khi thêm một sản phẩm "
           "mới, hệ thống tự sinh mã theo mẫu OL- kèm ba chữ số, tự sinh "
           "đường dẫn từ tên sản phẩm sau khi bỏ dấu tiếng Việt và thêm hậu "
           "tố số nếu đường dẫn đã tồn tại. Biểu mẫu bắt buộc chọn danh mục, "
           "chọn thương hiệu và nhập giá niêm yết, đồng thời cho phép tải "
           "lên nhiều ảnh ngay khi tạo và khai báo biến thể đầu tiên.")
    P(doc, "Trang sửa sản phẩm dùng chung biểu mẫu với trang thêm mới, chỉ "
           "khác ở chỗ đã có dữ liệu điền sẵn. Tại đây quản trị viên thêm "
           "hoặc xoá từng biến thể, mỗi biến thể có mã SKU, tên quy cách, "
           "khối lượng, giá bán, giá khuyến mại, số lượng tồn và ngưỡng cảnh "
           "báo hết hàng. Sản phẩm đã phát sinh đơn hàng sẽ không xoá được vì "
           "khoá ngoại từ bảng chi tiết đơn hàng chặn lại; khi đó hệ thống "
           "hướng dẫn chuyển sang trạng thái ngừng bán để giữ lịch sử.")

    _muc(doc, "2.1.13. Quản lý bài viết, người dùng và hình ảnh", 3)
    P(doc, "Bài viết được thêm mới và chỉnh sửa trong cùng một biểu mẫu, có "
           "ô chọn danh mục, ô tải ảnh đại diện và ô chọn trạng thái. Tác "
           "giả của bài được lấy từ tài khoản đang đăng nhập, ngày đăng do hệ "
           "thống đặt khi bài chuyển sang trạng thái đã đăng.")
    P(doc, "Trang người dùng cho phép tạo tài khoản mới với vai trò và trạng "
           "thái chọn sẵn, đổi vai trò của một tài khoản đã có, và đặt lại "
           "mật khẩu khi khách quên. Mật khẩu luôn được băm trước khi lưu, kể "
           "cả khi quản trị viên đặt lại hộ.")
    P(doc, "Trang hình ảnh gom mọi vị trí dùng ảnh trên website vào một chỗ, "
           "chia thành năm nhóm: ảnh sản phẩm, ảnh bài viết, logo thương "
           "hiệu, ảnh người dùng và ảnh giao diện. Ảnh tải lên được kiểm tra "
           "qua nhiều lớp: dung lượng không quá năm megabyte, phần mở rộng "
           "thuộc nhóm ảnh cho phép, kiểu nội dung khai báo phải khớp, và tệp "
           "phải giải mã được thành ảnh thật. Tên tệp được sinh lại bằng "
           "chuỗi định danh duy nhất nên tên gốc không bao giờ được dùng làm "
           "đường dẫn, tránh được việc ghi đè hoặc thoát ra ngoài thư mục.")


# --------------------------------------------------------------------- 2.2
def _phan_22(doc):
    _muc(doc, "2.2. Sơ đồ các lớp trong gói model", 2, page_break=True)
    P(doc, "Tầng mô hình dữ liệu của hệ thống gồm hai mươi ba lớp thực thể, "
           "mỗi lớp ánh xạ tới đúng một bảng trong cơ sở dữ liệu. Các lớp "
           "được đặt trong gói vn.olongtra.entity, dùng chú thích @Entity và "
           "@Table để chỉ rõ tên bảng, dùng @Id cùng @GeneratedValue với "
           "chiến lược IDENTITY cho khoá chính tự tăng, và dùng @Column để "
           "ràng buộc độ dài cùng tính bắt buộc của từng trường.")
    P(doc, "Quan hệ giữa các lớp được khai báo theo hai chiều: phía nhiều dùng "
           "@ManyToOne trỏ về phía một, phía một dùng @OneToMany với thuộc "
           "tính mappedBy trỏ ngược lại. Ba quan hệ một chiều được khai báo "
           "riêng vì phía còn lại không cần duyệt ngược, gồm chi tiết đơn "
           "hàng trỏ tới biến thể, chi tiết phiếu nhập trỏ tới biến thể, và "
           "lịch sử trạng thái trỏ tới đơn hàng. Việc chọn chiều khai báo ảnh "
           "hưởng trực tiếp tới số câu truy vấn phát sinh khi hiển thị một "
           "trang, nên chúng em chỉ khai báo hai chiều ở những cặp thực sự "
           "cần duyệt cả hai hướng.")
    P(doc, "Các trường kiểu ngày giờ dùng LocalDateTime và LocalDate của gói "
           "java.time thay cho kiểu Date cũ, vì hai kiểu mới không có múi giờ "
           "ẩn bên trong và in ra đúng định dạng Việt Nam mà không cần cấu "
           "hình thêm. Các trường tiền tệ dùng BigDecimal với độ chính xác "
           "mười hai chữ số và không có phần thập phân, phù hợp với đơn vị "
           "đồng của Việt Nam và tránh được sai số làm tròn của kiểu số thực.")
    P(doc, "Một số lớp có thêm phương thức được đánh dấu @PrePersist để điền "
           "giá trị mặc định trước khi ghi, ví dụ lớp hình ảnh sản phẩm tự "
           "đặt thứ tự bằng không và cờ ảnh chính bằng sai nếu người tạo "
           "không truyền vào. Cách này giữ cho tầng nghiệp vụ không phải lặp "
           "lại cùng một đoạn gán giá trị ở nhiều chỗ.")
    HINH_VE(doc, "figures/hinh_3_3_bieu_do_lop.png",
            "Sơ đồ lớp của gói model", width_cm=15.6)


# --------------------------------------------------------------------- 2.3
QUAN_HE_MO_TA = [
    ("01-nguoi-dung-don-hang", "Khách hàng và đơn hàng",
     "Mỗi khách hàng có thể đặt nhiều đơn hàng, mỗi đơn hàng chỉ thuộc về "
     "một khách hàng. Khoá ngoại nguoi_dung_id nằm ở bảng đơn hàng, cho phép "
     "nhiều đơn cùng trỏ về một người. Khi một tài khoản bị xoá, các đơn của "
     "người đó cũng bị xoá theo, nên trên thực tế tài khoản đã có đơn hàng sẽ "
     "được chuyển sang trạng thái bị khoá thay vì xoá."),
    ("02-don-hang-chi-tiet", "Đơn hàng và chi tiết đơn hàng",
     "Mỗi đơn hàng gồm nhiều dòng chi tiết, mỗi dòng chi tiết chỉ thuộc một "
     "đơn hàng. Bảng chi tiết đóng vai trò bảng nối giữa đơn hàng và biến "
     "thể sản phẩm, đồng thời mang thêm hai thuộc tính riêng là số lượng và "
     "đơn giá tại thời điểm mua. Đơn giá được sao chép chứ không tham chiếu, "
     "vì giá bán của sản phẩm có thể thay đổi về sau mà hoá đơn cũ phải giữ "
     "nguyên con số đã thoả thuận."),
    ("03-bien-the-chi-tiet", "Biến thể sản phẩm và chi tiết đơn hàng",
     "Một biến thể sản phẩm có thể xuất hiện trong nhiều dòng chi tiết của "
     "nhiều đơn hàng khác nhau. Đây là quan hệ bắt buộc phải chặn xoá: nếu "
     "một biến thể đã từng được bán thì không được xoá khỏi cơ sở dữ liệu, "
     "vì xoá đi sẽ làm mất căn cứ của những hoá đơn cũ. Chính ràng buộc này "
     "là lý do hệ thống chỉ cho chuyển sản phẩm sang trạng thái ngừng bán."),
    ("04-san-pham-bien-the", "Sản phẩm và biến thể sản phẩm",
     "Mỗi sản phẩm có nhiều biến thể theo quy cách đóng gói, mỗi biến thể chỉ "
     "thuộc một sản phẩm. Đây là quan hệ phản ánh cách bán hàng thực tế của "
     "cửa hàng trà: cùng một dòng trà Thượng Hạng được đóng hộp 50 gram, 100 "
     "gram và 250 gram với giá khác nhau, nhưng thông tin mô tả, xuất xứ và "
     "hương vị thì dùng chung ở cấp sản phẩm."),
    ("05-danh-muc-san-pham", "Danh mục và sản phẩm",
     "Mỗi sản phẩm thuộc về một danh mục, mỗi danh mục chứa nhiều sản phẩm. "
     "Khoá ngoại danh_muc_id là bắt buộc, nên không thể tồn tại sản phẩm "
     "không thuộc danh mục nào. Khi truy vấn theo danh mục gốc, hệ thống lấy "
     "thêm mã của các danh mục con bằng một truy vấn đệ quy trên chính bảng "
     "danh mục."),
    ("06-thuong-hieu-san-pham", "Thương hiệu và sản phẩm",
     "Mỗi sản phẩm gắn với một thương hiệu, mỗi thương hiệu có nhiều sản "
     "phẩm. Ba thương hiệu hiện có là Nguyên Bản, Cao Sơn và Thượng Hạng, "
     "mỗi thương hiệu gắn với một vùng trồng và một năm thành lập khác nhau. "
     "Thương hiệu được dùng làm bộ lọc phụ bên cạnh bộ lọc danh mục."),
    ("07-san-pham-hinh-anh", "Sản phẩm và hình ảnh sản phẩm",
     "Mỗi sản phẩm có nhiều ảnh, mỗi ảnh chỉ thuộc một sản phẩm. Bảng ảnh có "
     "thêm hai thuộc tính riêng là thứ tự hiển thị và cờ đánh dấu ảnh chính. "
     "Quy tắc nghiệp vụ là mỗi sản phẩm chỉ có tối đa một ảnh chính; khi đặt "
     "một ảnh làm ảnh chính, hệ thống bỏ cờ ở các ảnh còn lại trước khi gán, "
     "và nếu ảnh chính bị xoá thì ảnh kế tiếp được đôn lên."),
    ("08-san-pham-danh-gia", "Sản phẩm và đánh giá",
     "Mỗi sản phẩm nhận được nhiều đánh giá, mỗi đánh giá chỉ thuộc một sản "
     "phẩm và do một khách hàng viết. Bảng đánh giá có hai khoá ngoại, một "
     "trỏ về sản phẩm và một trỏ về người dùng. Điểm trung bình của sản phẩm "
     "được tính lại sau mỗi lần duyệt hoặc xoá đánh giá, chứ không tính lại "
     "mỗi lần hiển thị trang."),
    ("09-danh-muc-tu-than", "Danh mục tự tham chiếu",
     "Bảng danh mục tự tham chiếu chính nó qua khoá ngoại danh_muc_cha_id, "
     "tạo thành cấu trúc cây hai cấp. Một danh mục gốc có cột này bằng rỗng, "
     "một danh mục con trỏ về danh mục gốc của nó. Cách tổ chức này cho phép "
     "mở rộng thành ba cấp trở lên mà không phải sửa cấu trúc bảng, chỉ cần "
     "thêm bản ghi với khoá ngoại trỏ tới cấp trên."),
    ("10-nha-cung-cap-phieu", "Nhà cung cấp và phiếu nhập",
     "Mỗi nhà cung cấp gắn với nhiều phiếu nhập kho, mỗi phiếu nhập chỉ do "
     "một nhà cung cấp phát hành. Phiếu nhập ghi lại ngày nhập, tổng tiền và "
     "người lập phiếu. Quan hệ này cho phép truy ngược từ một lô hàng về "
     "nguồn gốc của nó khi cần kiểm tra chất lượng."),
    ("11-phieu-nhap-chi-tiet", "Phiếu nhập và chi tiết phiếu nhập",
     "Mỗi phiếu nhập gồm nhiều dòng chi tiết, mỗi dòng ứng với một biến thể "
     "được nhập với số lượng và đơn giá nhập riêng. Đây là cặp bảng song "
     "song với cặp đơn hàng và chi tiết đơn hàng: một bên ghi dòng tiền đi "
     "ra khi nhập kho, một bên ghi dòng tiền vào khi bán."),
    ("12-vai-tro-nguoi-dung", "Vai trò và người dùng",
     "Mỗi người dùng được gán một vai trò, mỗi vai trò có thể được gán cho "
     "nhiều người. Ba vai trò hiện có là quản trị viên, nhân viên và khách "
     "hàng. Vai trò quyết định quyền vào khu vực quản trị và tập thao tác "
     "được phép thực hiện; việc kiểm tra quyền được thực hiện ở tầng bảo mật "
     "chứ không chỉ ẩn nút trên giao diện."),
    ("13-nguoi-dung-dia-chi", "Người dùng và địa chỉ giao hàng",
     "Mỗi khách hàng lưu được nhiều địa chỉ giao hàng, mỗi địa chỉ thuộc một "
     "khách hàng. Địa chỉ gồm người nhận, số điện thoại, tỉnh thành, quận "
     "huyện, phường xã và địa chỉ chi tiết. Một địa chỉ có thể được đánh dấu "
     "là mặc định để điền sẵn ở trang thanh toán, giúp khách không phải nhập "
     "lại mỗi lần mua."),
    ("14-nguoi-dung-gio-hang", "Người dùng và giỏ hàng",
     "Mỗi khách hàng có đúng một giỏ hàng và mỗi giỏ hàng thuộc đúng một "
     "khách hàng, đây là quan hệ một-một. Ràng buộc duy nhất trên cột khoá "
     "ngoại bảo đảm điều đó. Giỏ hàng được lưu trong cơ sở dữ liệu chứ không "
     "lưu trong phiên làm việc, nhờ vậy khách đóng trình duyệt rồi mở lại "
     "vẫn còn hàng đã chọn."),
    ("15-gio-hang-chi-tiet", "Giỏ hàng và chi tiết giỏ hàng",
     "Mỗi giỏ hàng chứa nhiều dòng chi tiết, mỗi dòng ứng với một biến thể và "
     "một số lượng. Cặp cột giỏ hàng và biến thể được đánh chỉ mục duy nhất "
     "để bảo đảm một biến thể chỉ xuất hiện một lần trong giỏ; khi khách "
     "thêm lại cùng biến thể, hệ thống cộng dồn số lượng vào dòng đã có."),
    ("16-danh-muc-bai-viet", "Danh mục bài viết và bài viết",
     "Mỗi bài viết thuộc một danh mục bài viết, mỗi danh mục chứa nhiều bài. "
     "Khác với danh mục sản phẩm, danh mục bài viết chỉ có một cấp vì số "
     "lượng chủ đề ít và không cần chia nhỏ thêm. Khoá ngoại cho phép rỗng, "
     "nên bài viết chưa phân loại vẫn lưu được."),
    ("17-nguoi-dung-bai-viet", "Người dùng và bài viết",
     "Mỗi bài viết do một người dùng viết, mỗi người dùng có thể viết nhiều "
     "bài. Khoá ngoại tác giả được đặt quy tắc xoá là chuyển về rỗng thay vì "
     "xoá theo, để bài viết vẫn còn khi tài khoản của người viết bị xoá."),
    ("18-don-hang-lich-su", "Đơn hàng và lịch sử trạng thái",
     "Mỗi đơn hàng có nhiều bản ghi lịch sử trạng thái, mỗi bản ghi ứng với "
     "một lần chuyển trạng thái. Bảng lịch sử ghi trạng thái cũ, trạng thái "
     "mới, thời điểm chuyển, người thực hiện và ghi chú. Nhờ bảng này mà "
     "trạng thái hiện tại của đơn không chỉ là một con số mà có cả quá trình "
     "dẫn tới nó."),
    ("19-ma-giam-gia-don", "Mã giảm giá và đơn hàng",
     "Mỗi mã giảm giá có thể áp dụng cho nhiều đơn hàng, mỗi đơn hàng dùng "
     "nhiều nhất một mã. Bảng mã giảm giá lưu loại giảm theo số tiền hoặc "
     "theo phần trăm, giá trị giảm, giá trị đơn tối thiểu, số lượt dùng tối "
     "đa và khoảng thời gian hiệu lực. Số lượt đã dùng được đếm từ bảng đơn "
     "hàng để tránh phải cập nhật hai nơi."),
]


def _phan_23(doc):
    _muc(doc, "2.3. Quan hệ giữa các bảng", 2, page_break=True)
    P(doc, "Cơ sở dữ liệu gồm hai mươi ba bảng với hai mươi sáu khoá ngoại "
           "tạo thành mười chín mối quan hệ. Phần này xét từng mối quan hệ "
           "một, ghi rõ bản số, phía đặt khoá ngoại và quy tắc xoá được chọn. "
           "Quy tắc xoá không phải chi tiết phụ: nó quyết định dữ liệu nào "
           "được phép biến mất cùng dữ liệu nào, và mỗi lựa chọn ở đây đều "
           "xuất phát từ một tình huống nghiệp vụ cụ thể.")

    _muc(doc, "2.3.1. Xét quan hệ giữa từng bảng", 3)
    P(doc, "Với mỗi quan hệ dưới đây, hình vẽ minh hoạ hai bảng và đường nối "
           "ghi bản số ở hai đầu. Ký hiệu 1 đặt ở phía bảng có khoá chính "
           "được tham chiếu, ký hiệu N đặt ở phía bảng chứa khoá ngoại. Toàn "
           "bộ các khoá ngoại đều được đặt chỉ mục để truy vấn theo chiều "
           "ngược không phải quét toàn bảng.")
    for ten_tep, ten_ngan, mo_ta in QUAN_HE_MO_TA:
        P(doc, mo_ta)
        HINH_VE(doc, QH % ten_tep, "Quan hệ giữa " + ten_ngan.lower(),
                width_cm=13.0)

    _muc(doc, "2.3.2. Mô hình EER giữa các bảng", 3, page_break=True)
    P(doc, "Khi ghép mười chín quan hệ trên lại thành một sơ đồ duy nhất, ta "
           "được mô hình thực thể - liên kết mở rộng của toàn hệ thống. Sơ đồ "
           "dưới đây trình bày hai mươi ba thực thể cùng các đường nối, mỗi "
           "đường nối ghi rõ bản số ở hai đầu. Các thực thể được xếp theo năm "
           "nhóm chức năng để sơ đồ dễ đọc: nhóm người dùng và phân quyền ở "
           "phía trên, nhóm danh mục và sản phẩm ở giữa, nhóm kho và nhà cung "
           "cấp bên trái, nhóm bán hàng bên phải, nhóm nội dung và hệ thống ở "
           "phía dưới.")
    P(doc, "Mô hình này đạt dạng chuẩn ba: mọi thuộc tính không khoá đều phụ "
           "thuộc đầy đủ vào khoá chính, không có phụ thuộc bắc cầu giữa các "
           "thuộc tính không khoá. Hai trường hợp dễ vi phạm đã được xử lý "
           "đúng: thông tin thương hiệu không lặp trong bảng sản phẩm mà tách "
           "thành bảng riêng, và thông tin khách hàng không lặp trong bảng "
           "đơn hàng mà chỉ giữ lại bản sao các trường cần thiết cho hoá đơn "
           "như tên người nhận và địa chỉ giao, vì đó là dữ liệu tại thời "
           "điểm mua chứ không phải dữ liệu tham chiếu.")
    HINH_VE(doc, "figures/hinh_3_2_mo_hinh_quan_he.png",
            "Mô hình thực thể - liên kết mở rộng của hệ thống", width_cm=15.8)


def chuong_2(doc):
    doc.add_page_break()
    _muc(doc, "CHƯƠNG 2: BÀI TOÁN QUẢN LÝ CỬA HÀNG TRÀ", 1)
    _phan_21(doc)
    _phan_22(doc)
    _phan_23(doc)
