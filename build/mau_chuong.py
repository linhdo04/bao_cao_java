# -*- coding: utf-8 -*-
"""Bốn chương nội dung theo cấu trúc của MAU-BAO-CAO-CONG-NGHE-JAVA.pdf."""
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_lib import (P, RICH, BULLETS, H, TABLE, CODE, NOTE_BOX, FONT)
from mau_lib import HINH_VE, BANG_VE

GIAO_DIEN = "figures/giao-dien/%s.png"


def _muc(doc, text, cap=2, page_break=False):
    """Tiêu đề mục, dùng Heading để Word nhận vào mục lục."""
    if page_break:
        doc.add_page_break()
    h = doc.add_heading(text, level=cap)
    return h


def _bullet(doc, items, indent=1.0):
    BULLETS(doc, items, char="\u2022", indent=indent, space_after=3)


# =====================================================================
# CHƯƠNG 1
# =====================================================================
def chuong_1(doc, ngat_trang=True):
    if ngat_trang:
        doc.add_page_break()
    _muc(doc, "CHƯƠNG 1: GIỚI THIỆU", 1)

    _muc(doc, "1.1. Lý do chọn đề tài", 2)
    P(doc, "Trà Ô Long là một trong những loại trà được ưa chuộng nhất ở Việt "
           "Nam, không chỉ bởi hương vị thơm ngon mà còn bởi những lợi ích với "
           "sức khoẻ. Các nghiên cứu cho thấy trong trà Ô Long có chứa nhiều "
           "hợp chất polyphenol và các axit amin giúp hỗ trợ tiêu hoá, giảm "
           "căng thẳng và tốt cho tim mạch. Chính vì được ưa chuộng như vậy, "
           "số lượng cửa hàng và thương hiệu trà trên thị trường ngày càng gia "
           "tăng, từ những người bán nhỏ lẻ trên mạng cho đến các thương hiệu "
           "đã có nhà máy sản xuất. Điều này tạo ra một áp lực cạnh tranh lớn "
           "cho những thương hiệu mới, chưa có tên tuổi trên thị trường.")
    P(doc, "Với một thương hiệu trà như Trà Olong, việc chỉ có một hệ thống "
           "dữ liệu được quản lý bằng bảng tính hoặc bằng giấy tờ sẽ rất "
           "nhanh chóng bộc lộ hạn chế: số lượng sản phẩm tăng lên, số đơn "
           "hàng trong ngày tăng lên, và việc phải xem lại xem sản phẩm nào "
           "còn hàng, đơn hàng nào đã giao cho khách, danh mục trà nào đang "
           "bán chạy sẽ tốn rất nhiều thời gian. Đây chính là lý do mà chúng "
           "em chọn đề tài xây dựng cơ sở dữ liệu cho một website bán trà "
           "thương hiệu, cụ thể là Trà Olong.")
    P(doc, "Việc thực hiện một đề tài thực tế như vậy giúp chúng em áp dụng "
           "những kiến thức đã học của môn Công nghệ Java vào một bài toán "
           "có đầy đủ các nghiệp vụ quen thuộc: quản lý sản phẩm theo danh "
           "mục, quản lý biến thể theo quy cách đóng gói, quản lý tồn kho, "
           "quản lý đơn hàng theo trạng thái, quản lý bài viết nội dung và "
           "quản lý người dùng theo vai trò. Đây là những nghiệp vụ mà bất "
           "kỳ một hệ thống thương mại điện tử nào cũng phải có, nên kết quả "
           "của đề tài có thể dùng làm nền tảng để phát triển tiếp.")
    P(doc, "Đề tài này cũng có phạm vi rõ ràng và không quá phức tạp để triển "
           "khai. Toàn bộ hệ thống gói gọn trong một ứng dụng web chạy trên "
           "máy cá nhân, với cơ sở dữ liệu quản lý bằng MySQL và giao diện "
           "dựng bằng Thymeleaf. Nhờ vậy chúng em có thể đi sâu vào từng phần "
           "của quá trình: từ phân tích yêu cầu, thiết kế mô hình thực thể - "
           "liên kết, chuẩn hoá quan hệ đến việc viết mã nguồn cho tầng "
           "nghiệp vụ, tầng truy cập dữ liệu và tầng trình bày. Đó là một "
           "chuỗi công việc khép kín, giúp chúng em hiểu được vì sao một quyết "
           "định ở bước thiết kế lại có ảnh hưởng tới cả một loạt bước sau đó.")
    P(doc, "Thêm vào đó, đề tài còn cho phép chúng em tìm hiểu và thực hành "
           "với những kỹ thuật mà các bài tập trên lớp chưa có điều kiện "
           "làm: khoá ngoại với các quy tắc xoá khác nhau, chỉ mục phục vụ "
           "truy vấn, ràng buộc kiểm tra ở mức cơ sở dữ liệu, các cột tính "
           "toán tự động và cơ chế giao dịch khi đặt hàng. Những kỹ thuật "
           "này nghe có vẻ nhỏ nhưng lại là thứ quyết định một hệ thống có "
           "giữ được dữ liệu chính xác sau nhiều tháng vận hành hay không.")

    _muc(doc, "1.2. Giới thiệu tổng quan đề tài", 2)
    P(doc, "Bài tập lớn này tập trung vào việc xây dựng cơ sở dữ liệu và các "
           "chức năng cần thiết cho một website giới thiệu và bán các sản "
           "phẩm trà thương hiệu Trà Olong, sử dụng ngôn ngữ Java cùng bộ "
           "công nghệ Spring Boot và hệ quản trị cơ sở dữ liệu MySQL trên "
           "nền tảng web.")
    P(doc, "Về phía khách hàng, website cho phép xem trang chủ giới thiệu "
           "thương hiệu và các dòng trà, duyệt danh sách sản phẩm có bộ lọc "
           "theo danh mục và thương hiệu, xem chi tiết sản phẩm với thư viện "
           "ảnh và các quy cách đóng gói, thêm sản phẩm vào giỏ, đặt hàng và "
           "chọn phương thức thanh toán, tra cứu tình trạng đơn hàng bằng mã "
           "đơn, đọc các bài viết giới thiệu về cách pha trà và lợi ích của "
           "trà, gửi ý kiến liên hệ và tự quản lý hồ sơ cá nhân bao gồm cả "
           "ảnh đại diện.")
    P(doc, "Về phía quản trị, hệ thống có một khu vực riêng với mười hai "
           "trang, cho phép theo dõi doanh thu và số liệu tổng quan, xử lý "
           "đơn hàng qua từng trạng thái, thêm mới và chỉnh sửa sản phẩm "
           "kèm biến thể, quản lý bài viết, duyệt hoặc ẩn đánh giá của khách, "
           "xem và xử lý liên hệ, quản lý tài khoản người dùng theo vai trò, "
           "và thay thế toàn bộ hình ảnh hiển thị trên website mà không cần "
           "sửa mã nguồn.")
    P(doc, "Điểm đáng chú ý của đề tài là cơ sở dữ liệu được thiết kế đầy đủ "
           "ngay từ đầu chứ không phải mở rộng dần trong lúc viết mã nguồn. "
           "Toàn bộ mô hình gồm hai mươi ba bảng, được chia thành năm nhóm "
           "chức năng: nhóm người dùng và phân quyền, nhóm danh mục và sản "
           "phẩm, nhóm kho và nhà cung cấp, nhóm bán hàng, và nhóm nội dung "
           "cùng hệ thống. Cách chia này giúp mỗi nhóm bảng có trách nhiệm "
           "rõ ràng và giúp việc tra cứu sau này dễ dàng hơn.")
    P(doc, "Sản phẩm trà được tổ chức theo hai tầng: tầng sản phẩm mô tả "
           "thông tin chung như tên, danh mục, thương hiệu, xuất xứ, hương "
           "vị và mô tả; tầng biến thể mô tả từng quy cách bán cụ thể như "
           "hộp 50 gram hay hộp 250 gram, mỗi biến thể có mã SKU riêng, giá "
           "bán riêng và số lượng tồn riêng. Cách tổ chức này phản ánh đúng "
           "thực tế của một cửa hàng trà, nơi cùng một dòng trà được đóng "
           "thành nhiều quy cách với giá khác nhau, và việc nhập kho cũng "
           "như bán hàng đều diễn ra ở cấp biến thể chứ không phải cấp sản "
           "phẩm.")

    _muc(doc, "1.3. Sự cần thiết của đề tài", 2)
    P(doc, "Một cửa hàng trà quy mô nhỏ có thể quản lý bằng sổ sách trong "
           "vòng vài tháng đầu. Nhưng khi số lượng đơn hàng trong một ngày "
           "vượt quá con số mà một người có thể nhớ, những vấn đề bắt đầu "
           "xuất hiện. Câu hỏi đầu tiên là tồn kho: hộp trà 50 gram của dòng "
           "Thượng Hạng còn bao nhiêu hộp, đã bán cho những đơn nào. Nếu "
           "không trả lời được ngay, cửa hàng sẽ nhận đơn của khách rồi mới "
           "phát hiện là không còn hàng để giao.")
    P(doc, "Câu hỏi thứ hai là doanh thu. Chủ cửa hàng cần biết tháng này "
           "bán được bao nhiêu, dòng trà nào bán chạy nhất, danh mục nào "
           "đóng góp nhiều nhất vào doanh thu. Đây là những câu hỏi mà nếu "
           "phải cộng tay từ sổ ghi chép thì gần như không thể làm thường "
           "xuyên, và nếu không làm thường xuyên thì việc quyết định nhập "
           "thêm dòng trà nào sẽ dựa trên cảm tính.")
    P(doc, "Câu hỏi thứ ba là trạng thái đơn hàng. Khi khách gọi điện hỏi "
           "đơn của mình đang ở đâu, nhân viên cần tra được ngay đơn đó đã "
           "được xác nhận, đang giao hay đã giao xong, và ai là người xử lý "
           "ở từng bước. Nếu trạng thái chỉ được ghi nhớ trong đầu nhân "
           "viên thì khi nhân viên đó nghỉ, thông tin cũng mất theo.")
    P(doc, "Câu hỏi thứ tư là nội dung. Một website bán trà không chỉ bán "
           "hàng mà còn phải giải thích cho khách vì sao nên chọn trà này, "
           "pha như thế nào, bảo quản ra sao. Những bài viết đó cần được "
           "đăng tải, phân loại theo chủ đề và cập nhật mà không phải nhờ "
           "người viết mã nguồn. Tương tự, hình ảnh sản phẩm và hình ảnh "
           "trang trí cũng cần được thay khi có bộ ảnh mới.")
    P(doc, "Bốn câu hỏi trên tương ứng với bốn nhóm nghiệp vụ mà đề tài này "
           "giải quyết. Cơ sở dữ liệu quan hệ là công cụ phù hợp cho bài "
           "toán này vì dữ liệu có quan hệ chặt chẽ với nhau: một đơn hàng "
           "phải thuộc về một khách hàng, một dòng chi tiết đơn hàng phải "
           "trỏ tới một biến thể sản phẩm có thật, và một biến thể phải "
           "thuộc về một sản phẩm đang tồn tại. Nếu những quan hệ này chỉ "
           "được kiểm tra bằng mã nguồn mà không được ràng buộc ở mức cơ sở "
           "dữ liệu, chỉ cần một lỗi trong mã nguồn là dữ liệu sẽ mất tính "
           "nhất quán.")
    P(doc, "Cuối cùng, việc xây dựng hệ thống trên nền web là cần thiết vì "
           "khách hàng của một thương hiệu trà không giới hạn trong một "
           "thành phố. Họ có thể ở bất kỳ đâu, đặt hàng vào bất kỳ lúc nào, "
           "và không phải lúc nào cũng gọi được điện thoại trong giờ mở "
           "cửa. Một website hoạt động liên tục giải quyết được vấn đề đó, "
           "đồng thời tạo ra kênh giới thiệu thương hiệu không tốn chi phí "
           "như quảng cáo.")


