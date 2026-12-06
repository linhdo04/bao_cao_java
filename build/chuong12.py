# -*- coding: utf-8 -*-
"""Chương 1 và Chương 2."""
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_lib import P, RICH, BULLETS, H, TABLE, FIGURE, CAPTION, CODE, NOTE_BOX


def chuong_1(doc):
    H(doc, "CHƯƠNG 1. GIỚI THIỆU ĐỀ TÀI", level=1, page_break_before=True)

    H(doc, "1.1. Lý do chọn đề tài", level=2)
    P(doc, "Thương mại điện tử tại Việt Nam đã bước qua giai đoạn thử nghiệm và "
           "trở thành kênh bán hàng chủ lực của nhiều doanh nghiệp. Theo báo cáo "
           "của các đơn vị nghiên cứu thị trường, quy mô thị trường bán lẻ trực "
           "tuyến nước ta tăng trưởng hai chữ số liên tục trong gần một thập kỷ "
           "qua. Sự thay đổi này không chỉ tác động tới các sàn thương mại điện "
           "tử lớn mà còn mở ra cơ hội cho những doanh nghiệp vừa và nhỏ kinh "
           "doanh nông sản, đặc sản vùng miền – nhóm hàng hoá mà người mua có "
           "nhu cầu tìm hiểu nguồn gốc, quy trình sản xuất trước khi quyết định "
           "chi tiền.")
    P(doc, "Với các thương hiệu trà, website không chỉ là nơi niêm yết giá. Đó "
           "còn là nơi kể câu chuyện về vùng nguyên liệu, về cách hái và sao "
           "trà, về người làm ra sản phẩm. Người tiêu dùng mua trà thường mua "
           "kèm niềm tin: cùng một cân trà, chênh lệch giá giữa hàng chợ và "
           "hàng thương hiệu có thể gấp ba đến gấp năm lần, và phần chênh lệch "
           "ấy được trả cho câu chuyện thương hiệu nhiều hơn là cho khối lượng "
           "lá trà. Vì vậy một website vừa giới thiệu vừa bán hàng là mô hình "
           "phù hợp với đặc thù kinh doanh này hơn một trang bán hàng thuần tuý.")
    P(doc, "Trà Ô Long là một nhóm sản phẩm có đặc điểm kỹ thuật đáng chú ý. "
           "Trong phân loại trà theo mức độ oxy hoá, trà xanh gần như không "
           "oxy hoá, trà đen oxy hoá hoàn toàn, còn Ô Long nằm ở khoảng giữa: "
           "lá trà được làm héo và lên men một phần rồi sao khô, nhờ đó giữ "
           "được hương hoa đặc trưng và hậu vị ngọt kéo dài. Chính đặc điểm "
           "này khiến Ô Long có nhiều dòng khác nhau về độ cao vùng trồng, "
           "mức lên men và hương ướp, và mỗi dòng lại được đóng gói theo nhiều "
           "quy cách: hộp 20 túi lọc dùng cho văn phòng, gói 200 gram lá rời "
           "cho người pha ấm, hộp quà cho dịp lễ Tết.")
    P(doc, "Từ góc độ kỹ thuật, sự đa dạng ấy đặt ra một bài toán dữ liệu cụ "
           "thể. Nếu chỉ có một bảng sản phẩm phẳng, mỗi quy cách đóng gói sẽ "
           "phải trở thành một dòng sản phẩm riêng, kéo theo việc nhân bản "
           "toàn bộ phần mô tả, hình ảnh, câu chuyện thương hiệu – vừa lãng "
           "phí vừa dễ sai lệch khi cập nhật, và không thể quản lý tồn kho "
           "theo từng quy cách một cách sạch sẽ. Bài toán đúng ở đây là tách "
           "phần thông tin chung của sản phẩm khỏi phần đơn vị bán thực tế, "
           "tức là mô hình sản phẩm – biến thể, đi kèm là hệ thống kho, giá, "
           "khuyến mại và đơn hàng tham chiếu tới biến thể chứ không tham "
           "chiếu tới sản phẩm.")
    P(doc, "Đề tài số 24 mà em được giao – “Xây dựng cơ sở dữ liệu hệ thống "
           "website giới thiệu và bán các sản phẩm trà thương hiệu Trà Olong” "
           "– đúng là bài toán nêu trên. Xuất phát từ những lý do đó, em chọn "
           "đề tài này làm nội dung đồ án môn học Công nghệ Java, với trọng "
           "tâm đặt vào phần phân tích và thiết kế cơ sở dữ liệu, đồng thời "
           "cài đặt thử nghiệm để chứng minh mô hình thiết kế là khả thi.")

    H(doc, "1.2. Mục tiêu của đề tài", level=2)
    P(doc, "Đề tài hướng tới các mục tiêu sau đây:")
    BULLETS(doc, [
        [("Mục tiêu 1 – Phân tích nghiệp vụ: ", True, False),
         ("làm rõ quy trình giới thiệu và bán sản phẩm trà Olong, xác định các "
          "tác nhân tham gia và những thao tác mà mỗi tác nhân cần thực hiện "
          "trên dữ liệu.", False, False)],
        [("Mục tiêu 2 – Thiết kế cơ sở dữ liệu: ", True, False),
         ("xây dựng mô hình thực thể – liên kết, chuyển đổi sang mô hình quan "
          "hệ, chuẩn hoá tới dạng chuẩn ba (3NF), bổ sung đầy đủ ràng buộc "
          "toàn vẹn và chỉ mục phục vụ truy vấn.", False, False)],
        [("Mục tiêu 3 – Cài đặt và kiểm chứng: ", True, False),
         ("viết mã lệnh SQL định nghĩa dữ liệu, sinh bộ dữ liệu mẫu có ý "
          "nghĩa nghiệp vụ và kiểm chứng các ràng buộc bằng những ca thử có "
          "chủ đích.", False, False)],
        [("Mục tiêu 4 – Xây dựng tầng truy cập dữ liệu bằng Java: ", True, False),
         ("ánh xạ cơ sở dữ liệu sang các lớp Java bằng JPA/Hibernate, xây dựng "
          "lớp repository và lớp nghiệp vụ để chứng minh schema dùng được từ "
          "phía ứng dụng.", False, False)],
        [("Mục tiêu 5 – Đánh giá và đề xuất: ", True, False),
         ("nhìn lại những điểm mạnh, điểm hạn chế của mô hình đã thiết kế và "
          "nêu hướng phát triển tiếp theo.", False, False)],
    ])

    H(doc, "1.3. Đối tượng và phạm vi nghiên cứu", level=2)
    H(doc, "1.3.1. Đối tượng nghiên cứu", level=3, page_break_before=False)
    P(doc, "Đối tượng nghiên cứu của đề tài là dữ liệu và các quy tắc nghiệp "
           "vụ phát sinh trong hoạt động giới thiệu và bán lẻ trực tuyến sản "
           "phẩm trà thương hiệu Trà Olong: thông tin sản phẩm và biến thể đóng "
           "gói, thông tin kho và nhập hàng, thông tin khách hàng và sổ địa chỉ, "
           "giỏ hàng và đơn hàng, khuyến mại, đánh giá sản phẩm và nội dung "
           "giới thiệu thương hiệu.")
    H(doc, "1.3.2. Phạm vi nghiên cứu", level=3)
    P(doc, "Về phía người dùng, hệ thống phục vụ ba nhóm tác nhân: khách hàng "
           "(mua hàng và đọc nội dung giới thiệu), nhân viên (vận hành nghiệp "
           "vụ bán hàng và kho) và quản trị viên (quản lý người dùng, phân "
           "quyền, xem báo cáo và nhật ký).")
    P(doc, "Về phía nghiệp vụ, đề tài tập trung vào bán lẻ trực tuyến trong "
           "lãnh thổ Việt Nam, đơn vị tiền tệ là đồng Việt Nam, địa chỉ theo "
           "ba cấp hành chính và số điện thoại theo định dạng Việt Nam.")
    P(doc, "Những nội dung nằm ngoài phạm vi của đề tài, được xác định rõ để "
           "tránh hiểu nhầm về mức độ hoàn thiện của sản phẩm:")
    BULLETS(doc, [
        "Không tích hợp cổng thanh toán thật; phương thức thanh toán chỉ được "
        "ghi nhận ở mức dữ liệu (COD, chuyển khoản, ví điện tử).",
        "Không tích hợp API của đơn vị vận chuyển; phí vận chuyển được tính "
        "theo quy tắc nội bộ đơn giản.",
        "Không xử lý đa ngôn ngữ và đa tiền tệ.",
        "Không xây dựng ứng dụng di động; giao diện chỉ ở mức mô phỏng để minh "
        "hoạ luồng dữ liệu.",
        "Không đi sâu vào hạ tầng triển khai thực tế như cân bằng tải, sao lưu "
        "tự động hay giám sát hệ thống.",
    ])

    H(doc, "1.4. Phương pháp thực hiện", level=2)
    P(doc, "Đề tài được thực hiện theo trình tự sau, mỗi bước đều có sản phẩm "
           "đầu ra kiểm chứng được:")
    thu_tu = [
        ("1", "Khảo sát mô hình bán trà trực tuyến",
         "Xem cách các website thương hiệu trà trong và ngoài nước tổ chức "
         "thông tin sản phẩm, quy cách đóng gói và luồng đặt hàng.",
         "Danh sách chức năng và thuộc tính dữ liệu cần có"),
        ("2", "Đặc tả yêu cầu",
         "Phân rã yêu cầu thành yêu cầu chức năng và yêu cầu phi chức năng, "
         "gắn mỗi yêu cầu với một tác nhân.",
         "Bảng yêu cầu chức năng, bảng yêu cầu phi chức năng"),
        ("3", "Vẽ mô hình thực thể – liên kết",
         "Xác định thực thể, thuộc tính, quan hệ và bản số; kiểm tra vòng lặp "
         "tham chiếu trước khi chuyển đổi.",
         "Sơ đồ ER"),
        ("4", "Chuyển đổi sang mô hình quan hệ",
         "Áp dụng quy tắc chuyển đổi: thực thể mạnh thành bảng, quan hệ 1-n "
         "thành khoá ngoại, quan hệ n-n thành bảng trung gian.",
         "Danh sách bảng và khoá"),
        ("5", "Chuẩn hoá",
         "Kiểm tra từng bảng theo 1NF, 2NF, 3NF; ghi lại những trường hợp cố ý "
         "phi chuẩn hoá kèm lý do.",
         "Bảng đạt 3NF kèm danh mục ngoại lệ"),
        ("6", "Bổ sung ràng buộc và chỉ mục",
         "Khai báo khoá ngoại, ràng buộc duy nhất, ràng buộc CHECK, chỉ mục "
         "đơn và chỉ mục tổ hợp, chỉ mục FULLTEXT.",
         "Kịch bản DDL đầy đủ"),
        ("7", "Cài đặt và nạp dữ liệu mẫu",
         "Chạy kịch bản DDL trên MySQL 8, sinh dữ liệu mẫu có quan hệ nhất "
         "quán giữa các bảng.",
         "Cơ sở dữ liệu chạy được"),
        ("8", "Kiểm thử ràng buộc",
         "Cố tình vi phạm từng ràng buộc để xác nhận CSDL từ chối đúng.",
         "Bảng kết quả kiểm thử"),
        ("9", "Xây dựng tầng Java",
         "Sinh lớp entity, repository, service; kiểm tra ánh xạ khớp với "
         "schema thực tế.",
         "Mã nguồn Java"),
    ]
    TABLE(doc, ["Bước", "Công việc", "Nội dung", "Sản phẩm đầu ra"],
          [[a, b, c, d] for a, b, c, d in thu_tu],
          [1.2, 3.6, 6.6, 3.6], size=10,
          align_cols=["c", "l", "l", "l"],
          caption="Bảng 1.1. Trình tự thực hiện đề tài")

    H(doc, "1.5. Bố cục báo cáo", level=2)
    P(doc, "Ngoài phần mở đầu, kết luận, tài liệu tham khảo và phụ lục, nội "
           "dung báo cáo được tổ chức thành năm chương:")
    BULLETS(doc, [
        [("Chương 1 – Giới thiệu đề tài", True, False),
         (": trình bày lý do chọn đề tài, mục tiêu, đối tượng, phạm vi, phương "
          "pháp thực hiện và bố cục báo cáo.", False, False)],
        [("Chương 2 – Cơ sở lý thuyết và công nghệ sử dụng", True, False),
         (": hệ thống hoá các khái niệm về cơ sở dữ liệu quan hệ, chuẩn hoá, "
          "ràng buộc toàn vẹn; giới thiệu kiến trúc MVC, Spring Boot, JPA và "
          "MySQL.", False, False)],
        [("Chương 3 – Phân tích và thiết kế hệ thống", True, False),
         (": khảo sát hiện trạng, xác định tác nhân và yêu cầu, vẽ biểu đồ use "
          "case và sơ đồ phân cấp chức năng, thiết kế 23 bảng dữ liệu kèm từ "
          "điển dữ liệu và danh mục ràng buộc.", False, False)],
        [("Chương 4 – Cài đặt và kết quả", True, False),
         (": môi trường cài đặt, kịch bản tạo lập CSDL, tầng truy cập dữ liệu "
          "bằng Java, dữ liệu mẫu, kết quả kiểm thử ràng buộc và các truy vấn "
          "thống kê.", False, False)],
        [("Chương 5 – Kết luận và hướng phát triển", True, False),
         (": tổng kết kết quả đạt được, nêu hạn chế và đề xuất hướng mở rộng.",
          False, False)],
    ])


