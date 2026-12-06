-- Nội dung đầy đủ cho 8 bài viết (nhiều đoạn, có tiêu đề mục)
-- Sinh bởi build/gen_bai_viet.py
USE tra_olong_db;

UPDATE bai_viet SET noi_dung = '<h2>Khởi đầu từ một xưởng sao sấy nhỏ</h2>
<p>Năm 2012, ba người sáng lập thuê lại một xưởng sao sấy chừng bốn chục mét vuông ở Tân Cương, Thái Nguyên. Thời điểm đó, phần lớn trà Ô Long bán ở Việt Nam là hàng nhập khẩu đóng gói lại, còn người trồng trong nước chủ yếu bán trà xanh thô với giá rất thấp. Nhóm quyết định đi ngược lại: mua búp tươi của các hộ dân quanh vùng, tự làm lên men và sao sấy theo quy trình Ô Long bán phát sinh.</p>
<p>Ba vụ đầu tiên gần như mất trắng. Nhiệt độ sao không ổn định, độ ẩm lá khi lên men chênh lệch giữa các mẻ khiến hương không đều. Phải đến vụ Thu năm 2014, mẻ trà đầu tiên đạt được hương hoa rừng và hậu ngọt đặc trưng mà sau này trở thành dấu nhận diện của thương hiệu.</p>
<h2>Mở rộng vùng nguyên liệu</h2>
<p>Năm 2017, thương hiệu mở vùng nguyên liệu thứ hai tại Mộc Châu, Sơn La. Độ cao trên 800 mét và biên độ nhiệt ngày đêm lớn cho ra búp trà dày bản hơn, vị đậm và chịu được nhiều lần pha. Năm 2019, vùng thứ ba tại Bảo Lộc, Lâm Đồng được đưa vào khai thác để có nguyên liệu quanh năm, bù cho khoảng trống giữa hai vụ chính ở miền Bắc.</p>
<p>Mỗi vùng được ghi mã riêng trong hệ thống truy xuất: lô trà nào về kho, hái ngày nào, sao ở nhiệt độ bao nhiêu, đóng gói khi nào đều lưu lại. Khách hàng tra mã trên bao bì là ra được toàn bộ hành trình của hộp trà đang cầm trên tay.</p>
<h2>Từ cửa hàng đến hệ thống trực tuyến</h2>
<p>Giai đoạn 2015 đến 2020, hàng chủ yếu bán qua ba cửa hàng ở Hà Nội và kênh đại lý. Lượng đơn tăng nhanh nhưng việc quản lý tồn kho bằng sổ tay khiến thất thoát và nhầm mã hàng ngày càng rõ. Năm 2021, thương hiệu bắt đầu số hoá: mỗi biến thể đóng gói có mã SKU riêng, tồn kho cập nhật theo từng giao dịch, đơn hàng đi qua một luồng trạng thái thống nhất từ lúc khách đặt đến lúc giao xong.</p>
<p>Website giới thiệu và bán hàng ra mắt sau đó không lâu, kèm khu quản trị cho phép nhân viên theo dõi đơn, duyệt đánh giá và xem doanh thu theo tháng. Đến cuối năm 2026, hơn bảy mươi phần trăm đơn hàng đến từ kênh trực tuyến.</p>
<h2>Điều không thay đổi</h2>
<p>Sau gần mười lăm năm, quy mô đã khác rất nhiều nhưng ba nguyên tắc ban đầu vẫn giữ nguyên: chỉ dùng búp tươi trong ngày, không hương liệu nhân tạo, và không bán trà quá mười hai tháng kể từ ngày sao. Một hộp trà quá hạn pha thử sẽ bị loại khỏi kho chứ không hạ giá bán ra.</p>' WHERE id = 1;
UPDATE bai_viet SET noi_dung = '<p>Ba loại trà phổ biến nhất — trà xanh, trà Ô Long và trà đen — thực chất được làm từ cùng một loại cây. Khác biệt nằm ở mức độ oxy hoá của lá sau khi hái, tức là mức độ lên men do enzyme trong lá tự xúc tác khi được làm dập và để trong điều kiện phù hợp.</p>
<h2>Trà xanh: gần như không oxy hoá</h2>
<p>Lá sau khi hái được diệt enzyme ngay bằng nhiệt (sao hoặc hấp) nên mức oxy hoá gần bằng không. Nước pha có màu vàng xanh, vị tươi, hơi chát, hương cỏ non. Trà xanh hợp với nước 75 đến 80 độ C; nước sôi già sẽ làm vị chát lấn át hương.</p>
<h2>Trà Ô Long: khoảng 8 đến 80 phần trăm</h2>
<p>Đây là vùng rộng nhất và cũng phức tạp nhất. Lá được làm dập nhẹ rồi lên men từng phần, sau đó sao sấy ở nhiệt độ cao để cố định hương. Mức oxy hoá thấp (khoảng 8 đến 20 phần trăm) cho hương hoa tươi, nước vàng sáng; mức trung bình (30 đến 50 phần trăm) cho hương mật và vị đậm hơn; mức cao (trên 60 phần trăm) gần với trà đen nhưng vẫn giữ hậu ngọt đặc trưng.</p>
<p>Chính vì dải rộng này mà trà Ô Long chịu được nhiều lần pha. Lá còn nguyên cấu trúc nên khi gặp nước nóng sẽ mở dần, mỗi lần pha lại nhả ra một lớp hương khác.</p>
<h2>Trà đen: oxy hoá gần như hoàn toàn</h2>
<p>Lá được lên men đến khi chuyển màu đồng đỏ rồi sấy khô. Nước pha đỏ sẫm, vị đậm, hương mật hoặc gỗ. Trà đen chịu được nước sôi và thường được pha với sữa.</p>
<h2>Bảng so sánh nhanh</h2>
<p>Trà xanh: oxy hoá dưới 5 phần trăm, nước 75 đến 80 độ C, hãm 1 đến 2 phút. Trà Ô Long: oxy hoá 8 đến 80 phần trăm, nước 85 đến 95 độ C, hãm 40 đến 60 giây và tăng dần. Trà đen: oxy hoá trên 90 phần trăm, nước 95 đến 100 độ C, hãm 3 đến 4 phút.</p>
<p>Hiểu đúng dải oxy hoá sẽ giúp chọn được nhiệt độ và thời gian hãm phù hợp, thay vì pha mọi loại trà theo cùng một cách rồi thấy loại thì nhạt, loại thì chát.</p>' WHERE id = 2;
UPDATE bai_viet SET noi_dung = '<p>Một tách trà Ô Long ngon phụ thuộc vào ba biến số: nhiệt độ nước, tỉ lệ trà trên nước và thời gian hãm. Ba yếu tố này bù trừ cho nhau, nên chỉ cần lệch một yếu tố là tách trà đã khác hẳn.</p>
<h2>Nhiệt độ nước</h2>
<p>Trà Ô Long cần nước từ 85 đến 95 độ C. Nước vừa đun sôi để nguội khoảng hai phút là đạt. Nếu dùng nhiệt kế, 90 độ C là mốc an toàn cho phần lớn loại trà Ô Long Việt Nam. Nước quá nguội thì hương không bung ra, nước quá già thì vị chát xuất hiện trước khi hương kịp thoát.</p>
<h2>Tỉ lệ trà và nước</h2>
<p>Tỉ lệ tham chiếu là 5 gram trà cho 150 ml nước, tương đương một thìa cà phê đầy lá rời hoặc một gói túi lọc cho một tách cỡ vừa. Pha trong ấm lớn thì tăng theo tỉ lệ, không nên tăng thời gian hãm để bù.</p>
<h2>Thời gian hãm</h2>
<p>Lần đầu hãm 45 đến 60 giây. Từ lần thứ hai, mỗi lần cộng thêm khoảng 10 giây vì lá đã mở và nhả hương chậm hơn. Trà Ô Long chất lượng tốt có thể pha được bốn đến sáu lần nước.</p>
<h2>Tráng trà trước khi pha</h2>
<p>Đổ một lượt nước nóng vừa đủ ướt lá rồi bỏ đi ngay trong khoảng năm giây. Bước này đánh thức lá và rửa bụi trà, giúp nước pha đầu tiên sạch và thơm hơn.</p>
<h2>Dụng cụ và nước</h2>
<p>Ấm sứ hoặc ấm tử sa giữ nhiệt tốt hơn ấm thuỷ tinh. Nên dùng nước đã lọc, tránh nước có nhiều canxi vì sẽ làm nước trà bị đục và hương kém sắc. Không hãm trà trong bình giữ nhiệt quá một giờ, vì nhiệt giữ lâu sẽ làm vị chát tăng dần.</p>' WHERE id = 3;
UPDATE bai_viet SET noi_dung = '<p>Trà Ô Long sau khi sao sấy vẫn tiếp tục biến đổi nếu gặp điều kiện không phù hợp. Bốn tác nhân dưới đây là nguyên nhân của gần như toàn bộ các trường hợp trà mất hương.</p>
<h2>Sai lầm thứ nhất: để trong tủ lạnh ngăn mát</h2>
<p>Trà rất dễ hút mùi. Ngăn mát thường có rau củ, gia vị và thức ăn chín nên chỉ sau vài tuần hộp trà đã ám mùi lạ. Nếu buộc phải trữ lạnh số lượng lớn, hãy dùng ngăn đông, hút chân không và để hộp trà về nhiệt độ phòng hoàn toàn trước khi mở nắp, tránh nước ngưng tụ.</p>
<h2>Sai lầm thứ hai: để nơi có ánh sáng trực tiếp</h2>
<p>Ánh sáng, đặc biệt là tia tử ngoại, làm phân huỷ diệp lục và các hợp chất thơm. Hộp trà trong suốt đặt trên bàn cạnh cửa sổ là cách nhanh nhất để mất hương. Nên dùng hộp thiếc hoặc hộp giấy nhiều lớp, cất trong ngăn tủ tối.</p>
<h2>Sai lầm thứ ba: mở nắp quá lâu</h2>
<p>Mỗi lần mở nắp là một lần trà tiếp xúc không khí ẩm. Thay vì mở hộp lớn mỗi ngày, hãy chia trà ra lọ nhỏ dùng dần trong hai đến ba tuần; phần còn lại giữ nguyên niêm phong.</p>
<h2>Sai lầm thứ tư: giữ quá lâu</h2>
<p>Trà Ô Long Việt Nam ngon nhất trong vòng sáu đến mười hai tháng kể từ ngày sao. Sau mốc đó hương vẫn còn nhưng độ tươi giảm rõ. Ghi ngày sao lên nắp hộp là thói quen nhỏ giúp tránh được cả bốn sai lầm trên.</p>
<h2>Cách bảo quản đúng trong ba bước</h2>
<p>Một là giữ kín trong hộp tối màu, có gioăng cao su. Hai là để nơi khô, thoáng, nhiệt độ dưới 30 độ C. Ba là tránh xa bếp và các lọ gia vị. Ba bước này đủ để một hộp trà giữ được hương đến hết hạn dùng.</p>' WHERE id = 4;
UPDATE bai_viet SET noi_dung = '<p>Bộ quà Tết Bính Ngọ 2026 của Trà Olong Thượng Hạng vừa được giới thiệu với số lượng giới hạn 500 bộ. Đây là bộ quà thứ tư trong chuỗi quà tặng cao cấp của thương hiệu và là bộ đầu tiên kết hợp trà với gốm Bát Tràng.</p>
<h2>Thành phần bộ quà</h2>
<p>Mỗi bộ gồm hai hộp trà 100 gram — một hộp Ô Long Thượng Hạng hái vụ Thu tại Mộc Châu và một hộp Ô Long ướp hương sen Tây Hồ — cùng một bộ chén sứ Bát Tràng men lam gồm bốn chén và một tống. Toàn bộ được đặt trong hộp gỗ thông sơn mờ, có khắc tên người nhận theo yêu cầu.</p>
<h2>Vì sao giới hạn số lượng</h2>
<p>Phần trà vụ Thu tại Mộc Châu chỉ đủ cho khoảng 900 hộp 100 gram, trong khi mỗi bộ quà cần hai hộp. Bộ chén do một lò gốm truyền thống ở Bát Tràng làm thủ công, công suất khoảng 60 bộ mỗi tuần. Giới hạn 500 bộ là con số có thể bảo đảm tiến độ giao trước Tết.</p>
<h2>Đặt hàng và giao nhận</h2>
<p>Bộ quà được bán trực tiếp trên website từ ngày 20 tháng 11 năm 2026. Đơn đặt trước ngày 15 tháng 12 được miễn phí vận chuyển toàn quốc. Khách hàng doanh nghiệp đặt từ hai mươi bộ trở lên có thể yêu cầu in logo và thiệp chúc theo mẫu riêng.</p>
<p>Mỗi bộ quà đi kèm một thẻ truy xuất ghi mã lô trà, ngày sao và vùng nguyên liệu, để người nhận có thể tra cứu nguồn gốc của hộp trà mình nhận.</p>' WHERE id = 5;
UPDATE bai_viet SET noi_dung = '<p>Từ ngày 15 tháng 12 năm 2026 đến hết ngày 15 tháng 2 năm 2027, khách hàng đặt trực tuyến toàn bộ các sản phẩm thuộc nhóm hộp quà sẽ được giảm 15 phần trăm khi nhập mã ưu đãi tại bước thanh toán.</p>
<h2>Điều kiện áp dụng</h2>
<p>Đơn hàng tối thiểu 800.000 đồng. Mức giảm tối đa 150.000 đồng cho mỗi đơn. Mã không cộng dồn với các chương trình khuyến mại khác và không áp dụng cho phí vận chuyển. Mỗi khách hàng được dùng tối đa ba lần trong suốt thời gian diễn ra chương trình.</p>
<h2>Cách áp dụng mã</h2>
<p>Ở trang thanh toán, nhập mã vào ô Mã giảm giá rồi bấm Áp dụng. Hệ thống kiểm tra thời hạn, giá trị đơn tối thiểu và số lượt còn lại, sau đó hiển thị số tiền được giảm ngay trong phần tóm tắt đơn hàng. Nếu mã không hợp lệ, thông báo lỗi cụ thể sẽ hiện ra để khách biết cần điều chỉnh gì.</p>
<h2>Lưu ý về thời gian giao hàng</h2>
<p>Các tuần cuối tháng 12 và đầu tháng 1 là cao điểm. Đơn đặt trong giai đoạn này nên được xác nhận trước ngày 20 tháng 12 để kịp giao trước Tết Dương lịch. Đơn nội thành Hà Nội và thành phố Hồ Chí Minh thường nhận trong vòng 24 giờ; các tỉnh khác từ hai đến bốn ngày làm việc.</p>' WHERE id = 6;
UPDATE bai_viet SET noi_dung = '<p>Năm giờ sáng, sương còn đọng trên lá, đội thu hái đã bắt đầu vào vườn. Vụ Thu năm 2026 tại Mộc Châu được đánh giá là vụ tốt nhất trong ba năm trở lại đây, nhờ mùa hè mưa đều và biên độ nhiệt ngày đêm lớn trong tháng Chín.</p>
<h2>Buổi sáng: thu hái</h2>
<p>Chỉ hái búp một tôm hai lá. Một người hái lành nghề thu được khoảng mười hai kilogram búp tươi trong một buổi, đủ cho chừng hai kilogram trà khô. Lá hái xong được cho vào sọt thoáng, đặt dưới bóng râm và chuyển về xưởng trong vòng bốn giờ để tránh lên men ngoài kiểm soát.</p>
<h2>Buổi chiều: làm héo và làm dập</h2>
<p>Lá được rải mỏng trên giàn thoáng khoảng ba đến bốn giờ cho mất nước nhẹ, rồi cho vào máy làm dập để phá vỡ thành tế bào. Đây là lúc quá trình oxy hoá bắt đầu và cũng là lúc người thợ phải quyết định mức lên men mong muốn.</p>
<h2>Đêm: sao sấy</h2>
<p>Sao sấy diễn ra qua đêm, chia thành nhiều lượt với nhiệt độ giảm dần. Lượt đầu ở nhiệt độ cao để cố định hương, các lượt sau ở nhiệt độ thấp hơn để làm khô đều. Cả xưởng làm việc đến gần sáng; mẻ trà cuối cùng ra lò khi trời vừa hửng.</p>
<h2>Ghi chép của mùa</h2>
<p>Vụ Thu 2026 cho tổng cộng 1.240 kilogram trà khô, trong đó khoảng bốn mươi phần trăm đạt phân hạng Thượng Hạng. Phần còn lại chia cho hai dòng Nguyên Bản và Cao Sơn. Toàn bộ số liệu được ghi vào sổ truy xuất theo từng lô, kèm ngày hái, ngày sao và người phụ trách.</p>' WHERE id = 7;
UPDATE bai_viet SET noi_dung = '<p>Chất liệu ấm ảnh hưởng trực tiếp đến nhiệt độ nước và cách hương trà toả ra. Ba loại phổ biến dưới đây phù hợp với ba nhóm trà khác nhau, và việc chọn đúng sẽ giúp tách trà ngon hơn mà không cần đổi trà.</p>
<h2>Ấm tử sa: cho trà nướng, trà đậm</h2>
<p>Đất tử sa giữ nhiệt tốt và có độ xốp nhỏ nên bám hương theo thời gian. Loại ấm này hợp nhất với trà Ô Long nướng, trà có mức oxy hoá trung bình đến cao và các dòng trà đậm vị. Không nên dùng một ấm tử sa cho nhiều loại trà khác nhau vì mùi sẽ lẫn.</p>
<h2>Ấm sứ: trung tính, dễ quan sát</h2>
<p>Sứ tráng men không bám mùi, dễ quan sát màu nước và dễ vệ sinh. Đây là lựa chọn an toàn cho người mới pha và cho các dòng trà Ô Long hương hoa cần giữ được sự tinh khiết. Một ấm sứ trắng dung tích 150 đến 200 ml là đủ cho hai người.</p>
<h2>Ấm thuỷ tinh: cho trà xanh và trà hương</h2>
<p>Thuỷ tinh không giữ nhiệt và không ảnh hưởng đến hương, phù hợp với trà xanh, trà trắng và các dòng trà ướp hương nhẹ như sen hoặc nhài. Nhược điểm là nước nguội nhanh, nên cần hãm ngắn và rót ra ngay khi đạt.</p>
<h2>Kích cỡ và cách dùng</h2>
<p>Chọn ấm có dung tích tương ứng số người uống: 100 ml cho một người, 150 đến 200 ml cho hai đến ba người. Luôn tráng ấm bằng nước nóng trước khi pha để ấm không lấy mất nhiệt của lượt nước đầu tiên.</p>' WHERE id = 8;

SELECT id, tieu_de, CHAR_LENGTH(noi_dung) AS so_ky_tu FROM bai_viet ORDER BY id;
