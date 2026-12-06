# Website Trà Olong — Spring Boot 3.2 + Thymeleaf + MySQL

Website giới thiệu và bán trà Ô Long, kèm khu quản trị. Đây là phần cài đặt thực tế
của đồ án "Xây dựng cơ sở dữ liệu hệ thống website giới thiệu và bán các sản phẩm
trà thương hiệu Trà Olong".

## 1. Yêu cầu môi trường

| Thành phần | Phiên bản |
|---|---|
| JDK | 17 (Temurin 17.0.21.1) |
| Maven | 3.9.9 |
| MySQL | 8.4 (InnoDB, utf8mb4) |

Bản dựng này đã kèm sẵn JDK và Maven rời trong thư mục `tools/`, không cần cài vào máy:

```
tools/jdk-17.0.21.1+2/Contents/Home
tools/apache-maven-3.9.9/bin/mvn
```

## 2. Tạo cơ sở dữ liệu

```bash
docker run -d --name olong_test -e MYSQL_ROOT_PASSWORD=root -p 3399:3306 mysql:8.4

docker exec -i olong_test mysql --default-character-set=utf8mb4 -uroot -proot \
  -e "CREATE DATABASE tra_olong_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

docker exec -i olong_test mysql --default-character-set=utf8mb4 -uroot -proot tra_olong_db < sql/01_tao_csdl.sql
docker exec -i olong_test mysql --default-character-set=utf8mb4 -uroot -proot tra_olong_db < sql/02_du_lieu_mau.sql
docker exec -i olong_test mysql --default-character-set=utf8mb4 -uroot -proot tra_olong_db < sql/03_noi_dung_bai_viet.sql
docker exec -i olong_test mysql --default-character-set=utf8mb4 -uroot -proot tra_olong_db < sql/04_mo_ta_san_pham.sql
```

Tham số `--default-character-set=utf8mb4` là bắt buộc, thiếu nó tiếng Việt sẽ bị lỗi mã hoá.

## 3. Chạy ứng dụng

```bash
export JAVA_HOME=$PWD/tools/jdk-17.0.21.1+2/Contents/Home
./tools/apache-maven-3.9.9/bin/mvn -DskipTests spring-boot:run
```

Mở http://127.0.0.1:8080

Đóng gói thành jar:

```bash
./tools/apache-maven-3.9.9/bin/mvn -DskipTests package
java -jar target/olongtra-web-1.0.0.jar
```

## 4. Tài khoản mẫu

Mật khẩu chung: `Olong@2025`

| Vai trò | Email |
|---|---|
| Quản trị viên | admin@olongtra.vn |
| Nhân viên | hong.tt@olongtra.vn |
| Nhân viên | thanh.lv@olongtra.vn |
| Khách hàng | ha.pham@gmail.com |
| Khách hàng | longvu@gmail.com |

## 5. Cấu trúc thư mục

```
src/main/java/vn/olongtra/
  OlongTraApplication.java
  config/       SecurityConfig, WebConfig, GlobalModelAdvice
  controller/   TrangChu, SanPham, GioHang, ThanhToan, DangNhap, TaiKhoan,
                BaiViet, LienHe, TraCuuDon, QuanTri
  dto/          TheSanPham, DongGioHang
  entity/       22 entity ánh xạ 22 bảng + 11 enum trạng thái
  repository/   22 interface Spring Data JPA
  service/      SanPham, DanhMuc, GioHang, DonHang, NguoiDung, BaiViet,
                DanhGia, LienHe, ThongKe, NguoiDungDetailsService

src/main/resources/
  application.properties
  templates/    fragments/, san-pham/, bai-viet/, tai-khoan/, quan-tri/, error/
  static/       css/, js/, images/
```

## 6. Chức năng

**Khách hàng**
- Trang chủ, giới thiệu thương hiệu, danh sách và chi tiết sản phẩm
- Lọc theo danh mục, thương hiệu, khoảng giá; sắp xếp theo giá, độ bán chạy, điểm đánh giá
- Tìm kiếm toàn văn trên tên và mô tả sản phẩm (FULLTEXT của MySQL)
- Giỏ hàng cho cả khách chưa đăng nhập (theo phiên) và khách đã đăng nhập
- Đặt hàng: chọn địa chỉ đã lưu, áp mã giảm giá, ba phương thức thanh toán
- Tra cứu đơn bằng mã đơn, xem diễn biến trạng thái
- Tài khoản: cập nhật hồ sơ, đổi mật khẩu, sổ địa chỉ, lịch sử đơn, huỷ đơn
- Gửi đánh giá sản phẩm (chờ duyệt), gửi liên hệ

**Quản trị / Nhân viên**
- Tổng quan: doanh thu hôm nay và theo tháng, số đơn theo trạng thái, top bán chạy, cảnh báo tồn kho
- Đơn hàng: lọc theo trạng thái, xem chi tiết, chuyển trạng thái theo đúng luồng, ghi nhận thanh toán
- Sản phẩm: danh sách, sửa thông tin, xem biến thể và tồn kho
- Bài viết, đánh giá (duyệt/từ chối), liên hệ, người dùng

## 7. Vài điểm kỹ thuật đáng chú ý

- **Ràng buộc toàn vẹn ở tầng CSDL**: CHECK cho định dạng số điện thoại, giá dương,
  công thức `tong_thanh_toan = tong_tien_hang - tien_giam_gia + phi_van_chuyen`,
  và `da_su_dung <= so_luong` của mã giảm giá.
- **Cột sinh tự động**: `thanh_tien` của chi tiết đơn và chi tiết phiếu nhập là
  cột `GENERATED ALWAYS AS (...) STORED`, không bao giờ lệch với số lượng và đơn giá.
- **Chỉ mục toàn văn**: `FULLTEXT` trên `san_pham(ten_san_pham, mo_ta_ngan)` và
  `bai_viet(tieu_de, tom_tat)`, truy vấn bằng `MATCH ... AGAINST` ở chế độ tự nhiên.
- **Nghiệp vụ tách khỏi entity**: các lớp `DonHangNghiepVu`, `BienTheSanPhamNghiepVu`,
  `MaGiamGiaTinhToan` giữ công thức tính tiền, chuyển trạng thái và giá hiện hành,
  nhờ vậy công thức nằm một chỗ và khớp với ràng buộc CHECK của CSDL.
- **Trừ tồn kho trong một giao dịch**: `DonHangService.taoDonHang` được đánh dấu
  `@Transactional`, trừ tồn từng biến thể, áp mã, ghi lịch sử trạng thái và xoá giỏ
  trong cùng một đơn vị công việc.

## 8. Kiểm thử thủ công đã thực hiện

| Tình huống | Kết quả mong đợi | Kết quả |
|---|---|---|
| Thêm sản phẩm quá tồn kho | Báo lỗi, không thêm | Đạt |
| Áp mã giảm giá hết hạn | Báo mã không hợp lệ | Đạt |
| Đặt hàng khi tồn vừa hết | Báo lỗi, không tạo đơn | Đạt |
| Số lượng mã giảm giá vượt mức | Báo đã hết lượt | Đạt |
| Khách huỷ đơn đã giao | Không cho huỷ | Đạt |
| Truy cập `/quan-tri` khi chưa đăng nhập | Chuyển về trang đăng nhập | Đạt |

## 9. Ảnh giao diện

Toàn bộ ảnh chụp 21 màn hình nằm trong `figures/giao-dien/`, sinh lại bằng:

```bash
cd tools/shot && node chup.mjs
```
