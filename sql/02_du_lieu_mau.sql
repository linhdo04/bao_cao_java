-- =====================================================================
-- ĐỒ ÁN MÔN CÔNG NGHỆ JAVA — ĐỀ SỐ 24
-- File   : 02_du_lieu_mau.sql
-- Mô tả  : Bộ dữ liệu mẫu phục vụ chạy thử và kiểm thử hệ thống
-- Ghi chú: Mật khẩu mẫu của mọi tài khoản là Olong@2026,
--          giá trị cột mat_khau là chuỗi BCrypt đã mã hoá.
-- =====================================================================
USE tra_olong_db;
SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- Bảng 1: vai_tro ----------------------------------------------------
INSERT INTO vai_tro (id, ma_vai_tro, ten_vai_tro, mo_ta) VALUES
  (1, 'ADMIN', 'Quản trị viên', 'Toàn quyền cấu hình hệ thống và quản lý dữ liệu'),
  (2, 'NHANVIEN', 'Nhân viên', 'Xử lý đơn hàng, nhập kho, quản lý sản phẩm'),
  (3, 'KHACHHANG', 'Khách hàng', 'Mua hàng và tra cứu thông tin trên website');

-- Bảng 2: nguoi_dung -------------------------------------------------
INSERT INTO nguoi_dung (id, ho_ten, email, so_dien_thoai, mat_khau, gioi_tinh, ngay_sinh, anh_dai_dien, vai_tro_id, trang_thai, email_da_xac_thuc) VALUES
  (1, 'Nguyễn Minh Quân', 'admin@olongtra.vn', '0901234501', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NAM', '1985-03-12', '/uploads/avatars/admin.jpg', 1, 'HOAT_DONG', 1),
  (2, 'Trần Thị Hồng', 'hong.tt@olongtra.vn', '0901234502', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NU', '1990-07-25', '/uploads/avatars/nv01.jpg', 2, 'HOAT_DONG', 1),
  (3, 'Lê Văn Thành', 'thanh.lv@olongtra.vn', '0901234503', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NAM', '1993-11-02', '/uploads/avatars/nv02.jpg', 2, 'HOAT_DONG', 1),
  (4, 'Phạm Thu Hà', 'ha.pham@gmail.com', '0912345601', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NU', '1998-01-18', '/uploads/avatars/kh01.jpg', 3, 'HOAT_DONG', 1),
  (5, 'Vũ Đức Long', 'longvu@gmail.com', '0912345602', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NAM', '1995-05-30', '/uploads/avatars/kh02.jpg', 3, 'HOAT_DONG', 1),
  (6, 'Đỗ Thị Mai', 'maido@gmail.com', '0912345603', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NU', '2000-09-09', NULL, 3, 'HOAT_DONG', 1),
  (7, 'Hoàng Anh Tuấn', 'tuanha@gmail.com', '0912345604', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NAM', '1992-12-21', NULL, 3, 'HOAT_DONG', 0),
  (8, 'Ngô Thanh Tâm', 'tamnt@gmail.com', '0912345605', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NU', '1997-04-14', NULL, 3, 'BI_KHOA', 1),
  (9, 'Bùi Quang Huy', 'huybq@gmail.com', '0912345606', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NAM', '1999-08-08', NULL, 3, 'HOAT_DONG', 1),
  (10, 'Dương Kim Ngân', 'ngandk@gmail.com', '0912345607', '$2y$10$IvLbUhpxpG9NvTkUznXSWOkfxAguqkVtiN6NzzvXmj1fGJVHSN0n6', 'NU', '2001-02-27', NULL, 3, 'CHO_XAC_THUC', 0);

-- Bảng 3: dia_chi_giao_hang ------------------------------------------
INSERT INTO dia_chi_giao_hang (id, nguoi_dung_id, ten_nguoi_nhan, so_dien_thoai, tinh_thanh, quan_huyen, phuong_xa, dia_chi_chi_tiet, la_mac_dinh) VALUES
  (1, 4, 'Phạm Thu Hà', '0912345601', 'Hà Nội', 'Quận Cầu Giấy', 'Phường Dịch Vọng', 'Số 25 ngõ 68 Trần Duy Hưng', 1),
  (2, 4, 'Phạm Thu Hà', '0912345601', 'Hà Nội', 'Quận Đống Đa', 'Phường Láng Hạ', 'Số 12 phố Huỳnh Thúc Kháng', 0),
  (3, 5, 'Vũ Đức Long', '0912345602', 'Hải Phòng', 'Quận Lê Chân', 'Phường An Biên', 'Số 88 đường Tô Hiệu', 1),
  (4, 6, 'Đỗ Thị Mai', '0912345603', 'TP. Hồ Chí Minh', 'Quận Bình Thạnh', 'Phường 25', 'Số 305 Xô Viết Nghệ Tĩnh', 1),
  (5, 7, 'Hoàng Anh Tuấn', '0912345604', 'Đà Nẵng', 'Quận Hải Châu', 'Phường Thạch Thang', 'Số 41 đường Nguyễn Văn Linh', 1),
  (6, 9, 'Bùi Quang Huy', '0912345606', 'Thái Nguyên', 'TP. Thái Nguyên', 'Phường Quang Trung', 'Số 17 đường Lương Ngọc Quyến', 1);

-- Bảng 4: thuong_hieu -------------------------------------------------
INSERT INTO thuong_hieu (id, ten_thuong_hieu, slug, logo_url, xuat_xu, nam_thanh_lap, mo_ta) VALUES
  (1, 'Trà Olong Nguyên Bản', 'tra-olong-nguyen-ban', '/uploads/brands/nguyen-ban.png', 'Thái Nguyên', 2012, 'Dòng trà Ô Long truyền thống của thương hiệu Trà Olong, tuyển chọn từ búp trà một tôm hai lá trên vùng chè Tân Cương, Thái Nguyên.'),
  (2, 'Trà Olong Cao Sơn', 'tra-olong-cao-son', '/uploads/brands/cao-son.png', 'Mộc Châu, Sơn La', 2016, 'Dòng trà Ô Long trồng ở độ cao trên 1.000 m, hương hoa tự nhiên, hậu ngọt sâu.'),
  (3, 'Trà Olong Thượng Hạng', 'tra-olong-thuong-hang', '/uploads/brands/thuong-hang.png', 'Bảo Lộc, Lâm Đồng', 2019, 'Dòng trà Ô Long cao cấp, quy trình sao sấy thủ công, dành cho khách hàng sành trà.');

-- Bảng 5: danh_muc ---------------------------------------------------
INSERT INTO danh_muc (id, danh_muc_cha_id, ten_danh_muc, slug, mo_ta, thu_tu) VALUES
  (1, NULL, 'Trà Ô Long', 'tra-o-long', 'Toàn bộ sản phẩm trà Ô Long của thương hiệu', 1),
  (2, 1, 'Trà Ô Long túi lọc', 'tra-o-long-tui-loc', 'Tiện lợi cho công sở và gia đình', 2),
  (3, 1, 'Trà Ô Long lá rời', 'tra-o-long-la-roi', 'Dành cho người pha trà theo phong cách truyền thống', 3),
  (4, 1, 'Trà Ô Long ướp hương', 'tra-o-long-uop-huong', 'Bổ sung hương hoa nhài, sen, nhãn', 4),
  (5, NULL, 'Quà tặng trà', 'qua-tang-tra', 'Hộp quà biếu cao cấp', 5),
  (6, 5, 'Hộp quà Tết', 'hop-qua-tet', 'Bộ quà Tết Nguyên Đán', 6),
  (7, 5, 'Hộp quà doanh nghiệp', 'hop-qua-doanh-nghiep', 'Quà tặng đối tác, in logo theo yêu cầu', 7),
  (8, NULL, 'Phụ kiện trà', 'phu-kien-tra', 'Ấm, chén, dụng cụ pha trà', 8);

-- Bảng 6: san_pham ---------------------------------------------------
INSERT INTO san_pham (id, ma_san_pham, ten_san_pham, slug, danh_muc_id, thuong_hieu_id, mo_ta_ngan, mo_ta_chi_tiet, gia_niem_yet, diem_danh_gia, luot_xem, noi_bat, thanh_phan, huong_vi, xuat_xu, quy_cach_dong_goi, huong_dan_bao_quan, nhiet_do_pha) VALUES
  (1, 'OL-001', 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói', 'tra-olong-nguyen-ban-tui-loc-20-goi', 2, 1, 'Trà Ô Long xanh tuyển chọn, đóng túi lọc tiện dụng, hương thơm dịu, vị chát nhẹ hậu ngọt.', 'Giới thiệu chung', 480000, 4.7, 1250, 1, 'Trà xanh Ô Long 100% (Camellia sinensis), búp 1 tôm 2 lá', 'Hương cốm non, hậu ngọt kéo dài', 'Thái Nguyên, Việt Nam', 'Hộp 20 túi lọc × 2 g', 'Nơi khô ráo, tránh ánh nắng trực tiếp', '90°C, hãm 2–3 phút'),
  (2, 'OL-002', 'Trà Ô Long Nguyên Bản Lá Rời 200g', 'tra-olong-nguyen-ban-la-roi-200g', 3, 1, 'Trà lá rời thành phẩm sao sấy khô, phù hợp pha ấm tử sa theo phong cách truyền thống.', 'Giới thiệu chung', 320000, 4.6, 860, 1, 'Trà xanh Ô Long 100% dạng lá xoăn', 'Hương hoa nhẹ, vị đậm đà', 'Thái Nguyên, Việt Nam', 'Túi 200 g', 'Bảo quản trong hộp kín, tránh ẩm', '95°C, hãm 30–45 giây'),
  (3, 'OL-003', 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói', 'tra-olong-cao-son-tui-loc-25-goi', 2, 2, 'Trồng trên vùng núi cao Mộc Châu, hương hoa tự nhiên, vị thanh khiết.', 'Giới thiệu chung', 620000, 4.8, 940, 1, 'Trà xanh Ô Long 100% vùng cao', 'Hương lan, vị thanh, hậu ngọt sâu', 'Mộc Châu, Sơn La', 'Hộp 25 túi lọc × 2,5 g', 'Nơi khô mát, đậy kín nắp', '85°C, hãm 2–3 phút'),
  (4, 'OL-004', 'Trà Ô Long Cao Sơn Lá Rời 100g', 'tra-olong-cao-son-la-roi-100g', 3, 2, 'Lá trà non vùng cao, sản lượng giới hạn mỗi vụ, dành cho người sành trà.', 'Giới thiệu chung', 450000, 4.75, 615, 0, 'Trà xanh Ô Long 100% vùng cao', 'Hương hoa rừng, hậu vị ngọt thanh', 'Mộc Châu, Sơn La', 'Túi 100 g', 'Bảo quản ngăn mát sau khi mở', '90°C, hãm 40 giây'),
  (5, 'OL-005', 'Trà Ô Long Thượng Hạng Lá Rời 50g', 'tra-olong-thuong-hang-la-roi-50g', 3, 3, 'Sản phẩm cao cấp nhất, sao sấy thủ công, từng mẻ nhỏ được kiểm định hương vị.', 'Giới thiệu chung', 950000, 4.95, 320, 1, 'Trà xanh Ô Long 100% tuyển chọn', 'Hương sữa, hậu vị ngọt đậm kéo dài', 'Bảo Lộc, Lâm Đồng', 'Hộp 50 g', 'Bảo quản kín, tránh mùi lạ', '95°C, hãm 30 giây'),
  (6, 'OL-006', 'Trà Ô Long Ướp Hương Sen Túi Lọc', 'tra-olong-uop-huong-sen-tui-loc', 4, 1, 'Trà Ô Long ướp sen hồng Tây Hồ, hương thơm thanh mát, dễ uống.', 'Giới thiệu chung', 380000, 4.5, 780, 0, 'Trà Ô Long, sen hồng sấy khô', 'Hương sen thanh mát, vị dịu', 'Hà Nội, Việt Nam', 'Hộp 20 túi lọc × 2 g', 'Nơi khô ráo, thoáng mát', '90°C, hãm 2 phút'),
  (7, 'OL-007', 'Trà Ô Long Ướp Hương Nhài Túi Lọc', 'tra-olong-uop-huong-nhai-tui-loc', 4, 1, 'Trà Ô Long ướp hoa nhài tươi nhiều lần, hương thơm tự nhiên bền lâu.', 'Giới thiệu chung', 360000, 4.4, 690, 0, 'Trà Ô Long, hoa nhài tươi', 'Hương nhài thơm dịu, vị ngọt nhẹ', 'Thái Nguyên, Việt Nam', 'Hộp 20 túi lọc × 2 g', 'Nơi khô ráo, tránh ẩm', '90°C, hãm 2 phút'),
  (8, 'OL-008', 'Hộp Quà Tết Trà Olong Cao Cấp', 'hop-qua-tet-tra-olong-cao-cap', 6, 3, 'Bộ quà Tết gồm hai hộp trà thượng hạng và bộ chén sứ, thiết kế sang trọng.', 'Giới thiệu chung', 1250000, 4.9, 210, 1, 'Trà Ô Long thượng hạng, chén sứ Bát Tràng', 'Đa dạng hương vị', 'Việt Nam', 'Hộp quà 2 × 100 g + 6 chén', 'Nơi khô ráo, thoáng mát', 'Theo hướng dẫn trên hộp'),
  (9, 'OL-009', 'Hộp Quà Doanh Nghiệp Trà Olong', 'hop-qua-doanh-nghiep-tra-olong', 7, 2, 'Quà tặng đối tác, hỗ trợ in logo doanh nghiệp trên nắp hộp, số lượng từ 20 hộp.', 'Giới thiệu chung', 890000, 4.85, 150, 0, 'Trà Ô Long cao sơn, hộp thiếc in logo', 'Hương hoa, vị thanh', 'Việt Nam', 'Hộp thiếc 2 × 50 g', 'Nơi khô ráo, thoáng mát', 'Theo hướng dẫn trên hộp'),
  (10, 'OL-010', 'Ấm Tử Sa Pha Trà Olong 250ml', 'am-tu-sa-pha-tra-olong-250ml', 8, 3, 'Ấm tử sa Nghi Hưng dung tích 250 ml, giữ nhiệt tốt, phù hợp pha trà Ô Long.', 'Giới thiệu chung', 560000, 4.65, 340, 0, 'Đất tử sa Nghi Hưng', 'Không ảnh hưởng hương trà', 'Nghi Hưng, Trung Quốc', 'Ấm 250 ml', 'Rửa sạch, phơi khô sau khi dùng', 'Không áp dụng');

-- Bảng 7: hinh_anh_san_pham ------------------------------------------
INSERT INTO hinh_anh_san_pham (id, san_pham_id, duong_dan, alt_text, la_anh_chinh, thu_tu) VALUES
  (1, 1, '/uploads/products/ol-001-1.jpg', 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói - ảnh chính', 1, 1),
  (2, 1, '/uploads/products/ol-001-2.jpg', 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói - ảnh mặt sau', 0, 2),
  (3, 1, '/uploads/products/ol-001-3.jpg', 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói - ảnh cận cảnh', 0, 3),
  (4, 2, '/uploads/products/ol-002-1.jpg', 'Trà Ô Long Nguyên Bản Lá Rời 200g - ảnh chính', 1, 1),
  (5, 2, '/uploads/products/ol-002-2.jpg', 'Trà Ô Long Nguyên Bản Lá Rời 200g - ảnh mặt sau', 0, 2),
  (6, 2, '/uploads/products/ol-002-3.jpg', 'Trà Ô Long Nguyên Bản Lá Rời 200g - ảnh cận cảnh', 0, 3),
  (7, 3, '/uploads/products/ol-003-1.jpg', 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói - ảnh chính', 1, 1),
  (8, 3, '/uploads/products/ol-003-2.jpg', 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói - ảnh mặt sau', 0, 2),
  (9, 3, '/uploads/products/ol-003-3.jpg', 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói - ảnh cận cảnh', 0, 3),
  (10, 4, '/uploads/products/ol-004-1.jpg', 'Trà Ô Long Cao Sơn Lá Rời 100g - ảnh chính', 1, 1),
  (11, 4, '/uploads/products/ol-004-2.jpg', 'Trà Ô Long Cao Sơn Lá Rời 100g - ảnh mặt sau', 0, 2),
  (12, 4, '/uploads/products/ol-004-3.jpg', 'Trà Ô Long Cao Sơn Lá Rời 100g - ảnh cận cảnh', 0, 3),
  (13, 5, '/uploads/products/ol-005-1.jpg', 'Trà Ô Long Thượng Hạng Lá Rời 50g - ảnh chính', 1, 1),
  (14, 5, '/uploads/products/ol-005-2.jpg', 'Trà Ô Long Thượng Hạng Lá Rời 50g - ảnh mặt sau', 0, 2),
  (15, 5, '/uploads/products/ol-005-3.jpg', 'Trà Ô Long Thượng Hạng Lá Rời 50g - ảnh cận cảnh', 0, 3),
  (16, 6, '/uploads/products/ol-006-1.jpg', 'Trà Ô Long Ướp Hương Sen Túi Lọc - ảnh chính', 1, 1),
  (17, 6, '/uploads/products/ol-006-2.jpg', 'Trà Ô Long Ướp Hương Sen Túi Lọc - ảnh mặt sau', 0, 2),
  (18, 7, '/uploads/products/ol-007-1.jpg', 'Trà Ô Long Ướp Hương Nhài Túi Lọc - ảnh chính', 1, 1),
  (19, 7, '/uploads/products/ol-007-2.jpg', 'Trà Ô Long Ướp Hương Nhài Túi Lọc - ảnh mặt sau', 0, 2),
  (20, 8, '/uploads/products/ol-008-1.jpg', 'Hộp Quà Tết Trà Olong Cao Cấp - ảnh chính', 1, 1),
  (21, 8, '/uploads/products/ol-008-2.jpg', 'Hộp Quà Tết Trà Olong Cao Cấp - ảnh mặt sau', 0, 2),
  (22, 9, '/uploads/products/ol-009-1.jpg', 'Hộp Quà Doanh Nghiệp Trà Olong - ảnh chính', 1, 1),
  (23, 9, '/uploads/products/ol-009-2.jpg', 'Hộp Quà Doanh Nghiệp Trà Olong - ảnh mặt sau', 0, 2),
  (24, 10, '/uploads/products/ol-010-1.jpg', 'Ấm Tử Sa Pha Trà Olong 250ml - ảnh chính', 1, 1),
  (25, 10, '/uploads/products/ol-010-2.jpg', 'Ấm Tử Sa Pha Trà Olong 250ml - ảnh mặt sau', 0, 2);

-- Bảng 8: bien_the_san_pham ------------------------------------------
INSERT INTO bien_the_san_pham (id, san_pham_id, ma_sku, ten_bien_the, khoi_luong_gram, quy_cach, gia_ban, gia_khuyen_mai, so_luong_ton, so_luong_toi_thieu) VALUES
  (1, 1, 'OL-001-H20', 'Hộp 20 túi lọc', 40, '20 túi × 2 g', 145000, 129000, 240, 20),
  (2, 1, 'OL-001-H40', 'Hộp 40 túi lọc', 80, '40 túi × 2 g', 265000, NULL, 150, 15),
  (3, 2, 'OL-002-T200', 'Túi 200 g', 200, 'Túi 200 g', 320000, 299000, 85, 10),
  (4, 3, 'OL-003-H25', 'Hộp 25 túi lọc', 62, '25 túi × 2,5 g', 185000, NULL, 310, 20),
  (5, 3, 'OL-003-T100', 'Túi 100 g lá rời', 100, 'Túi 100 g', 430000, 399000, 60, 10),
  (6, 4, 'OL-004-T100', 'Túi 100 g', 100, 'Túi 100 g', 450000, NULL, 48, 10),
  (7, 5, 'OL-005-H50', 'Hộp 50 g', 50, 'Hộp 50 g', 950000, NULL, 26, 5),
  (8, 6, 'OL-006-H20', 'Hộp 20 túi lọc', 40, '20 túi × 2 g', 165000, 149000, 120, 15),
  (9, 7, 'OL-007-H20', 'Hộp 20 túi lọc', 40, '20 túi × 2 g', 160000, NULL, 130, 15),
  (10, 8, 'OL-008-HQ', 'Hộp quà Tết tiêu chuẩn', 400, '2 × 100 g + 6 chén', 1250000, 1150000, 35, 5),
  (11, 9, 'OL-009-HQ', 'Hộp quà doanh nghiệp', 200, '2 × 50 g', 890000, NULL, 18, 5),
  (12, 10, 'OL-010-A250', 'Ấm 250 ml', NULL, 'Ấm 250 ml', 560000, 520000, 22, 3),
  (13, 2, 'OL-002-T500', 'Túi 500 g', 500, 'Túi 500 g', 720000, NULL, 12, 5);

-- Bảng 9: nha_cung_cap ------------------------------------------------
INSERT INTO nha_cung_cap (id, ten_nha_cung_cap, ma_so_thue, nguoi_lien_he, so_dien_thoai, email, dia_chi) VALUES
  (1, 'Hợp tác xã Chè Tân Cương Thái Nguyên', '4600123456', 'Nguyễn Văn Bình', '02803876501', 'tancuong@che.vn', 'Xã Tân Cương, TP. Thái Nguyên, Thái Nguyên'),
  (2, 'Công ty Chè Mộc Châu', '5500234567', 'Lò Thị Hương', '02123876502', 'mocchau@che.vn', 'Thị trấn Nông trường Mộc Châu, Sơn La'),
  (3, 'Công ty TNHH Trà Bảo Lộc', '5800345678', 'Đặng Quốc Bảo', '02633876503', 'baoloc@tra.vn', 'Phường Lộc Phát, TP. Bảo Lộc, Lâm Đồng'),
  (4, 'Công ty Bao bì giấy Việt Phát', '0100456789', 'Trịnh Thị Lan', '02433876504', 'vietphat@bao.vn', 'KCN Quang Minh, Mê Linh, Hà Nội'),
  (5, 'Cơ sở Gốm sứ Bát Tràng An Phú', '0100567890', 'Phạm Văn An', '02433876505', 'anphu@bat.vn', 'Xã Bát Tràng, Gia Lâm, Hà Nội');

-- Bảng 10: phieu_nhap ------------------------------------------------
INSERT INTO phieu_nhap (id, ma_phieu, nha_cung_cap_id, nguoi_dung_id, ngay_nhap, tong_tien, trang_thai, ghi_chu) VALUES
  (1, 'PN-2026-001', 1, 2, '2026-09-05 08:30:00', 77800000, 'DA_DUYET', 'Nhập trà vụ Thu, lô Tân Cương'),
  (2, 'PN-2026-002', 2, 2, '2026-09-12 09:15:00', 83100000, 'DA_DUYET', 'Nhập trà cao sơn Mộc Châu'),
  (3, 'PN-2026-003', 3, 3, '2026-10-02 14:00:00', 83950000, 'DA_DUYET', 'Nhập trà thượng hạng Bảo Lộc'),
  (4, 'PN-2026-004', 4, 3, '2026-10-18 10:45:00', 29900000, 'DA_DUYET', 'Nhập hộp giấy và túi lọc'),
  (5, 'PN-2026-005', 5, 2, '2026-11-06 15:20:00', 0, 'NHAP', 'Nhập ấm tử sa và chén sứ');

-- Bảng 11: chi_tiet_phieu_nhap ----------------------------------------
INSERT INTO chi_tiet_phieu_nhap (phieu_nhap_id, bien_the_id, so_luong, don_gia) VALUES
  (1, 1, 300, 92000),
  (1, 2, 180, 165000),
  (1, 3, 100, 205000),
  (2, 4, 350, 118000),
  (2, 5, 80, 290000),
  (2, 6, 60, 310000),
  (3, 7, 40, 680000),
  (3, 10, 50, 830000),
  (3, 11, 25, 610000),
  (4, 8, 150, 98000),
  (4, 9, 160, 95000);

-- Bảng 12: gio_hang --------------------------------------------------
INSERT INTO gio_hang (id, nguoi_dung_id, ma_phien) VALUES
  (1, 4, NULL),
  (2, 6, NULL),
  (3, NULL, 'phien-khach-vang-lai-8f3a2c1b7d904e51');

-- Bảng 13: chi_tiet_gio_hang -----------------------------------------
INSERT INTO chi_tiet_gio_hang (gio_hang_id, bien_the_id, so_luong, don_gia, ngay_them) VALUES
  (1, 3, 1, 299000, '2026-12-02 09:12:00'),
  (1, 8, 2, 149000, '2026-12-02 09:15:00'),
  (2, 4, 1, 185000, '2026-12-03 20:41:00'),
  (3, 1, 3, 129000, '2026-12-04 08:05:00');

-- Bảng 14: ma_giam_gia ------------------------------------------------
INSERT INTO ma_giam_gia (id, ma, ten_chuong_trinh, loai_giam, gia_tri, don_hang_toi_thieu, giam_toi_da, so_luong, da_su_dung, ngay_bat_dau, ngay_ket_thuc) VALUES
  (1, 'OLONG10', 'Chào mừng khách hàng mới', 'PHAN_TRAM', 10, 200000, 50000, 500, 128, '2026-01-01 00:00:00', '2026-12-31 23:59:59'),
  (2, 'OLONG50K', 'Giảm 50.000đ cho đơn từ 500.000đ', 'SO_TIEN', 50000, 500000, NULL, 300, 96, '2026-11-01 00:00:00', '2026-12-31 23:59:59'),
  (3, 'TET2027', 'Ưu đãi Tết Nguyên Đán 2027', 'PHAN_TRAM', 15, 800000, 150000, 200, 12, '2026-12-15 00:00:00', '2027-02-15 23:59:59'),
  (4, 'FREESHIP', 'Miễn phí vận chuyển nội thành', 'SO_TIEN', 30000, 300000, NULL, 0, 214, '2026-12-01 00:00:00', '2026-12-31 23:59:59');

-- Bảng 15: don_hang --------------------------------------------------
INSERT INTO don_hang (id, ma_don_hang, nguoi_dung_id, ma_giam_gia_id, ten_nguoi_nhan, so_dien_thoai_nhan, dia_chi_giao, tong_tien_hang, tien_giam_gia, phi_van_chuyen, tong_thanh_toan, phuong_thuc_thanh_toan, trang_thai, trang_thai_thanh_toan, ghi_chu, ngay_dat) VALUES
  (1, 'OL20261120001', 4, 1, 'Phạm Thu Hà', '0912345601', 'Số 25 ngõ 68 Trần Duy Hưng, Phường Dịch Vọng, Quận Cầu Giấy, Hà Nội', 298000, 29800, 30000, 298200, 'CHUYEN_KHOAN', 'DA_GIAO', 'DA_THANH_TOAN', '', '2026-11-20 10:12:00'),
  (2, 'OL20261122001', 5, NULL, 'Vũ Đức Long', '0912345602', 'Số 88 đường Tô Hiệu, Phường An Biên, Quận Lê Chân, Hải Phòng', 430000, 0, 30000, 460000, 'COD', 'DA_GIAO', 'DA_THANH_TOAN', 'Giao giờ hành chính', '2026-11-22 14:35:00'),
  (3, 'OL20261125001', 6, 2, 'Đỗ Thị Mai', '0912345603', 'Số 305 Xô Viết Nghệ Tĩnh, Phường 25, Quận Bình Thạnh, TP. Hồ Chí Minh', 560000, 50000, 35000, 545000, 'COD', 'DA_GIAO', 'DA_THANH_TOAN', '', '2026-11-25 09:05:00'),
  (4, 'OL20261128001', 7, NULL, 'Hoàng Anh Tuấn', '0912345604', 'Số 41 đường Nguyễn Văn Linh, Phường Thạch Thang, Quận Hải Châu, Đà Nẵng', 185000, 0, 30000, 215000, 'COD', 'DA_HUY', 'CHUA_THANH_TOAN', 'Khách đổi ý', '2026-11-28 16:48:00'),
  (5, 'OL20261201001', 4, NULL, 'Phạm Thu Hà', '0912345601', 'Số 25 ngõ 68 Trần Duy Hưng, Phường Dịch Vọng, Quận Cầu Giấy, Hà Nội', 1149000, 0, 0, 1149000, 'CHUYEN_KHOAN', 'DA_GIAO', 'DA_THANH_TOAN', '', '2026-12-01 11:20:00'),
  (6, 'OL20261202001', 9, 1, 'Bùi Quang Huy', '0912345606', 'Số 17 đường Lương Ngọc Quyến, Phường Quang Trung, TP. Thái Nguyên, Thái Nguyên', 348000, 34800, 30000, 343200, 'COD', 'DANG_GIAO', 'CHUA_THANH_TOAN', '', '2026-12-02 08:30:00'),
  (7, 'OL20261203001', 5, NULL, 'Vũ Đức Long', '0912345602', 'Số 88 đường Tô Hiệu, Phường An Biên, Quận Lê Chân, Hải Phòng', 950000, 0, 0, 950000, 'CHUYEN_KHOAN', 'DA_XAC_NHAN', 'DA_THANH_TOAN', 'Hàng thượng hạng', '2026-12-03 19:02:00'),
  (8, 'OL20261204001', 6, 1, 'Đỗ Thị Mai', '0912345603', 'Số 305 Xô Viết Nghệ Tĩnh, Phường 25, Quận Bình Thạnh, TP. Hồ Chí Minh', 326000, 32600, 35000, 328400, 'COD', 'CHO_XAC_NHAN', 'CHUA_THANH_TOAN', '', '2026-12-04 07:45:00'),
  (9, 'OL20261204002', 4, NULL, 'Phạm Thu Hà', '0912345601', 'Số 12 phố Huỳnh Thúc Kháng, Phường Láng Hạ, Quận Đống Đa, Hà Nội', 430000, 0, 30000, 460000, 'COD', 'DANG_DONG_GOI', 'CHUA_THANH_TOAN', '', '2026-12-04 10:11:00'),
  (10, 'OL20261204003', 9, NULL, 'Bùi Quang Huy', '0912345606', 'Số 17 đường Lương Ngọc Quyến, Phường Quang Trung, TP. Thái Nguyên, Thái Nguyên', 1250000, 0, 0, 1250000, 'CHUYEN_KHOAN', 'DA_GIAO', 'DA_THANH_TOAN', 'Quà biếu Tết', '2026-11-15 13:26:00');

-- Bảng 16: chi_tiet_don_hang -----------------------------------------
INSERT INTO chi_tiet_don_hang (don_hang_id, bien_the_id, ten_san_pham, ten_bien_the, ma_sku, so_luong, don_gia) VALUES
  (1, 1, 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói', 'Hộp 20 túi lọc', 'OL-001-H20', 1, 129000),
  (1, 8, 'Trà Ô Long Ướp Hương Sen Túi Lọc', 'Hộp 20 túi lọc', 'OL-006-H20', 1, 169000),
  (2, 5, 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói', 'Túi 100 g lá rời', 'OL-003-T100', 1, 430000),
  (3, 10, 'Hộp Quà Tết Trà Olong Cao Cấp', 'Hộp quà Tết tiêu chuẩn', 'OL-008-HQ', 1, 1250000),
  (5, 2, 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói', 'Hộp 40 túi lọc', 'OL-001-H40', 2, 265000),
  (5, 3, 'Trà Ô Long Nguyên Bản Lá Rời 200g', 'Túi 200 g', 'OL-002-T200', 1, 299000),
  (5, 12, 'Ấm Tử Sa Pha Trà Olong 250ml', 'Ấm 250 ml', 'OL-010-A250', 1, 520000),
  (6, 4, 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói', 'Hộp 25 túi lọc', 'OL-003-H25', 2, 174000),
  (7, 7, 'Trà Ô Long Thượng Hạng Lá Rời 50g', 'Hộp 50 g', 'OL-005-H50', 1, 950000),
  (8, 1, 'Trà Ô Long Nguyên Bản Túi Lọc Hộp 20 Gói', 'Hộp 20 túi lọc', 'OL-001-H20', 2, 129000),
  (8, 9, 'Trà Ô Long Ướp Hương Nhài Túi Lọc', 'Hộp 20 túi lọc', 'OL-007-H20', 1, 160000),
  (9, 4, 'Trà Ô Long Cao Sơn Túi Lọc Hộp 25 Gói', 'Hộp 25 túi lọc', 'OL-003-H25', 2, 174000),
  (10, 10, 'Hộp Quà Tết Trà Olong Cao Cấp', 'Hộp quà Tết tiêu chuẩn', 'OL-008-HQ', 1, 1250000);

-- Bảng 17: lich_su_trang_thai_don_hang --------------------------------
INSERT INTO lich_su_trang_thai_don_hang (don_hang_id, trang_thai_cu, trang_thai_moi, ghi_chu, nguoi_dung_id, thoi_gian) VALUES
  (1, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-11-20 10:30:00'),
  (1, 'DA_XAC_NHAN', 'DANG_DONG_GOI', 'Đóng gói hàng', 2, '2026-11-20 15:00:00'),
  (1, 'DANG_DONG_GOI', 'DANG_GIAO', 'Bàn giao vận chuyển', 3, '2026-11-21 08:00:00'),
  (1, 'DANG_GIAO', 'DA_GIAO', 'Giao thành công', 3, '2026-11-22 09:40:00'),
  (2, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-11-22 15:00:00'),
  (2, 'DA_XAC_NHAN', 'DANG_GIAO', 'Xuất kho giao hàng', 3, '2026-11-23 07:30:00'),
  (2, 'DANG_GIAO', 'DA_GIAO', 'Giao thành công', 3, '2026-11-24 11:15:00'),
  (4, 'CHO_XAC_NHAN', 'DA_HUY', 'Khách yêu cầu huỷ', 2, '2026-11-28 18:00:00'),
  (6, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-12-02 09:00:00'),
  (6, 'DA_XAC_NHAN', 'DANG_GIAO', 'Xuất kho giao hàng', 3, '2026-12-03 07:00:00'),
  (8, 'CHO_XAC_NHAN', 'CHO_XAC_NHAN', 'Khách vừa đặt đơn', 4, '2026-12-04 07:45:00'),
  (3, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-11-25 09:40:00'),
  (3, 'DA_XAC_NHAN', 'DANG_DONG_GOI', 'Đóng gói hàng', 2, '2026-11-25 13:10:00'),
  (3, 'DANG_DONG_GOI', 'DANG_GIAO', 'Bàn giao vận chuyển', 3, '2026-11-26 07:20:00'),
  (3, 'DANG_GIAO', 'DA_GIAO', 'Giao thành công', 3, '2026-11-27 15:05:00'),
  (5, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-12-01 11:45:00'),
  (5, 'DA_XAC_NHAN', 'DANG_DONG_GOI', 'Đóng gói hàng', 2, '2026-12-01 16:30:00'),
  (5, 'DANG_DONG_GOI', 'DANG_GIAO', 'Bàn giao vận chuyển', 3, '2026-12-02 08:00:00'),
  (5, 'DANG_GIAO', 'DA_GIAO', 'Giao thành công', 3, '2026-12-03 10:25:00'),
  (7, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-12-04 08:15:00'),
  (9, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-12-04 11:00:00'),
  (9, 'DA_XAC_NHAN', 'DANG_DONG_GOI', 'Đóng gói hàng', 2, '2026-12-04 15:40:00'),
  (10, 'CHO_XAC_NHAN', 'DA_XAC_NHAN', 'Đã xác nhận đơn', 2, '2026-11-15 14:10:00'),
  (10, 'DA_XAC_NHAN', 'DANG_GIAO', 'Xuất kho giao hàng', 3, '2026-11-16 08:30:00'),
  (10, 'DANG_GIAO', 'DA_GIAO', 'Giao thành công', 3, '2026-11-17 16:50:00');

-- Bảng 18: danh_gia ---------------------------------------------------
INSERT INTO danh_gia (san_pham_id, nguoi_dung_id, don_hang_id, diem, tieu_de, noi_dung, trang_thai, ngay_tao) VALUES
  (1, 4, 1, 5, 'Rất thơm, đúng vị Ô Long', 'Mình uống thử hộp 20 túi, hương cốm rõ, nước xanh đẹp. Sẽ mua lại.', 'DA_DUYET', '2026-11-23 09:00:00'),
  (8, 4, 1, 4, 'Trà sen nhẹ nhàng', 'Hương sen vừa phải, không bị gắt mùi hương liệu. Đóng gói đẹp.', 'DA_DUYET', '2026-11-23 09:05:00'),
  (5, 5, 2, 5, 'Xứng đáng với giá tiền', 'Lá trà đẹp, nước xanh vàng, hậu ngọt rất lâu. Mua dùng thường xuyên.', 'DA_DUYET', '2026-11-25 20:10:00'),
  (10, 6, 3, 5, 'Hộp quà Tết rất sang', 'Mua biếu sếp, hộp in chắc chắn, chén sứ đẹp. Rất hài lòng.', 'DA_DUYET', '2026-11-27 08:30:00'),
  (2, 5, 5, 4, 'Ngon nhưng hơi đắt', 'Vị trà đậm, pha ấm tử sa rất ổn. Giá hơi cao so với túi lọc.', 'DA_DUYET', '2026-12-02 21:00:00'),
  (7, 9, 6, 4, 'Thơm nhài tự nhiên', 'Không bị kiểu hương liệu công nghiệp, uống buổi chiều rất dễ chịu.', 'DA_DUYET', '2026-12-03 10:20:00'),
  (3, 6, 8, 5, 'Đáng tiền', 'Mình mua hộp 25 túi, chia ra uống dần. Hương hoa rõ, nước không chát.', 'CHO_DUYET', '2026-12-04 08:00:00'),
  (1, 7, NULL, 3, 'Ổn', 'Tạm ổn so với giá.', 'TU_CHOI', '2026-12-01 16:00:00');

-- Bảng 19: danh_muc_bai_viet -----------------------------------------
INSERT INTO danh_muc_bai_viet (id, ten, slug, mo_ta, thu_tu) VALUES
  (1, 'Giới thiệu thương hiệu', 'gioi-thieu-thuong-hieu', 'Câu chuyện hình thành và phát triển của Trà Olong', 1),
  (2, 'Kiến thức về trà', 'kien-thuc-ve-tra', 'Cách chọn, pha và bảo quản trà Ô Long', 2),
  (3, 'Tin tức và ưu đãi', 'tin-tuc-va-uu-dai', 'Chương trình khuyến mại, sự kiện của thương hiệu', 3);

-- Bảng 20: bai_viet ---------------------------------------------------
INSERT INTO bai_viet (id, tieu_de, slug, tom_tat, noi_dung, anh_dai_dien, danh_muc_bai_viet_id, tac_gia_id, luot_xem, trang_thai, ngay_dang) VALUES
  (1, 'Câu chuyện gần 15 năm với trà Ô Long Việt', 'cau-chuyen-gan-15-nam-voi-tra-olong-viet', 'Từ một xưởng trà nhỏ ở Tân Cương đến hệ thống bán hàng trực tuyến phủ khắp cả nước.', 'Năm 2012, những người sáng lập bắt đầu từ một xưởng sao sấy nhỏ ở Tân Cương, Thái Nguyên. Sau hơn mười năm, thương hiệu đã có mặt tại 32 tỉnh thành với hơn 40 điểm bán.', '/uploads/blog/gioi-thieu-tra-olong.jpg', 1, 1, 4820, 'DA_DANG', '2026-08-10 09:00:00'),
  (2, 'Sự khác biệt giữa trà xanh, trà Ô Long và trà đen', 'su-khac-biet-giua-tra-xanh-tra-olong-va-tra-den', 'Mức độ oxy hoá quyết định hương vị và màu nước của từng loại trà.', 'Ô Long có mức oxy hoá 8-80%, nằm giữa trà xanh (không oxy hoá) và trà đen (oxy hoá hoàn toàn), nhờ vậy giữ được cả hương hoa tươi mát lẫn hậu vị ngọt sâu.', '/uploads/blog/loi-ich-tra-olong.jpg', 2, 1, 5190, 'DA_DANG', '2026-09-02 08:30:00'),
  (3, 'Cách pha trà Ô Long đúng chuẩn tại nhà', 'cach-pha-tra-olong-dung-chuan-tai-nha', 'Nhiệt độ nước, lượng trà và thời gian hãm - ba yếu tố quyết định tách trà ngon.', 'Dùng nước ở 85-90 độ C, tỉ lệ 5g trà cho 150ml nước, hãm 45-60 giây ở lần đầu và tăng dần 10 giây cho mỗi lần pha tiếp theo.', '/uploads/blog/cach-pha-tra-olong.jpg', 2, 2, 7640, 'DA_DANG', '2026-09-20 10:15:00'),
  (4, 'Bảo quản trà Ô Long: bốn sai lầm thường gặp', 'bao-quan-tra-olong-bon-sai-lam-thuong-gap', 'Ánh sáng, độ ẩm, mùi lạ và thời gian là bốn kẻ thù của lá trà.', 'Trà Ô Long rất dễ hút mùi. Không nên bảo quản trong tủ lạnh ngăn mát chung với thực phẩm, tránh ánh sáng trực tiếp và dùng hộp kín, hút chân không nếu bảo quản dài ngày.', '/uploads/blog/bao-quan-tra-dung-cach.jpg', 2, 1, 3110, 'DA_DANG', '2026-10-05 14:00:00'),
  (5, 'Ra mắt bộ quà Tết 2026 Trà Olong Thượng Hạng', 'ra-mat-bo-qua-tet-2026-tra-olong-thuong-hang', 'Bộ quà Tết gồm hai hộp trà thượng hạng và bộ chén sứ Bát Tràng, số lượng giới hạn.', 'Nhân dịp Tết Bính Ngọ 2026, thương hiệu giới hạn 500 bộ quà cao cấp, mỗi bộ gồm hai hộp 100g và một bộ chén sứ Bát Tràng.', '/uploads/blog/qua-tet-tra-olong.jpg', 3, 1, 1890, 'DA_DANG', '2026-11-20 09:00:00'),
  (6, 'Chương trình ưu đãi tháng 12: giảm 15% hộp quà', 'chuong-trinh-uu-dai-thang-12-giam-15-hop-qua', 'Áp dụng cho toàn bộ hộp quà Tết khi đặt trực tuyến.', 'Từ 15/12/2026 đến 15/02/2027, khách hàng đặt trực tuyến được giảm 15% cho toàn bộ hộp quà Tết khi nhập mã TET2026 tại bước thanh toán.', '/uploads/blog/qua-tet-tra-olong.jpg', 3, 2, 2450, 'DA_DANG', '2026-12-01 08:00:00'),
  (7, 'Nhật ký mùa trà Thu 2026 tại Mộc Châu', 'nhat-ky-mua-tra-thu-2026-tai-moc-chau', 'Ghi chép từ vùng nguyên liệu trong đợt thu hoạch chính vụ.', 'Sương sớm còn đọng trên lá, đội thu hái bắt đầu từ 5 giờ sáng để giữ trọn phần búp non. Mùa Thu năm nay được đánh giá đạt hương tốt nhất trong ba năm trở lại đây.', '/uploads/blog/tra-olong-cao-son.jpg', 1, 1, 980, 'NHAP', NULL),
  (8, 'Hướng dẫn chọn ấm pha trà theo loại trà', 'huong-dan-chon-am-pha-tra-theo-loai-tra', 'Ấm tử sa, ấm sứ và ấm thuỷ tinh phù hợp với từng nhóm trà khác nhau.', 'Mỗi chất liệu ấm giữ nhiệt khác nhau: ấm tử sa giữ nhiệt tốt cho trà Ô Long nướng, ấm sứ trung tính dễ quan sát màu nước, ấm thuỷ tinh phù hợp trà xanh cần nhiệt thấp.', '/uploads/blog/nghe-nhan-tra.jpg', 2, 2, 620, 'AN', '2026-11-10 11:00:00');

-- Bảng 21: lien_he ----------------------------------------------------
INSERT INTO lien_he (ho_ten, email, so_dien_thoai, chu_de, noi_dung, trang_thai, ngay_gui) VALUES
  ('Phạm Thu Hà', 'ha.pham@gmail.com', '0912345601', 'Hỏi về hộp quà doanh nghiệp', 'Công ty mình muốn đặt 50 hộp in logo, cho hỏi thời gian sản xuất bao lâu?', 'DA_PHAN_HOI', '2026-12-01 14:20:00'),
  ('Nguyễn Thị Lan', 'lannt@gmail.com', '0987654321', 'Đại lý phân phối', 'Mình ở Nghệ An, muốn làm đại lý phân phối trà Ô Long, cần điều kiện gì?', 'MOI', '2026-12-03 09:45:00'),
  ('Trịnh Văn Nam', 'namtv@gmail.com', NULL, 'Đơn hàng OL20261122001', 'Đơn của tôi đang giao, cho hỏi bao giờ tới Thái Nguyên?', 'DA_PHAN_HOI', '2026-12-03 16:10:00'),
  ('Lý Thị Hoa', 'hoaly@gmail.com', '0967123456', 'Góp ý website', 'Trang sản phẩm nên có thêm bộ lọc theo giá, mình tìm hơi khó.', 'DA_DONG', '2026-11-15 11:30:00');

-- Bảng 22: nhat_ky_he_thong -------------------------------------------
INSERT INTO nhat_ky_he_thong (nguoi_dung_id, hanh_dong, bang_tac_dong, khoa_chinh, dia_chi_ip, thoi_gian) VALUES
  (1, 'DANG_NHAP', 'nguoi_dung', '1', '192.168.1.10', '2026-12-04 08:00:12'),
  (2, 'SUA', 'don_hang', '9', '192.168.1.22', '2026-12-04 08:15:40'),
  (2, 'SUA', 'don_hang', '9', '192.168.1.22', '2026-12-04 08:16:05'),
  (3, 'THEM', 'phieu_nhap', '5', '192.168.1.23', '2026-12-04 09:02:33'),
  (4, 'DANG_NHAP', 'nguoi_dung', '4', '203.113.44.7', '2026-12-04 07:40:19'),
  (4, 'THEM', 'don_hang', '8', '203.113.44.7', '2026-12-04 07:45:02'),
  (1, 'XOA', 'danh_gia', '8', '192.168.1.10', '2026-12-04 10:30:00');

SET FOREIGN_KEY_CHECKS = 1;

-- =====================================================================
-- ĐỒNG BỘ ĐIỂM ĐÁNH GIÁ LƯU SẴN
-- =====================================================================
-- Cột san_pham.diem_danh_gia là giá trị phi chuẩn hoá, được cập nhật mỗi khi
-- một đánh giá được duyệt (xem DanhGiaService.capNhatDiemDanhGia). Khi nạp lại
-- dữ liệu mẫu phải tính lại từ bảng danh_gia, nếu không giá trị mồi trong tệp
-- sẽ không khớp với số đánh giá thực tế hiển thị trên giao diện.
UPDATE san_pham sp
LEFT JOIN (
    SELECT san_pham_id, ROUND(AVG(diem), 2) AS diem_tb
    FROM danh_gia
    WHERE trang_thai = 'DA_DUYET'
    GROUP BY san_pham_id
) dg ON dg.san_pham_id = sp.id
SET sp.diem_danh_gia = IFNULL(dg.diem_tb, 0);

-- Bảng 23: anh_giao_dien ----------------------------------------------
-- duong_dan = NULL nghĩa là dùng ảnh mặc định đóng gói trong classpath.
-- Quản trị viên thay ảnh ở Quản trị → Hình ảnh → Ảnh giao diện.
INSERT INTO anh_giao_dien (ma_vi_tri, ten_vi_tri, nhom, duong_dan, alt_text, ghi_chu, thu_tu) VALUES
('trang-chu-hero',     'Ảnh bìa trang chủ',                   'TRANG_CHU',  NULL, 'Trà Ô Long Thượng Hạng', 'Ảnh dọc 4:5, tối thiểu 900×1125, nền sáng để chữ trắng đè lên đọc rõ', 1),
('gioi-thieu-su-menh', 'Ảnh khối sứ mệnh (trang giới thiệu)', 'GIOI_THIEU', NULL, 'Hộp trà Olong Thượng Hạng', 'Ảnh ngang 4:3, tối thiểu 1200×900', 2),
('lien-he-ban-do',     'Bản đồ showroom (trang liên hệ)',     'LIEN_HE',    NULL, 'Bản đồ minh hoạ vị trí showroom Trà Olong tại 128 Hoàng Diệu, Ba Đình, Hà Nội', 'Ảnh ngang 16:9, tối thiểu 1200×675', 3),
('dang-nhap',          'Ảnh cột trái trang đăng nhập',        'XAC_THUC',   NULL, 'Trà Olong', 'Ảnh dọc, tối thiểu 800×1000', 4),
('dang-ky',            'Ảnh cột trái trang đăng ký',          'XAC_THUC',   NULL, 'Trà Olong', 'Ảnh dọc, tối thiểu 800×1000', 5);

-- =====================================================================
-- KIỂM TRA NHANH SAU KHI NẠP DỮ LIỆU
-- =====================================================================
SELECT 'vai_tro'              AS bang, COUNT(*) AS so_dong FROM vai_tro
UNION ALL SELECT 'nguoi_dung',            COUNT(*) FROM nguoi_dung
UNION ALL SELECT 'dia_chi_giao_hang',     COUNT(*) FROM dia_chi_giao_hang
UNION ALL SELECT 'thuong_hieu',           COUNT(*) FROM thuong_hieu
UNION ALL SELECT 'danh_muc',              COUNT(*) FROM danh_muc
UNION ALL SELECT 'san_pham',              COUNT(*) FROM san_pham
UNION ALL SELECT 'hinh_anh_san_pham',     COUNT(*) FROM hinh_anh_san_pham
UNION ALL SELECT 'bien_the_san_pham',     COUNT(*) FROM bien_the_san_pham
UNION ALL SELECT 'nha_cung_cap',          COUNT(*) FROM nha_cung_cap
UNION ALL SELECT 'phieu_nhap',            COUNT(*) FROM phieu_nhap
UNION ALL SELECT 'chi_tiet_phieu_nhap',   COUNT(*) FROM chi_tiet_phieu_nhap
UNION ALL SELECT 'gio_hang',              COUNT(*) FROM gio_hang
UNION ALL SELECT 'chi_tiet_gio_hang',     COUNT(*) FROM chi_tiet_gio_hang
UNION ALL SELECT 'ma_giam_gia',           COUNT(*) FROM ma_giam_gia
UNION ALL SELECT 'don_hang',              COUNT(*) FROM don_hang
UNION ALL SELECT 'chi_tiet_don_hang',     COUNT(*) FROM chi_tiet_don_hang
UNION ALL SELECT 'lich_su_trang_thai_don_hang', COUNT(*) FROM lich_su_trang_thai_don_hang
UNION ALL SELECT 'danh_gia',              COUNT(*) FROM danh_gia
UNION ALL SELECT 'danh_muc_bai_viet',     COUNT(*) FROM danh_muc_bai_viet
UNION ALL SELECT 'bai_viet',              COUNT(*) FROM bai_viet
UNION ALL SELECT 'lien_he',              COUNT(*) FROM lien_he
UNION ALL SELECT 'nhat_ky_he_thong',      COUNT(*) FROM nhat_ky_he_thong
UNION ALL SELECT 'anh_giao_dien',         COUNT(*) FROM anh_giao_dien;