# =====================================================================
# CHƯƠNG 2
# =====================================================================
def chuong_2(doc):
    doc.add_page_break()
    _muc(doc, "CHƯƠNG 2: BÀI TOÁN XÂY DỰNG WEBSITE BÁN TRÀ OLONG", 1)

    P(doc, "Chương này trình bày bài toán ở góc độ chức năng: hệ thống phải "
           "làm được những gì, mỗi chức năng phục vụ ai và dữ liệu nào được "
           "sinh ra trong quá trình sử dụng. Phần đầu của chương mô tả từng "
           "nhóm chức năng theo cách nhìn của người dùng cuối, phần sau "
           "trình bày mô hình các lớp đối tượng và mối quan hệ giữa các bảng "
           "dữ liệu được rút ra từ chính các chức năng đó.")

    _muc(doc, "2.1. Chức năng ứng dụng", 2)

    _muc(doc, "2.1.1. Đăng ký, đăng nhập và đăng xuất", 3)
    P(doc, "Chức năng đăng ký cho phép khách hàng tạo tài khoản mới bằng "
           "cách cung cấp họ tên, địa chỉ email, số điện thoại và mật khẩu. "
           "Hệ thống kiểm tra tính hợp lệ của từng trường trước khi lưu: họ "
           "tên không được để trống, email phải đúng định dạng và chưa từng "
           "được dùng, số điện thoại nếu có cũng không được trùng với tài "
           "khoản khác, mật khẩu phải có ít nhất tám ký tự và phải khớp với "
           "ô xác nhận mật khẩu. Sau khi tạo thành công, hệ thống gán cho "
           "tài khoản vai trò Khách hàng và cho phép đăng nhập ngay, không "
           "cần bước xác thực email.")
    P(doc, "Chức năng đăng nhập cho phép người dùng nhập email và mật khẩu. "
           "Hệ thống đối chiếu với mật khẩu đã được mã hoá trong cơ sở dữ "
           "liệu, nếu khớp thì tạo phiên làm việc và điều hướng người dùng "
           "về đúng trang họ đang dùng: khách hàng về trang chủ, quản trị "
           "viên và nhân viên về trang tổng quan. Nếu sai mật khẩu, hệ "
           "thống hiển thị thông báo chung chứ không nói rõ là sai email "
           "hay sai mật khẩu, nhằm tránh việc dò tìm email đã đăng ký.")
    P(doc, "Chức năng đăng xuất huỷ phiên làm việc hiện tại và đưa người "
           "dùng về trang chủ. Trong khu vực quản trị, quyền truy cập được "
           "kiểm tra ở từng yêu cầu chứ không chỉ ở lúc đăng nhập: một tài "
           "khoản khách hàng dù biết đường dẫn tới trang quản trị vẫn bị "
           "chặn và chuyển về trang đăng nhập. Ba vai trò trong hệ thống là "
           "Quản trị, Nhân viên và Khách hàng; phần lớn chức năng quản trị "
           "dùng chung cho hai vai trò đầu, riêng việc quản lý tài khoản "
           "người dùng thì chỉ Quản trị viên được phép.")

    _muc(doc, "2.1.2. Trang chủ và giới thiệu thương hiệu", 3)
    P(doc, "Trang chủ là trang giới thiệu tổng quan về thương hiệu Trà Olong. "
           "Phần đầu trang là một ảnh bìa lớn kèm dòng giới thiệu ngắn về "
           "dòng trà nổi bật nhất. Ngay bên dưới là ba ô thống kê nhanh về "
           "số sản phẩm đang bán, số dòng trà và điểm đánh giá trung bình. "
           "Tiếp theo là các khối sản phẩm nổi bật, khối giới thiệu các dòng "
           "trà theo thương hiệu, khối bài viết mới nhất và khối cam kết về "
           "chất lượng.")
    P(doc, "Điểm cần lưu ý là ảnh bìa trên trang chủ không phải ảnh gắn cứng "
           "trong mã nguồn. Ảnh này được đọc từ bảng cấu hình ảnh giao diện, "
           "và quản trị viên có thể thay bằng một ảnh khác ngay trong khu "
           "vực quản trị. Khi chưa có ảnh thay thế, hệ thống dùng ảnh mặc "
           "định đóng gói sẵn, nhờ vậy trang chủ vẫn hiển thị bình thường "
           "ngay sau khi cài đặt mà không cần nạp thêm dữ liệu.")
    P(doc, "Trang giới thiệu trình bày sâu hơn về nguồn gốc, sứ mệnh và quy "
           "trình sản xuất. Trang này cũng đọc ảnh sứ mệnh và thông tin ba "
           "dòng trà từ cơ sở dữ liệu, nên khi thương hiệu ra mắt dòng trà "
           "mới hoặc đổi ảnh, nội dung trang tự cập nhật theo.")

    _muc(doc, "2.1.3. Danh mục sản phẩm", 3)
    P(doc, "Chức năng danh mục sản phẩm cho phép khách hàng duyệt toàn bộ "
           "sản phẩm đang bán theo nhiều cách khác nhau. Khách hàng có thể "
           "xem tất cả sản phẩm, xem theo một danh mục cụ thể, xem theo "
           "thương hiệu, hoặc kết hợp cả hai. Ngoài ra còn có bộ lọc theo "
           "khoảng giá và các tuỳ chọn sắp xếp theo giá tăng dần, giá giảm "
           "dần, mới nhất hoặc bán chạy nhất.")
    P(doc, "Danh mục sản phẩm được tổ chức thành hai tầng: các danh mục gốc "
           "như Trà Ô Long, Quà tặng trà và Phụ kiện trà; dưới mỗi danh mục "
           "gốc lại có các danh mục con như trà túi lọc, trà lá rời, trà ướp "
           "hương, hộp quà Tết hay hộp quà doanh nghiệp. Khi khách hàng chọn "
           "một danh mục gốc, hệ thống hiển thị sản phẩm của cả danh mục gốc "
           "lẫn toàn bộ danh mục con, vì khách hàng quan tâm tới nhóm hàng "
           "chứ không quan tâm tới việc sản phẩm đó nằm ở tầng nào trong cây "
           "danh mục.")
    P(doc, "Mỗi thẻ sản phẩm trong danh sách hiển thị ảnh đại diện, tên sản "
           "phẩm, giá của biến thể rẻ nhất, điểm đánh giá trung bình và nhãn "
           "nổi bật nếu sản phẩm được đánh dấu. Nếu sản phẩm đã hết toàn bộ "
           "các biến thể, thẻ hiển thị trạng thái tạm hết hàng thay vì để "
           "khách bấm vào rồi mới biết.")

    _muc(doc, "2.1.4. Chi tiết sản phẩm", 3)
    P(doc, "Trang chi tiết sản phẩm là nơi khách hàng ra quyết định mua. "
           "Trang hiển thị thư viện ảnh gồm một ảnh lớn và các ảnh nhỏ bên "
           "dưới để chuyển đổi, tên sản phẩm, điểm đánh giá, giá bán, mô tả "
           "ngắn và mô tả chi tiết. Phần thông số kỹ thuật trình bày xuất "
           "xứ, thành phần, hương vị, quy cách đóng gói, nhiệt độ nước pha "
           "và hướng dẫn bảo quản.")
    P(doc, "Khối chọn quy cách hiển thị danh sách biến thể của sản phẩm, mỗi "
           "biến thể kèm tên quy cách, giá bán và số lượng còn lại. Biến thể "
           "hết hàng bị làm mờ và không cho chọn. Khách hàng chọn số lượng "
           "rồi bấm thêm vào giỏ; hệ thống kiểm tra số lượng yêu cầu không "
           "vượt quá số lượng tồn trước khi thêm. Nếu khách chưa đăng nhập, "
           "giỏ hàng vẫn hoạt động bình thường vì giỏ được lưu theo phiên, "
           "chỉ khi đặt hàng mới yêu cầu đăng nhập.")
    P(doc, "Bên dưới là phần đánh giá của khách đã mua. Mỗi đánh giá gồm số "
           "sao, tiêu đề, nội dung và tên người viết. Chỉ những đánh giá đã "
           "được quản trị viên duyệt mới hiển thị, nhờ vậy nội dung trên "
           "trang luôn được kiểm soát. Điểm đánh giá trung bình của sản phẩm "
           "được tính lại mỗi khi có đánh giá mới được duyệt, và giá trị này "
           "được lưu vào cột riêng để không phải tính lại mỗi lần hiển thị.")

    _muc(doc, "2.1.5. Giỏ hàng và đặt hàng", 3)
    P(doc, "Giỏ hàng cho phép khách hàng gom nhiều sản phẩm trước khi thanh "
           "toán. Mỗi dòng trong giỏ ghi lại biến thể được chọn, số lượng và "
           "thành tiền tạm tính. Khách hàng có thể tăng hoặc giảm số lượng "
           "trực tiếp trên trang giỏ hàng, xoá một dòng hoặc xoá toàn bộ "
           "giỏ. Khi số lượng thay đổi, hệ thống tính lại tổng tiền ngay mà "
           "không cần tải lại trang.")
    P(doc, "Trang thanh toán yêu cầu khách hàng chọn hoặc nhập địa chỉ giao "
           "hàng, chọn phương thức thanh toán và có thể nhập mã giảm giá. "
           "Địa chỉ giao hàng được lưu thành danh sách riêng để lần sau "
           "khách không phải nhập lại, và một địa chỉ có thể được đánh dấu "
           "là mặc định. Mã giảm giá được kiểm tra cả về thời hạn, số lượt "
           "sử dụng còn lại và giá trị đơn hàng tối thiểu trước khi áp dụng.")
    P(doc, "Khi khách bấm đặt hàng, hệ thống thực hiện một loạt thao tác "
           "trong cùng một giao dịch: tạo bản ghi đơn hàng, tạo các dòng chi "
           "tiết đơn hàng, trừ số lượng tồn của từng biến thể, ghi một dòng "
           "lịch sử trạng thái ban đầu, tăng lượt dùng của mã giảm giá nếu "
           "có, và xoá giỏ hàng. Nếu bất kỳ bước nào thất bại, toàn bộ giao "
           "dịch được huỷ để không có chuyện đơn hàng được tạo mà tồn kho "
           "không bị trừ, hoặc tồn kho bị trừ mà đơn hàng không được tạo.")

    _muc(doc, "2.1.6. Tra cứu đơn hàng", 3)
    P(doc, "Khách hàng có thể tra cứu đơn hàng bằng mã đơn mà không cần đăng "
           "nhập, vì trên thực tế nhiều khách đặt hàng xong không tạo tài "
           "khoản. Trang tra cứu yêu cầu nhập mã đơn và số điện thoại đặt "
           "hàng, sau đó hiển thị thông tin đơn gồm ngày đặt, trạng thái "
           "hiện tại, danh sách sản phẩm, tổng tiền và lịch sử chuyển trạng "
           "thái. Việc yêu cầu thêm số điện thoại nhằm tránh trường hợp "
           "người khác đoán được mã đơn rồi xem thông tin đơn hàng của "
           "khách.")
    P(doc, "Khách hàng đã đăng nhập còn có trang đơn hàng của tôi, liệt kê "
           "toàn bộ đơn đã đặt kèm trạng thái và cho phép mở chi tiết từng "
           "đơn. Trang này cũng là nơi khách theo dõi đơn đang giao.")

    _muc(doc, "2.1.7. Bài viết và nội dung", 3)
    P(doc, "Phần nội dung của website gồm các bài viết giới thiệu kiến thức "
           "về trà. Bài viết được phân loại theo danh mục như kiến thức trà, "
           "cách pha trà, lợi ích sức khoẻ, tin tức thương hiệu. Trang danh "
           "sách bài viết hiển thị ảnh đại diện, tiêu đề, tóm tắt, tên danh "
           "mục và ngày đăng; trang chi tiết hiển thị toàn bộ nội dung cùng "
           "các bài viết liên quan cùng danh mục.")
    P(doc, "Mỗi bài viết có ba trạng thái: nháp, đã đăng và đang ẩn. Bài ở "
           "trạng thái nháp chỉ quản trị viên thấy trong khu vực quản trị; "
           "bài đã đăng hiển thị công khai; bài đang ẩn không hiển thị dù "
           "đã từng được đăng. Ngày đăng được hệ thống đặt tự động vào lần "
           "đầu tiên bài được chuyển sang trạng thái đã đăng, chứ không "
           "phải do người viết nhập tay, nhờ vậy thứ tự bài viết trên trang "
           "luôn phản ánh đúng thời điểm công bố.")

    _muc(doc, "2.1.8. Liên hệ và đánh giá", 3)
    P(doc, "Trang liên hệ cung cấp thông tin địa chỉ showroom, số điện thoại, "
           "email và giờ mở cửa, kèm một biểu mẫu để khách gửi câu hỏi. Biểu "
           "mẫu yêu cầu họ tên, email, số điện thoại và nội dung; sau khi "
           "gửi, thông tin được lưu vào bảng liên hệ với trạng thái chờ xử "
           "lý. Quản trị viên xem danh sách liên hệ và đánh dấu đã xử lý sau "
           "khi trả lời khách.")
    P(doc, "Chức năng đánh giá cho phép khách đã mua hàng gửi nhận xét về "
           "sản phẩm. Đánh giá mới được lưu ở trạng thái chờ duyệt và chỉ "
           "hiển thị sau khi quản trị viên chấp nhận. Quản trị viên có thể "
           "duyệt hoặc từ chối từng đánh giá, và khi duyệt thì điểm trung "
           "bình của sản phẩm được tính lại ngay.")

    _muc(doc, "2.1.9. Hồ sơ người dùng", 3)
    P(doc, "Trang hồ sơ cho phép khách hàng xem và cập nhật thông tin cá "
           "nhân gồm họ tên, số điện thoại, ngày sinh, giới tính và ảnh đại "
           "diện. Ảnh đại diện được tải lên trực tiếp từ máy khách, hệ thống "
           "kiểm tra định dạng và dung lượng trước khi lưu, sau đó thay thế "
           "ảnh cũ. Khách cũng có thể gỡ ảnh để quay về hiển thị chữ cái "
           "đầu của tên.")
    P(doc, "Trang hồ sơ còn có phần đổi mật khẩu, yêu cầu nhập mật khẩu "
           "hiện tại trước khi đặt mật khẩu mới, và phần quản lý sổ địa chỉ "
           "giao hàng với khả năng thêm, xoá và đặt một địa chỉ làm mặc định.")

    _muc(doc, "2.1.10. Khu vực quản trị", 3)
    P(doc, "Khu vực quản trị là một ứng dụng con với thanh điều hướng riêng "
           "gồm mười hai mục. Trang tổng quan hiển thị doanh thu, số đơn "
           "hàng theo từng trạng thái, số sản phẩm sắp hết hàng và biểu đồ "
           "doanh thu theo tháng. Trang đơn hàng liệt kê toàn bộ đơn kèm bộ "
           "lọc theo trạng thái; trang chi tiết đơn cho phép chuyển đơn sang "
           "trạng thái kế tiếp và đánh dấu đã thanh toán.")
    P(doc, "Trang sản phẩm liệt kê sản phẩm kèm ảnh thu nhỏ, mã, giá và "
           "trạng thái, có ô tìm kiếm theo tên. Trang thêm sản phẩm cho phép "
           "nhập đầy đủ thông tin mô tả, chọn danh mục và thương hiệu, tải "
           "lên nhiều ảnh cùng lúc, và tạo biến thể đầu tiên ngay trong cùng "
           "một lần lưu. Trang sửa sản phẩm dùng chung biểu mẫu với trang "
           "thêm, khác ở chỗ hiển thị thêm danh sách biến thể hiện có với "
           "khả năng thêm hoặc xoá từng biến thể.")
    P(doc, "Trang hình ảnh là nơi quản lý tập trung toàn bộ hình ảnh của "
           "website, chia thành năm nhóm: ảnh sản phẩm, ảnh đại diện bài "
           "viết, logo thương hiệu, ảnh đại diện người dùng và ảnh giao diện. "
           "Bốn nhóm đầu gắn với từng bản ghi cụ thể trong cơ sở dữ liệu; "
           "nhóm thứ năm gắn với các vị trí cố định trên giao diện như ảnh "
           "bìa trang chủ, ảnh khối sứ mệnh, bản đồ showroom và ảnh hai trang "
           "đăng nhập, đăng ký. Mọi ảnh đều được kiểm tra dung lượng, định "
           "dạng và nội dung trước khi lưu, và có thể gỡ để quay về ảnh mặc "
           "định.")
    P(doc, "Các trang còn lại gồm quản lý bài viết với khả năng thêm, sửa, "
           "xoá và đổi trạng thái; quản lý đánh giá với khả năng duyệt hoặc "
           "từ chối; quản lý liên hệ với khả năng đánh dấu đã xử lý; và quản "
           "lý người dùng với khả năng tạo tài khoản mới, đổi vai trò, đổi "
           "trạng thái và đặt lại mật khẩu.")

    _muc(doc, "2.2. Sơ đồ các lớp trong gói model", 2)
    P(doc, "Tầng mô hình dữ liệu của hệ thống gồm hai mươi ba lớp thực thể, "
           "mỗi lớp ánh xạ tới một bảng trong cơ sở dữ liệu. Các lớp được "
           "đặt trong gói vn.olongtra.entity và tuân theo cùng một quy ước: "
           "dùng chú thích JPA để khai báo bảng và khoá chính, khai báo quan "
           "hệ bằng các chú thích ManyToOne hoặc OneToMany, và dùng kiểu dữ "
           "liệu Java phù hợp với kiểu cột trong cơ sở dữ liệu.")
    P(doc, "Sơ đồ lớp dưới đây trình bày các lớp thực thể cùng những thuộc "
           "tính chính và quan hệ giữa chúng. Để sơ đồ còn đọc được trên "
           "khổ giấy A4, một số thuộc tính ít quan trọng như ngày tạo, ngày "
           "cập nhật hay các trường mô tả dài được lược bớt; toàn bộ danh "
           "sách cột đầy đủ được trình bày ở phụ lục.")
    HINH_VE(doc, "figures/quan-he/00-so-do-lop.png",
            "Sơ đồ các lớp trong gói model", width_cm=16.0)

    _muc(doc, "2.3. Quan hệ giữa các bảng", 2)
    P(doc, "Phần này xét từng quan hệ giữa các bảng theo cách mà mẫu báo cáo "
           "trình bày: với mỗi cặp bảng, nêu lý do nghiệp vụ dẫn tới quan hệ "
           "đó và xác định bản số. Có tất cả mười chín quan hệ trực tiếp "
           "đáng chú ý; các quan hệ còn lại là quan hệ phụ thuộc đơn giản "
           "được trình bày trong mô hình tổng thể ở mục sau.")
    _muc(doc, "2.3.1. Xét quan hệ giữa từng bảng", 3)

    _quan_he(doc, "figures/quan-he/01-nguoi-dung-don-hang.png",
             "Xét thực thể NGUOI_DUNG và DON_HANG",
             "Một khách hàng có thể đặt một hoặc nhiều đơn hàng trong suốt "
             "thời gian sử dụng website, nhưng mỗi đơn hàng chỉ thuộc về "
             "duy nhất một khách hàng. Vì vậy quan hệ giữa NGUOI_DUNG và "
             "DON_HANG là quan hệ một - nhiều. Khoá ngoại nguoi_dung_id được "
             "đặt ở bảng DON_HANG, và thuộc tính ngày đặt hàng nằm ngay "
             "trong bảng đơn hàng vì mỗi đơn chỉ có một thời điểm đặt.")

    _quan_he(doc, "figures/quan-he/02-don-hang-chi-tiet.png",
             "Xét thực thể DON_HANG và CHI_TIET_DON_HANG",
             "Một đơn hàng có thể gồm một hoặc nhiều dòng sản phẩm, và mỗi "
             "dòng chi tiết chỉ thuộc về duy nhất một đơn hàng. Quan hệ giữa "
             "hai thực thể là một - nhiều. Bảng chi tiết đóng vai trò bảng "
             "trung gian giải quyết quan hệ nhiều - nhiều giữa đơn hàng và "
             "biến thể sản phẩm, đồng thời mang thêm hai thuộc tính của "
             "chính liên kết là số lượng mua và đơn giá tại thời điểm mua.")

    _quan_he(doc, "figures/quan-he/03-bien-the-chi-tiet.png",
             "Xét thực thể BIEN_THE_SAN_PHAM và CHI_TIET_DON_HANG",
             "Một biến thể sản phẩm có thể xuất hiện trong nhiều dòng chi "
             "tiết của nhiều đơn hàng khác nhau, nhưng mỗi dòng chi tiết chỉ "
             "trỏ tới đúng một biến thể. Quan hệ là một - nhiều tính từ phía "
             "biến thể. Điều đáng chú ý là đơn giá được chép vào bảng chi "
             "tiết thay vì đọc lại từ bảng biến thể, vì giá bán có thể thay "
             "đổi về sau và đơn hàng cũ phải giữ đúng giá tại thời điểm "
             "khách mua.")

    _quan_he(doc, "figures/quan-he/04-san-pham-bien-the.png",
             "Xét thực thể SAN_PHAM và BIEN_THE_SAN_PHAM",
             "Một sản phẩm trà được đóng thành một hoặc nhiều quy cách, mỗi "
             "quy cách là một biến thể có mã SKU, giá bán và số lượng tồn "
             "riêng. Mỗi biến thể chỉ thuộc về đúng một sản phẩm. Quan hệ "
             "giữa hai bảng là một - nhiều. Việc tách biến thể ra khỏi sản "
             "phẩm là cần thiết vì cùng một dòng trà hộp 50 gram và hộp 250 "
             "gram có giá khác nhau và tồn kho cũng phải đếm riêng.")

    _quan_he(doc, "figures/quan-he/05-danh-muc-san-pham.png",
             "Xét thực thể DANH_MUC và SAN_PHAM",
             "Một sản phẩm chỉ thuộc về duy nhất một danh mục, trong khi một "
             "danh mục có thể chứa một hoặc nhiều sản phẩm. Quan hệ là một - "
             "nhiều. Ràng buộc này được đặt ở mức cơ sở dữ liệu với kiểu xoá "
             "RESTRICT, nghĩa là không thể xoá một danh mục khi vẫn còn sản "
             "phẩm thuộc danh mục đó, nhờ vậy không bao giờ có sản phẩm mồ "
             "côi không thuộc danh mục nào.")

    _quan_he(doc, "figures/quan-he/06-thuong-hieu-san-pham.png",
             "Xét thực thể THUONG_HIEU và SAN_PHAM",
             "Một thương hiệu trà cung cấp một hoặc nhiều sản phẩm, và mỗi "
             "sản phẩm chỉ thuộc về một thương hiệu. Quan hệ là một - nhiều "
             "với khoá ngoại thuong_hieu_id nằm ở bảng sản phẩm. Việc tách "
             "thương hiệu thành bảng riêng thay vì lưu tên thương hiệu dưới "
             "dạng chuỗi giúp tránh sai sót khi một thương hiệu được gõ tên "
             "theo nhiều cách khác nhau ở các sản phẩm khác nhau.")

    _quan_he(doc, "figures/quan-he/07-san-pham-hinh-anh.png",
             "Xét thực thể SAN_PHAM và HINH_ANH_SAN_PHAM",
             "Một sản phẩm có thể có một hoặc nhiều ảnh, và mỗi ảnh chỉ "
             "thuộc về một sản phẩm. Quan hệ là một - nhiều. Bảng ảnh có "
             "thêm hai thuộc tính riêng là cờ đánh dấu ảnh chính và thứ tự "
             "hiển thị, cho phép quản trị viên chọn ảnh nào đại diện cho sản "
             "phẩm trong danh sách và sắp xếp thứ tự các ảnh trong thư viện. "
             "Kiểu xoá là CASCADE: xoá sản phẩm thì ảnh cũng bị xoá theo.")

    _quan_he(doc, "figures/quan-he/08-san-pham-danh-gia.png",
             "Xét thực thể SAN_PHAM và DANH_GIA",
             "Một sản phẩm có thể nhận nhiều đánh giá từ nhiều khách hàng "
             "khác nhau, và mỗi đánh giá chỉ gắn với một sản phẩm. Quan hệ "
             "là một - nhiều. Bảng đánh giá còn có khoá ngoại trỏ tới người "
             "dùng để biết ai đã viết đánh giá, cùng trạng thái duyệt cho "
             "biết đánh giá đã được công khai hay chưa.")

    _quan_he(doc, "figures/quan-he/09-danh-muc-tu-than.png",
             "Xét thực thể DANH_MUC với chính nó",
             "Mỗi danh mục có thể có một hoặc nhiều danh mục con, và mỗi "
             "danh mục con chỉ thuộc về một danh mục cha. Đây là quan hệ một "
             "- nhiều nhưng khoá ngoại trỏ về chính bảng danh mục, hay còn "
             "gọi là quan hệ đệ quy. Cột danh_muc_cha_id cho phép nhận giá "
             "trị NULL đối với các danh mục gốc, nhờ vậy cùng một bảng vừa "
             "lưu được danh mục gốc vừa lưu được danh mục con mà không cần "
             "bảng phụ.")

    _quan_he(doc, "figures/quan-he/10-nha-cung-cap-phieu.png",
             "Xét thực thể NHA_CUNG_CAP và PHIEU_NHAP",
             "Một nhà cung cấp có thể cung cấp hàng qua nhiều phiếu nhập "
             "khác nhau ở nhiều thời điểm, trong khi mỗi phiếu nhập chỉ ghi "
             "nhận hàng từ đúng một nhà cung cấp. Quan hệ là một - nhiều. "
             "Phiếu nhập lưu thêm người lập phiếu và ngày nhập để phục vụ "
             "việc đối chiếu sau này.")

    _quan_he(doc, "figures/quan-he/11-phieu-nhap-chi-tiet.png",
             "Xét thực thể PHIEU_NHAP và CHI_TIET_PHIEU_NHAP",
             "Một phiếu nhập gồm một hoặc nhiều dòng chi tiết, mỗi dòng ứng "
             "với một biến thể được nhập. Mỗi dòng chi tiết chỉ thuộc về một "
             "phiếu nhập. Quan hệ là một - nhiều. Bảng chi tiết lưu số lượng "
             "nhập, đơn giá nhập và thành tiền; thành tiền là cột sinh tự "
             "động bằng biểu thức số lượng nhân đơn giá nên không thể bị "
             "nhập sai lệch.")

    _quan_he(doc, "figures/quan-he/12-vai-tro-nguoi-dung.png",
             "Xét thực thể VAI_TRO và NGUOI_DUNG",
             "Một vai trò được gán cho một hoặc nhiều người dùng, và mỗi "
             "người dùng chỉ có đúng một vai trò. Quan hệ là một - nhiều. Ba "
             "vai trò trong hệ thống là Quản trị, Nhân viên và Khách hàng. "
             "Việc tách vai trò thành bảng riêng thay vì dùng chuỗi giúp "
             "việc kiểm tra quyền trong mã nguồn dựa trên một mã vai trò cố "
             "định thay vì so sánh chuỗi tự do.")

    _quan_he(doc, "figures/quan-he/13-nguoi-dung-dia-chi.png",
             "Xét thực thể NGUOI_DUNG và DIA_CHI_GIAO_HANG",
             "Một khách hàng có thể lưu nhiều địa chỉ giao hàng, ví dụ địa "
             "chỉ nhà và địa chỉ cơ quan, trong khi mỗi địa chỉ chỉ thuộc về "
             "một khách hàng. Quan hệ là một - nhiều. Bảng địa chỉ có thêm "
             "cờ đánh dấu địa chỉ mặc định, và khi người dùng đặt một địa "
             "chỉ làm mặc định thì các địa chỉ còn lại được bỏ cờ trước, nhờ "
             "vậy không bao giờ có hai địa chỉ cùng là mặc định.")

    _quan_he(doc, "figures/quan-he/14-nguoi-dung-gio-hang.png",
             "Xét thực thể NGUOI_DUNG và GIO_HANG",
             "Mỗi khách hàng đã đăng nhập có đúng một giỏ hàng được lưu "
             "thường trực, và mỗi giỏ hàng thuộc về đúng một khách hàng. "
             "Quan hệ là một - một. Ràng buộc duy nhất trên cột "
             "nguoi_dung_id bảo đảm điều này ở mức cơ sở dữ liệu, nên dù mã "
             "nguồn có lỗi thì cũng không thể sinh ra hai giỏ hàng cho cùng "
             "một người.")

    _quan_he(doc, "figures/quan-he/15-gio-hang-chi-tiet.png",
             "Xét thực thể GIO_HANG và CHI_TIET_GIO_HANG",
             "Một giỏ hàng chứa một hoặc nhiều dòng chi tiết, mỗi dòng ứng "
             "với một biến thể được chọn. Mỗi dòng chi tiết chỉ thuộc về một "
             "giỏ hàng. Quan hệ là một - nhiều. Bảng chi tiết giỏ hàng lưu "
             "số lượng và đơn giá tạm tính; khi khách đặt hàng thành công, "
             "các dòng này được chuyển thành các dòng chi tiết đơn hàng rồi "
             "giỏ được xoá.")

    _quan_he(doc, "figures/quan-he/16-danh-muc-bai-viet.png",
             "Xét thực thể DANH_MUC_BAI_VIET và BAI_VIET",
             "Một danh mục bài viết chứa một hoặc nhiều bài viết, và mỗi bài "
             "viết thuộc về một danh mục. Quan hệ là một - nhiều, nhưng "
             "được khai báo cho phép NULL: bài viết chưa được phân loại vẫn "
             "lưu được và vẫn hiển thị, chỉ là không xuất hiện khi lọc theo "
             "danh mục. Kiểu xoá là SET NULL, nên khi xoá một danh mục thì "
             "bài viết không bị xoá theo mà chỉ mất phân loại.")

    _quan_he(doc, "figures/quan-he/17-nguoi-dung-bai-viet.png",
             "Xét thực thể NGUOI_DUNG và BAI_VIET",
             "Một người dùng có thể viết một hoặc nhiều bài viết, và mỗi bài "
             "viết có đúng một tác giả. Quan hệ là một - nhiều với kiểu xoá "
             "SET NULL: khi một nhân viên nghỉ việc và bị xoá khỏi hệ thống, "
             "các bài viết họ đã viết vẫn còn, chỉ mất thông tin tác giả. "
             "Đây là lựa chọn có chủ ý vì nội dung đã công bố không nên biến "
             "mất theo tài khoản.")

    _quan_he(doc, "figures/quan-he/18-don-hang-lich-su.png",
             "Xét thực thể DON_HANG và LICH_SU_TRANG_THAI_DON_HANG",
             "Một đơn hàng trải qua nhiều trạng thái từ khi đặt đến khi giao "
             "xong, mỗi lần chuyển trạng thái sinh ra một dòng lịch sử. Mỗi "
             "dòng lịch sử chỉ thuộc về một đơn hàng. Quan hệ là một - "
             "nhiều. Bảng lịch sử lưu trạng thái trước, trạng thái sau, thời "
             "điểm chuyển và người thực hiện, nhờ vậy có thể dựng lại toàn "
             "bộ quá trình xử lý của một đơn hàng kể cả khi trạng thái hiện "
             "tại đã bị ghi đè.")

    _quan_he(doc, "figures/quan-he/19-ma-giam-gia-don.png",
             "Xét thực thể MA_GIAM_GIA và DON_HANG",
             "Một mã giảm giá có thể được áp dụng cho nhiều đơn hàng cho tới "
             "khi hết số lượt sử dụng, và mỗi đơn hàng có thể dùng tối đa "
             "một mã. Quan hệ là một - nhiều. Kiểu xoá là SET NULL để khi "
             "một mã hết hiệu lực và bị xoá, các đơn hàng đã dùng mã đó vẫn "
             "giữ nguyên số tiền đã giảm trong cột riêng.")

    _muc(doc, "2.3.2. Mô hình EER giữa các bảng", 3)
    P(doc, "Từ mười chín quan hệ vừa xét cùng các quan hệ phụ còn lại, mô "
           "hình thực thể - liên kết tổng thể của hệ thống được trình bày "
           "như hình dưới đây. Sơ đồ gồm hai mươi ba thực thể được nhóm theo "
           "năm nhóm chức năng và hiển thị đầy đủ khoá chính, khoá ngoại "
           "cùng bản số của từng quan hệ.")
    HINH_VE(doc, "figures/hinh_3_2_mo_hinh_quan_he.png",
            "Mô hình thực thể - liên kết", width_cm=16.0, max_h_cm=18.4)


def _quan_he(doc, path, tieu_de, doan):
    P(doc, tieu_de, bold=True, align="justify", indent=0, space_after=3,
      space_before=8, keep=True)
    P(doc, doan, space_after=4)
    HINH_VE(doc, path, tieu_de.replace("Xét thực thể ", "Quan hệ "),
            width_cm=10.6)
