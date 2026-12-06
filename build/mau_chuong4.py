# -*- coding: utf-8 -*-
"""Chương 4 và Tài liệu tham khảo theo MAU-BAO-CAO-CONG-NGHE-JAVA.pdf."""
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_lib import P, RICH, BULLETS, H
from mau_lib import BANG_VE


def _muc(doc, text, cap=2, page_break=False):
    if page_break:
        doc.add_page_break()
    return doc.add_heading(text, level=cap)


def _mui_ten(doc, items, indent=1.0):
    BULLETS(doc, items, char="\u2022", indent=indent, space_after=5)


def chuong_4(doc):
    doc.add_page_break()
    _muc(doc, "CHƯƠNG 4: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", 1)

    _muc(doc, "4.1. Các chức năng đã làm được", 2)
    P(doc, "Sau quá trình phân tích, thiết kế và lập trình, hệ thống đã hoàn "
           "thiện được những chức năng chính đặt ra từ đầu. Phần khách hàng "
           "gồm mười hai trang, phần quản trị gồm mười hai trang, tất cả cùng "
           "chạy trên một cơ sở dữ liệu hai mươi ba bảng.")
    _mui_ten(doc, [
        "Xây dựng cơ sở dữ liệu hai mươi ba bảng với đầy đủ khoá chính, khoá "
        "ngoại, ràng buộc duy nhất, ràng buộc kiểm tra và chỉ mục, được chia "
        "thành năm nhóm chức năng rõ ràng.",
        "Hoàn thiện chức năng đăng ký, đăng nhập và phân quyền theo ba vai "
        "trò, mật khẩu được băm bằng BCrypt trước khi lưu.",
        "Hoàn thiện phần duyệt sản phẩm: trang chủ, danh sách có bộ lọc theo "
        "cây danh mục và thương hiệu, chi tiết sản phẩm có thư viện ảnh và "
        "chọn biến thể theo quy cách.",
        "Hoàn thiện giỏ hàng lưu trong cơ sở dữ liệu, cho phép cộng dồn số "
        "lượng và kiểm tra tồn kho ở phía máy chủ.",
        "Hoàn thiện quy trình đặt hàng trọn gói trong một giao dịch: tạo đơn, "
        "sao chép chi tiết kèm đơn giá, trừ tồn kho, ghi lịch sử trạng thái "
        "và xoá giỏ hàng.",
        "Hoàn thiện tra cứu đơn hàng không cần đăng nhập, yêu cầu đúng cả mã "
        "đơn và số điện thoại, kèm dòng thời gian trạng thái.",
        "Hoàn thiện mục bài viết với bốn danh mục, đếm lượt xem và gợi ý bài "
        "liên quan.",
        "Hoàn thiện bảng điều khiển quản trị với doanh thu tháng, phân bố đơn "
        "theo trạng thái và cảnh báo tồn kho theo ngưỡng riêng từng biến thể.",
        "Hoàn thiện quản lý đơn hàng: lọc theo trạng thái, chuyển trạng thái "
        "có ghi lịch sử kèm người thực hiện, đánh dấu đã thanh toán.",
        "Hoàn thiện quản lý sản phẩm: thêm mới với mã tự sinh và đường dẫn tự "
        "sinh, sửa thông tin, thêm và xoá biến thể, tải nhiều ảnh cùng lúc.",
        "Hoàn thiện quản lý bài viết, người dùng, đánh giá và liên hệ, gồm cả "
        "tạo tài khoản mới và đặt lại mật khẩu.",
        "Hoàn thiện trang quản lý hình ảnh gom năm nhóm vị trí, với bốn lớp "
        "kiểm tra tệp tải lên và tên tệp sinh lại bằng chuỗi định danh duy "
        "nhất.",
        "Hoàn thiện phần giao diện dùng được trên cả màn hình rộng và điện "
        "thoại, đã kiểm tra không có hiện tượng tràn ngang ở mọi trang.",
    ])

    _muc(doc, "4.2. Ưu, nhược điểm", 2, page_break=True)
    P(doc, "Bên cạnh những kết quả đạt được, hệ thống còn một số điểm hạn chế "
           "xuất phát từ phạm vi của một bài tập lớn chứ không phải từ giới "
           "hạn của công nghệ. Việc nhìn thẳng vào những điểm này giúp xác "
           "định đúng hướng phát triển tiếp theo.")

    P(doc, "Ưu điểm:", bold=True, space_after=4)
    _mui_ten(doc, [
        "Cơ sở dữ liệu được thiết kế đầy đủ ngay từ đầu và đạt dạng chuẩn "
        "ba, nên việc bổ sung chức năng sau này không phải sửa lại cấu trúc "
        "bảng.",
        "Phần lớn quy tắc nghiệp vụ quan trọng được bảo vệ ở mức cơ sở dữ "
        "liệu bằng khoá ngoại, ràng buộc duy nhất và ràng buộc kiểm tra, chứ "
        "không chỉ dựa vào mã nguồn.",
        "Quy trình đặt hàng chạy trong một giao dịch duy nhất, loại bỏ khả "
        "năng sinh ra đơn hàng nửa vời hoặc trừ tồn kho mà không có đơn.",
        "Trạng thái đơn hàng được lưu thành lịch sử chứ không ghi đè, nên "
        "luôn truy được ai đã chuyển trạng thái và khi nào.",
        "Toàn bộ hình ảnh trên website được quản lý tập trung, thay được "
        "không cần sửa mã nguồn và không cần triển khai lại.",
        "Lớp kiểm tra tệp tải lên chạy nhiều lớp độc lập, chặn được cả trường "
        "hợp tệp giả mạo phần mở rộng.",
        "Mã nguồn được chia tầng rõ ràng, quy tắc nghiệp vụ tập trung ở tầng "
        "dịch vụ nên dễ kiểm thử và dễ sửa.",
        "Giao diện dùng được trên điện thoại, đã kiểm tra bằng công cụ tự "
        "động ở cả hai độ rộng màn hình.",
    ])

    P(doc, "Nhược điểm:", bold=True, space_after=4, space_before=8)
    _mui_ten(doc, [
        "Hệ thống chưa tích hợp cổng thanh toán trực tuyến; phương thức thanh "
        "toán mới ở mức ghi nhận lựa chọn của khách.",
        "Chưa có chức năng gửi email tự động cho các mốc như xác nhận đơn "
        "hàng, đổi trạng thái giao hàng hay đặt lại mật khẩu.",
        "Chưa có báo cáo thống kê theo khoảng thời gian tuỳ chọn; bảng điều "
        "khiển chỉ hiển thị doanh thu tháng hiện tại.",
        "Chưa có chức năng nhập kho tự động từ phiếu nhập; bảng phiếu nhập đã "
        "có trong cơ sở dữ liệu nhưng chưa có giao diện tương ứng.",
        "Việc tìm kiếm toàn văn mới áp dụng cho sản phẩm, chưa áp dụng cho "
        "bài viết.",
        "Chưa có phân quyền chi tiết đến từng thao tác; hai vai trò quản trị "
        "viên và nhân viên hiện có quyền như nhau trong khu quản trị.",
        "Chưa có kiểm thử tự động ở mức đơn vị cho tầng dịch vụ; việc kiểm "
        "tra hiện được thực hiện thủ công qua giao diện và qua yêu cầu HTTP.",
        "Dữ liệu mẫu còn ít so với quy mô thật của một cửa hàng, nên chưa "
        "đánh giá được hiệu năng khi số bản ghi tăng lên hàng chục nghìn.",
    ])

    _muc(doc, "4.3. Hướng phát triển", 2)
    P(doc, "Từ những hạn chế nêu trên, hướng phát triển của hệ thống được "
           "chia thành ba nhóm theo thứ tự ưu tiên: nhóm hoàn thiện nghiệp vụ "
           "còn thiếu, nhóm tăng tiện ích cho khách hàng, và nhóm chuẩn bị cho "
           "việc vận hành thật.")
    _mui_ten(doc, [
        "Bổ sung giao diện cho nghiệp vụ nhập kho: tạo phiếu nhập, chọn nhà "
        "cung cấp, nhập từng biến thể với số lượng và đơn giá, tự động cộng "
        "tồn kho khi lưu phiếu.",
        "Tích hợp cổng thanh toán trực tuyến và xử lý kết quả trả về để cập "
        "nhật trạng thái thanh toán của đơn hàng.",
        "Bổ sung hàng đợi gửi email cho các mốc xác nhận đơn, đổi trạng thái "
        "giao hàng và đặt lại mật khẩu, chạy nền để không làm chậm phản hồi.",
        "Mở rộng báo cáo thống kê theo khoảng thời gian tuỳ chọn, kèm biểu đồ "
        "doanh thu theo ngày và theo danh mục.",
        "Áp dụng tìm kiếm toàn văn cho bài viết và bổ sung bộ lọc theo thẻ nội "
        "dung.",
        "Phân quyền chi tiết đến từng thao tác, để vai trò nhân viên chỉ được "
        "xử lý đơn hàng và duyệt đánh giá mà không sửa được cấu hình hệ "
        "thống.",
        "Viết kiểm thử tự động cho tầng dịch vụ, tập trung vào các quy tắc dễ "
        "sai nhất là quy tắc ảnh chính, quy tắc chặn xoá sản phẩm và quy tắc "
        "tính lại điểm đánh giá.",
        "Bổ sung chức năng đánh dấu sản phẩm yêu thích và gợi ý sản phẩm theo "
        "lịch sử mua hàng của từng khách.",
        "Tối ưu truy vấn cho các trang danh sách bằng cách phân trang ở mức "
        "cơ sở dữ liệu và thêm chỉ mục cho những cột thường lọc.",
        "Đóng gói ứng dụng và cơ sở dữ liệu vào Docker kèm kịch bản triển "
        "khai, để việc chạy thử trên máy khác không phải cấu hình tay.",
    ])

    _muc(doc, "4.4. Bảng phân công công việc", 2, page_break=True)
    P(doc, "Bảng dưới đây ghi lại phần việc của từng thành viên trong nhóm. "
           "Cách chia việc theo nhóm bảng dữ liệu và nhóm chức năng giúp mỗi "
           "thành viên chịu trách nhiệm trọn vẹn một mạch từ thiết kế bảng "
           "đến viết mã nguồn và kiểm thử chức năng tương ứng, hạn chế việc "
           "phải chờ nhau.")
    BANG_VE(doc,
            ["STT", "Họ và tên", "Mã sinh viên", "Công việc được giao"],
            [
                ["1", "Đỗ Thiện Lĩnh", "5260095",
                 "Phân tích yêu cầu, thiết kế cơ sở dữ liệu, thiết kế mô hình "
                 "thực thể - liên kết, xây dựng tầng truy cập dữ liệu"],
                ["2", "Trần Quốc Toàn", "5260135",
                 "Xây dựng chức năng đăng nhập và phân quyền, quản lý người "
                 "dùng, trang hồ sơ khách hàng"],
                ["3", "Dương Bảo Long", "5260101",
                 "Xây dựng chức năng sản phẩm, biến thể, giỏ hàng và quy trình "
                 "đặt hàng"],
                ["4", "Trương Văn Quyết", "5260124",
                 "Xây dựng chức năng bài viết, đánh giá, liên hệ và trang quản "
                 "lý hình ảnh"],
            ],
            [1.2, 4.2, 3.0, 7.6], "Phân công công việc",
            align_cols=["c", "l", "c", "l"])


