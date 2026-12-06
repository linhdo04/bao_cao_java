# -*- coding: utf-8 -*-
"""Sinh mô tả chi tiết (HTML nhiều đoạn) cho 10 sản phẩm và ghi ra SQL."""
import os

MO_TA = {
1: [
 ("p", "Hộp 20 gói lọc tiện cho văn phòng và những ngày đi làm. Mỗi gói đủ cho một tách 200 ml, không cần cân đong."),
 ("h2", "Đặc điểm"),
 ("p", "Trà Ô Long Nguyên Bản hái vụ Thu tại Tân Cương, Thái Nguyên, mức oxy hoá khoảng 25 phần trăm. Búp trà sau khi sao được nghiền vừa phải rồi đóng vào túi lọc giấy không tẩy, không dùng chỉ khâu."),
 ("h2", "Cách pha"),
 ("p", "Cho một gói vào tách, rót 200 ml nước 90 độ C, hãm 60 giây rồi lấy gói ra. Gói trà có thể hãm lại lần hai với thời gian 90 giây nếu uống nhạt."),
 ("h2", "Bảo quản"),
 ("p", "Hộp có lớp thiếc bên trong giúp giữ hương. Sau khi mở nắp, nên dùng hết trong vòng ba mươi ngày và luôn đóng kín sau mỗi lần lấy trà."),
],
2: [
 ("p", "Cân trà lá rời 200 gram dành cho người pha bằng ấm và uống theo cách truyền thống. Lá còn nguyên, ít vụn nên cho hương rõ và chịu được nhiều lần nước."),
 ("h2", "Đặc điểm"),
 ("p", "Cùng vùng nguyên liệu Tân Cương với dòng túi lọc nhưng chọn lô búp đều hơn và giữ nguyên hình dáng lá sau khi sao. Mức oxy hoá 25 phần trăm, hương hoa nhẹ, hậu ngọt kéo dài."),
 ("h2", "Cách pha"),
 ("p", "Dùng 5 gram cho 150 ml nước 90 độ C. Tráng lá một lượt rồi hãm 45 giây ở lần đầu, tăng 10 giây mỗi lần sau. Một cân trà pha được khoảng bốn mươi lượt ấm."),
 ("h2", "Bảo quản"),
 ("p", "Túi zip hai lớp, tránh để gần gia vị. Sau khi mở, ép hết không khí ra trước khi dán miệng túi."),
],
3: [
 ("p", "Hộp 25 gói lọc từ vùng nguyên liệu Mộc Châu, độ cao trên 800 mét. Búp trà dày bản hơn nên nước pha đậm và chịu được hãm lâu hơn dòng Nguyên Bản."),
 ("h2", "Đặc điểm"),
 ("p", "Mức oxy hoá 30 đến 35 phần trăm, hương hoa rừng và vị hơi chát nhẹ ở cuối. Đây là dòng phù hợp với người quen uống trà đặc."),
 ("h2", "Cách pha"),
 ("p", "Một gói cho 200 ml nước 90 đến 95 độ C, hãm 60 đến 75 giây. Nếu pha trong bình lớn, dùng hai gói cho 500 ml và hãm 90 giây."),
 ("h2", "Bảo quản"),
 ("p", "Giữ hộp kín, để nơi khô ráo. Tránh xa bếp và ánh sáng trực tiếp để hương không bị biến đổi."),
],
4: [
 ("p", "Gói 100 gram lá rời hái tay tại Mộc Châu, chọn phần búp non. Đây là sản phẩm bán chạy nhất của dòng Cao Sơn trong hai năm gần đây."),
 ("h2", "Đặc điểm"),
 ("p", "Lá non đều, khi pha mở thành hình cánh lớn, nước màu vàng sáng và trong. Hương hoa rừng, vị đậm nhưng hậu ngọt lan nhanh trong khoang miệng."),
 ("h2", "Cách pha"),
 ("p", "5 gram cho 150 ml nước 90 độ C, tráng một lượt rồi hãm 50 giây. Lượt thứ ba và thứ tư vẫn giữ được hương nếu không để nước quá nóng."),
 ("h2", "Vì sao chọn gói 100 gram"),
 ("p", "Đây là dung lượng vừa đủ cho người uống hai tách mỗi ngày trong khoảng sáu tuần, đủ để trà giữ hương trong suốt thời gian dùng."),
],
5: [
 ("p", "Gói 50 gram trà Thượng Hạng hái vụ Thu tại Mộc Châu, giới hạn số lượng mỗi năm. Đây là dòng cao nhất trong ba dòng trà của thương hiệu."),
 ("h2", "Đặc điểm"),
 ("p", "Chỉ chọn phần búp một tôm một lá non, sao ở nhiệt độ thấp và kéo dài thời gian làm khô để giữ hương. Mức oxy hoá khoảng 40 phần trăm, nước vàng óng, hương mật và hoa."),
 ("h2", "Cách pha"),
 ("p", "4 gram cho 150 ml nước 90 độ C. Tráng nhanh, hãm 45 giây lần đầu và có thể pha đến sáu lần nước. Không nên dùng nước đun sôi già."),
 ("h2", "Bảo quản"),
 ("p", "Hộp thiếc nhỏ, bên trong có gioăng cao su. Để nơi thoáng mát, tránh ánh sáng và mùi lạ để giữ trọn phần hương mỏng dễ bay."),
],
6: [
 ("p", "Trà Ô Long nền Tân Cương được ướp với hoa sen bách diệp Tây Hồ theo phương pháp thủ công, hấp trong nhiều lượt để hương ngấm đều."),
 ("h2", "Đặc điểm"),
 ("p", "Vị nhẹ, hương sen thanh, hậu ngọt dịu. Đây là dòng dễ uống nhất trong các loại trà ướp hương của thương hiệu và phù hợp với người mới bắt đầu."),
 ("h2", "Cách pha"),
 ("p", "Một gói cho 200 ml nước 85 đến 90 độ C, hãm 60 giây. Không hãm quá lâu vì phần hương sen sẽ bay trước khi vị kịp nhả."),
 ("h2", "Lưu ý"),
 ("p", "Trà ướp hương nên uống trong vòng sáu tháng kể từ ngày sản xuất, giữ hộp kín và tránh để chung với cà phê hoặc gia vị."),
],
7: [
 ("p", "Trà Ô Long ướp hoa nhài trắng, hương thơm rõ hơn sen nhưng không gắt. Sản phẩm quen thuộc với khách hàng pha trà mời khách."),
 ("h2", "Đặc điểm"),
 ("p", "Hoa nhài được hái lúc sáng sớm khi còn ngậm sương, ướp cùng trà nền qua nhiều đêm. Mức oxy hoá khoảng 20 phần trăm, nước vàng xanh, vị thanh."),
 ("h2", "Cách pha"),
 ("p", "Một gói cho 200 ml nước 85 độ C, hãm 60 đến 75 giây. Có thể thêm một lát chanh nếu thích uống lạnh."),
 ("h2", "Bảo quản"),
 ("p", "Giữ kín trong hộp có gioăng, tránh ánh sáng. Hương nhài bay nhanh nên dùng xong trong vòng ba mươi ngày sau khi mở nắp."),
],
8: [
 ("p", "Hộp quà Tết cao cấp gồm hai hộp trà 100 gram và bộ chén sứ Bát Tràng, đóng trong hộp gỗ thông sơn mờ. Số lượng giới hạn 500 bộ mỗi năm."),
 ("h2", "Thành phần bộ quà"),
 ("p", "Một hộp Ô Long Thượng Hạng hái vụ Thu Mộc Châu 100 gram, một hộp Ô Long ướp hương sen 100 gram, bốn chén sứ men lam và một tống Bát Tràng, kèm thiệp chúc in theo yêu cầu."),
 ("h2", "Dịch vụ tuỳ chỉnh"),
 ("p", "Khách hàng doanh nghiệp có thể in logo lên nắp hộp và thay nội dung thiệp. Thời gian hoàn thiện tuỳ chỉnh từ bảy đến mười ngày làm việc."),
 ("h2", "Đóng gói và giao nhận"),
 ("p", "Mỗi bộ được bọc trong hai lớp xốp và một thùng carton cứng để chén không bị va đập trong quá trình vận chuyển. Giao toàn quốc trong hai đến bốn ngày."),
],
9: [
 ("p", "Bộ quà dành cho đối tác và nhân viên, số lượng từ hai mươi bộ trở lên, có thể in logo doanh nghiệp trên nắp hộp."),
 ("h2", "Cấu hình"),
 ("p", "Mỗi bộ gồm hai hộp trà túi lọc 20 gói và một ấm sứ 200 ml, đóng trong hộp giấy mỹ thuật có khắc chìm logo."),
 ("h2", "Quy trình đặt hàng"),
 ("p", "Liên hệ trực tiếp để nhận báo giá theo số lượng. Sau khi xác nhận mẫu in, thời gian sản xuất từ bảy đến mười lăm ngày tuỳ số lượng, giao trước ngày yêu cầu ít nhất ba ngày."),
 ("h2", "Chính sách"),
 ("p", "Xuất hoá đơn VAT đầy đủ, hỗ trợ giao đến từng địa chỉ nhân viên theo danh sách do doanh nghiệp cung cấp."),
],
10: [
 ("p", "Ấm tử sa dung tích 250 ml, dáng tròn cổ điển, phù hợp pha trà Ô Long nướng và các dòng trà có mức oxy hoá trung bình đến cao."),
 ("h2", "Chất liệu và đặc tính"),
 ("p", "Đất tử sa Nghi Hưng nung ở 1.150 độ C, có độ xốp nhỏ nên giữ nhiệt tốt và bám hương dần theo thời gian sử dụng. Thành ấm dày khoảng ba milimét."),
 ("h2", "Cách dùng và dưỡng ấm"),
 ("p", "Tráng ấm bằng nước nóng trước mỗi lần pha. Chỉ dùng một ấm cho một nhóm trà để hương không lẫn. Sau khi dùng, tráng nước sôi và để khô tự nhiên, không dùng xà phòng."),
 ("h2", "Bảo hành"),
 ("p", "Bảo hành mười hai tháng cho lỗi nứt do nung, không áp dụng cho trường hợp va đập."),
],
}

def escape(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")

def html(cac_doan):
    return "\n".join("<%s>%s</%s>" % (l, n, l) for l, n in cac_doan)

dongs = ["-- Mô tả chi tiết cho 10 sản phẩm",
         "-- Sinh bởi build/gen_mo_ta_san_pham.py", "USE tra_olong_db;", ""]
for i, cac_doan in MO_TA.items():
    dongs.append("UPDATE san_pham SET mo_ta_chi_tiet = '%s' WHERE id = %d;" % (escape(html(cac_doan)), i))
dongs += ["", "SELECT id, ten_san_pham, CHAR_LENGTH(mo_ta_chi_tiet) AS so_ky_tu FROM san_pham ORDER BY id;"]

with open("sql/04_mo_ta_san_pham.sql", "w", encoding="utf-8") as f:
    f.write("\n".join(dongs) + "\n")
print("Đã ghi sql/04_mo_ta_san_pham.sql:", len(MO_TA), "sản phẩm")