def chuong_2(doc):
    H(doc, "CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG", level=1,
      page_break_before=True)

    H(doc, "2.1. Cơ sở dữ liệu quan hệ", level=2)
    H(doc, "2.1.1. Khái niệm cơ bản", level=3)
    P(doc, "Cơ sở dữ liệu quan hệ tổ chức dữ liệu thành các bảng (quan hệ), mỗi "
           "bảng gồm các cột (thuộc tính) và các dòng (bộ giá trị). Mô hình "
           "này do Edgar F. Codd đề xuất năm 1970 và tới nay vẫn là nền tảng "
           "của phần lớn hệ thống thông tin nghiệp vụ, nhờ nền tảng toán học "
           "vững chắc và khả năng bảo đảm tính nhất quán dữ liệu.")
    P(doc, "Một số khái niệm cần dùng trong báo cáo:")
    BULLETS(doc, [
        [("Khoá chính (Primary Key): ", True, False),
         ("một hoặc nhiều cột xác định duy nhất mỗi dòng trong bảng. Khoá "
          "chính không được NULL và không được trùng.", False, False)],
        [("Khoá dự tuyển (Candidate Key): ", True, False),
         ("tập cột tối thiểu có thể dùng làm khoá chính. Một bảng có thể có "
          "nhiều khoá dự tuyển, một trong số đó được chọn làm khoá chính.", False, False)],
        [("Khoá ngoại (Foreign Key): ", True, False),
         ("cột tham chiếu tới khoá chính của bảng khác, dùng để biểu diễn quan "
          "hệ giữa hai bảng và bảo đảm tính toàn vẹn tham chiếu.", False, False)],
        [("Chỉ mục (Index): ", True, False),
         ("cấu trúc phụ trợ giúp tăng tốc truy vấn theo một hoặc nhiều cột, "
          "đánh đổi bằng dung lượng lưu trữ và chi phí ghi.", False, False)],
        [("Ràng buộc CHECK: ", True, False),
         ("điều kiện logic mà mọi dòng trong bảng phải thoả mãn. MySQL chỉ "
          "hỗ trợ CHECK thực sự từ phiên bản 8.0.16.", False, False)],
    ])

    H(doc, "2.1.2. Toàn vẹn dữ liệu", level=3)
    P(doc, "Toàn vẹn dữ liệu là tập hợp các quy tắc bảo đảm dữ liệu luôn đúng "
           "và nhất quán. Trong mô hình quan hệ có bốn loại chính:")
    P(doc, "Toàn vẹn thực thể yêu cầu khoá chính không được NULL và không được "
           "trùng, bảo đảm mỗi dòng là một thực thể phân biệt được. Toàn vẹn "
           "tham chiếu yêu cầu mọi giá trị khoá ngoại phải trỏ tới một dòng "
           "tồn tại trong bảng được tham chiếu, hoặc phải là NULL nếu quan hệ "
           "là tuỳ chọn. Toàn vẹn miền giá trị giới hạn dữ liệu trong phạm vi "
           "kiểu dữ liệu và điều kiện nghiệp vụ cho phép, thường được cài đặt "
           "bằng kiểu dữ liệu, ENUM, ràng buộc CHECK hoặc ràng buộc duy nhất. "
           "Toàn vẹn do người dùng định nghĩa bao gồm các quy tắc nghiệp vụ "
           "phức tạp hơn, thường phải cài đặt ở tầng ứng dụng hoặc bằng "
           "trigger.")
    P(doc, "Đề tài này đặt nguyên tắc: quy tắc nào CSDL kiểm tra được một cách "
           "rẻ và chắc chắn thì khai báo ngay trong CSDL; quy tắc nào cần đọc "
           "dữ liệu khác rồi mới quyết định thì đặt ở tầng nghiệp vụ trong "
           "một giao dịch. Cách phân chia này được phân tích cụ thể ở mục 3.6.")

    H(doc, "2.1.3. Chuẩn hoá", level=3)
    P(doc, "Chuẩn hoá là quá trình phân rã các bảng để loại bỏ dư thừa dữ liệu "
           "và các bất thường khi thêm, sửa, xoá. Ba dạng chuẩn đầu tiên là "
           "đủ cho hầu hết hệ thống nghiệp vụ:")
    TABLE(doc, ["Dạng chuẩn", "Điều kiện", "Bất thường nếu vi phạm"],
          [["1NF", "Mọi thuộc tính đều là nguyên tố, không chứa danh sách "
                   "hoặc tập hợp giá trị trong một ô.",
            "Không thể truy vấn một phần tử trong danh sách; khó đánh chỉ mục."],
           ["2NF", "Đạt 1NF và mọi thuộc tính không khoá phụ thuộc đầy đủ "
                   "vào toàn bộ khoá chính (không phụ thuộc bộ phận).",
            "Sửa một thuộc tính phải sửa nhiều dòng; dễ mâu thuẫn dữ liệu."],
           ["3NF", "Đạt 2NF và không có phụ thuộc bắc cầu giữa các thuộc "
                   "tính không khoá.",
            "Thông tin bị lặp ở nhiều bảng; xoá một dòng làm mất thông tin khác."]],
          [2.4, 7.2, 5.4], size=10,
          align_cols=["c", "l", "l"],
          caption="Bảng 2.1. Ba dạng chuẩn đầu tiên")
    P(doc, "Cần lưu ý rằng chuẩn hoá không phải mục tiêu tự thân. Trong hệ "
           "thống bán hàng, có những trường hợp cố ý giữ dư thừa để bảo toàn "
           "giá trị lịch sử: chẳng hạn bảng chi tiết đơn hàng lưu lại tên sản "
           "phẩm và đơn giá tại thời điểm đặt, dù hai thông tin này đã có ở "
           "bảng sản phẩm và biến thể. Nếu không lưu lại, khi sản phẩm đổi "
           "giá, hoá đơn cũ sẽ hiển thị sai – đó là cái giá quá đắt cho một "
           "ràng buộc chuẩn hoá hình thức. Những ngoại lệ như vậy được liệt "
           "kê và biện luận ở mục 3.5.3.", space_before=6)

    H(doc, "2.2. Kiến trúc ứng dụng web", level=2)
    H(doc, "2.2.1. Mô hình MVC", level=3)
    P(doc, "MVC (Model – View – Controller) tách ứng dụng thành ba thành phần: "
           "Model chứa dữ liệu và quy tắc nghiệp vụ, View chịu trách nhiệm "
           "hiển thị, Controller tiếp nhận yêu cầu từ người dùng và điều phối "
           "giữa Model và View. Việc tách này cho phép thay đổi giao diện mà "
           "không đụng tới nghiệp vụ và ngược lại, đồng thời giúp kiểm thử "
           "từng phần độc lập.")
    P(doc, "Trong đề tài, mô hình MVC được cụ thể hoá thành kiến trúc ba lớp "
           "như Hình 2.1: tầng trình diễn (Thymeleaf và CSS tự viết), tầng "
           "nghiệp vụ (Controller, Service) và tầng dữ liệu (Repository, "
           "Entity, MySQL).")
    FIGURE(doc, "figures/hinh_2_1_kien_truc.png",
           "Hình 2.1. Kiến trúc ba lớp của hệ thống", width_cm=15.2)

    H(doc, "2.2.2. Luồng xử lý yêu cầu trong Spring MVC", level=3)
    P(doc, "Khi người dùng gửi một yêu cầu HTTP, Spring MVC xử lý theo trình "
           "tự mười bước được mô tả ở Hình 2.2. Điểm quan trọng về mặt dữ liệu "
           "là yêu cầu chỉ chạm tới CSDL ở bước 5 và 6, thông qua lớp "
           "Repository; toàn bộ phần còn lại là xử lý trong bộ nhớ.")
    FIGURE(doc, "figures/hinh_2_2_spring_mvc.png",
           "Hình 2.2. Luồng xử lý yêu cầu trong Spring MVC", width_cm=15.5)

    H(doc, "2.3. Công nghệ sử dụng", level=2)
    P(doc, "Bảng 2.2 liệt kê các công nghệ được dùng trong đề tài kèm lý do "
           "lựa chọn.")
    TABLE(doc, ["Thành phần", "Phiên bản", "Vai trò trong hệ thống"],
          [["Java (JDK)", "17 LTS",
            "Ngôn ngữ lập trình chính; dùng record, sealed class và các cải "
            "tiến cú pháp từ Java 11 trở đi"],
           ["Spring Boot", "3.2",
            "Khung ứng dụng, tự động cấu hình, nhúng sẵn Tomcat"],
           ["Spring MVC", "6.x",
            "Điều phối yêu cầu HTTP, ánh xạ URL tới controller"],
           ["Spring Data JPA / Hibernate", "3.2 / 6.4",
            "Ánh xạ đối tượng – quan hệ, sinh câu lệnh SQL từ thao tác Java"],
           ["Thymeleaf", "3.1",
            "Khuôn mẫu giao diện phía máy chủ, kết xuất HTML"],
           ["MySQL", "8.4 (InnoDB)",
            "Hệ quản trị CSDL quan hệ, hỗ trợ CHECK, FULLTEXT, cột sinh tự động"],
           ["CSS thuần (custom)", "—",
            "Hệ thống thiết kế tự viết: biến CSS, lưới, giao diện đáp ứng"],
           ["Spring Security + BCrypt", "6.x",
            "Xác thực, phân quyền, băm mật khẩu"],
           ["Maven", "3.9", "Quản lý phụ thuộc và vòng đời xây dựng"],
           ["Docker", "29.x", "Đóng gói môi trường MySQL để cài đặt tái lập được"]],
          [4.2, 2.6, 8.2], size=10,
          align_cols=["l", "c", "l"],
          caption="Bảng 2.2. Công nghệ sử dụng trong đề tài")

    H(doc, "2.4. Những đặc điểm của MySQL 8 liên quan trực tiếp tới đề tài",
      level=2)
    P(doc, "Phiên bản MySQL được chọn có bốn đặc điểm ảnh hưởng trực tiếp tới "
           "thiết kế CSDL của đề tài:")
    BULLETS(doc, [
        [("Ràng buộc CHECK được thực thi thật: ", True, False),
         ("từ MySQL 8.0.16, điều kiện CHECK được kiểm tra khi thêm và sửa "
          "dòng. Trước đó từ khoá này chỉ được phân tích cú pháp rồi bỏ qua, "
          "gây hiểu nhầm nguy hiểm khi nâng cấp từ phiên bản cũ.", False, False)],
        [("Cột sinh tự động (GENERATED COLUMN): ", True, False),
         ("giá trị được tính từ biểu thức, có thể lưu thật (STORED) hoặc tính "
          "khi đọc (VIRTUAL). Đề tài dùng STORED cho cột thành tiền để đánh "
          "chỉ mục và tổng hợp được.", False, False)],
        [("Chỉ mục FULLTEXT trên InnoDB: ", True, False),
         ("cho phép tìm kiếm toàn văn theo từ với xếp hạng liên quan, phù hợp "
          "với tìm kiếm sản phẩm và bài viết.", False, False)],
        [("Bộ máy InnoDB với giao dịch ACID: ", True, False),
         ("bảo đảm nhóm thao tác trên giỏ hàng, đơn hàng và tồn kho hoặc "
          "thành công toàn bộ hoặc không thay đổi gì.", False, False)],
    ])
    NOTE_BOX(doc, "Lưu ý thực tiễn",
             "Ba giới hạn của MySQL 8 đã được phát hiện trong quá trình cài "
             "đặt đề tài và trình bày chi tiết ở mục 3.6.4: không dùng được "
             "hàm CURRENT_DATE trong CHECK (lỗi 3814); không dùng cột có khoá "
             "ngoại kèm hành động tham chiếu trong CHECK (lỗi 3823); và một "
             "số ràng buộc nghiệp vụ buộc phải chuyển xuống tầng ứng dụng.")