def tai_lieu(doc):
    doc.add_page_break()
    _muc(doc, "TÀI LIỆU THAM KHẢO", 1)
    ds = [
        "Trường Đại học Giao thông Vận tải, Khoa Công nghệ thông tin, "
        "Bài giảng môn Công nghệ Java, Hà Nội, 2025.",
        "Craig Walls, Spring in Action, 6th Edition, Manning Publications, "
        "2022.",
        "Rod Johnson và cộng sự, Professional Java Development with the "
        "Spring Framework, Wiley Publishing, 2005.",
        "Baron Schwartz, Peter Zaitsev, Vadim Tkachenko, High Performance "
        "MySQL, 4th Edition, O'Reilly Media, 2021.",
        "Alan Beaulieu, Learning SQL, 3rd Edition, O'Reilly Media, 2020.",
        "Martin Fowler, Patterns of Enterprise Application Architecture, "
        "Addison-Wesley, 2002.",
        "Raghu Ramakrishnan, Johannes Gehrke, Database Management Systems, "
        "3rd Edition, McGraw-Hill, 2003.",
        "Tài liệu chính thức của Spring Boot, https://spring.io/projects/"
        "spring-boot, truy cập tháng 11 năm 2025.",
        "Tài liệu chính thức của Thymeleaf, https://www.thymeleaf.org/"
        "documentation.html, truy cập tháng 11 năm 2025.",
        "Tài liệu chính thức của MySQL, https://dev.mysql.com/doc/, truy cập "
        "tháng 11 năm 2025.",
    ]
    for i, tl in enumerate(ds, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.9)
        p.paragraph_format.space_after = Pt(5)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p.add_run("[%d] " % i)
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r = p.add_run(tl)
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
