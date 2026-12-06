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

Nếu dùng Docker (mục 4) thì không cần ba thứ trên — chỉ cần Docker Engine kèm
Docker Compose.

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

## 4. Chạy bằng Docker (không cần cài Java, Maven, MySQL)

Cách này dựng cả website và cơ sở dữ liệu trong hai container, không cần cài
sẵn Java, Maven hay MySQL trên máy. Chỉ cần Docker Engine kèm Docker Compose.

```bash
docker compose up -d --build
```

Lần chạy đầu mất vài phút vì phải tải thư viện Maven và dựng ảnh. Khi xong,
mở http://127.0.0.1:8080.

Bốn tệp trong `sql/` được đóng gói vào ảnh MySQL và tự nạp ở lần khởi động đầu
tiên, nên cơ sở dữ liệu có sẵn bảng và dữ liệu mẫu mà không phải làm gì thêm.

Các lệnh thường dùng:

```bash
docker compose logs -f web     # xem nhật ký ứng dụng
docker compose ps              # trạng thái hai container
docker compose down            # dừng, giữ nguyên dữ liệu
docker compose down -v         # dừng và xoá dữ liệu, lần sau nạp lại từ đầu
```

Cổng và mật khẩu đổi được qua tệp `.env` (xem mẫu trong `.env.example`):

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `WEB_PORT` | 8080 | Cổng mở website ra máy thật |
| `DB_PORT` | 3398 | Cổng mở MySQL ra máy thật (để dùng công cụ CSDL) |
| `DB_PASSWORD` | root | Mật khẩu tài khoản `root` của MySQL |

Sao chép `.env.example` thành `.env` rồi sửa nếu cần. Ảnh do quản trị viên tải
lên được giữ trong volume `uploads`, không mất khi dựng lại container.

Trong container, ứng dụng chạy bằng profile `docker`
(`src/main/resources/application-docker.properties`): địa chỉ CSDL trỏ tới
service `db`, thư mục ảnh tải lên là `/app/uploads`, và bộ nhớ đệm Thymeleaf
được bật lại cho hợp với môi trường thật.

## 5. Cho người khác dùng thử mà không cần cài đặt

Ba cách, chọn theo nhu cầu. Cả ba đều không đòi người xem cài Java, Maven,
MySQL hay Docker — họ chỉ mở trình duyệt.

### Cách 1 — Mở website ra Internet (tiện nhất, dùng khi họp nhóm)

Một người trong nhóm chạy:

```bash
bash docker/chay-cong-khai.sh
```

Kịch bản tự dựng Docker, mở đường hầm Cloudflare rồi in ra một địa chỉ dạng
`https://ten-ngau-nhien.trycloudflare.com`. Gửi địa chỉ đó vào nhóm Zalo/Messenger
là ai cũng mở được, kể cả trên điện thoại.

Yêu cầu duy nhất: máy người chạy phải bật, và cài sẵn `cloudflared`
(`brew install cloudflared`). Đóng cửa sổ là đường hầm đóng; địa chỉ đổi mỗi
lần chạy lại.

### Cách 2 — Cùng mạng Wi-Fi (không cần Internet, không cần cài gì thêm)

Người chạy dựng Docker như mục 4, tra địa chỉ IP máy mình:

```bash
ipconfig getifaddr en0        # macOS
hostname -I                   # Linux
```

Rồi đưa cho nhóm địa chỉ `http://<IP>:8080`, ví dụ `http://192.168.1.47:8080`.
Chỉ máy nằm chung mạng Wi-Fi mới mở được.

### Cách 3 — Đưa lên máy chủ thật (dùng lâu dài)

Dự án đã đóng gói sẵn thành Docker, nên chỉ cần một máy chủ có Docker
(ví dụ VPS Ubuntu, hoặc máy ảo trong phòng lab):

```bash
git clone https://github.com/linhdo04/bao_cao_java.git
cd bao_cao_java
docker compose up -d --build
```

Mở cổng 8080 trên tường lửa là dùng được. Khi triển khai thật nên đổi mật
khẩu trong `.env` và đặt một máy chủ đứng trước (Nginx/Caddy) để có tên miền
và HTTPS.

| Cách | Người xem cần cài gì | Phạm vi | Sống được bao lâu |
|---|---|---|---|
| 1. Đường hầm Cloudflare | Không | Cả Internet | Chừng nào cửa sổ còn mở |
| 2. Cùng Wi-Fi | Không | Máy trong cùng mạng | Chừng nào máy chạy còn bật |
| 3. Máy chủ thật | Không | Cả Internet | Lâu dài |

## 6. Tài khoản mẫu

Mật khẩu chung: `Olong@2025`

| Vai trò | Email |
|---|---|
| Quản trị viên | admin@olongtra.vn |
| Nhân viên | hong.tt@olongtra.vn |
| Nhân viên | thanh.lv@olongtra.vn |
| Khách hàng | ha.pham@gmail.com |
| Khách hàng | longvu@gmail.com |

## 7. Cấu trúc thư mục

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
  application-docker.properties
  templates/    fragments/, san-pham/, bai-viet/, tai-khoan/, quan-tri/, error/
  static/       css/, js/, images/

docker/mysql/Dockerfile   ảnh MySQL kèm sẵn kịch bản trong sql/
Dockerfile                ảnh ứng dụng, dựng nhiều giai đoạn
docker-compose.yml        website + MySQL
docker/chay-cong-khai.sh  mở website ra Internet cho cả nhóm dùng thử
```

## 8. Chức năng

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

## 9. Vài điểm kỹ thuật đáng chú ý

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

## 10. Kiểm thử thủ công đã thực hiện

| Tình huống | Kết quả mong đợi | Kết quả |
|---|---|---|
| Thêm sản phẩm quá tồn kho | Báo lỗi, không thêm | Đạt |
| Áp mã giảm giá hết hạn | Báo mã không hợp lệ | Đạt |
| Đặt hàng khi tồn vừa hết | Báo lỗi, không tạo đơn | Đạt |
| Số lượng mã giảm giá vượt mức | Báo đã hết lượt | Đạt |
| Khách huỷ đơn đã giao | Không cho huỷ | Đạt |
| Truy cập `/quan-tri` khi chưa đăng nhập | Chuyển về trang đăng nhập | Đạt |

## 11. Ảnh giao diện

Toàn bộ ảnh chụp 21 màn hình nằm trong `figures/giao-dien/`, sinh lại bằng:

```bash
cd tools/shot && node chup.mjs
```
