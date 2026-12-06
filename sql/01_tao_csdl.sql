-- =====================================================================
-- ĐỒ ÁN MÔN CÔNG NGHỆ JAVA — ĐỀ SỐ 24
-- XÂY DỰNG CƠ SỞ DỮ LIỆU HỆ THỐNG WEBSITE GIỚI THIỆU VÀ BÁN CÁC
-- SẢN PHẨM TRÀ THƯƠNG HIỆU TRÀ OLONG
-- ---------------------------------------------------------------------
-- File     : 01_tao_csdl.sql
-- Mô tả    : Script tạo toàn bộ cơ sở dữ liệu (DDL)
-- Hệ quản trị: MySQL 8.0.36 (InnoDB, utf8mb4)
-- =====================================================================

DROP DATABASE IF EXISTS tra_olong_db;
CREATE DATABASE tra_olong_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
USE tra_olong_db;

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- =====================================================================
-- PHẦN 1. CÁC BẢNG DANH MỤC DÙNG CHUNG
-- =====================================================================

-- ---------------------------------------------------------------------
-- Bảng 1: vai_tro — Vai trò của người dùng trong hệ thống
-- ---------------------------------------------------------------------
CREATE TABLE vai_tro (
    id            INT UNSIGNED    NOT NULL AUTO_INCREMENT,
    ma_vai_tro    VARCHAR(20)     NOT NULL COMMENT 'Mã vai trò: ADMIN, NHANVIEN, KHACHHANG',
    ten_vai_tro   VARCHAR(50)     NOT NULL COMMENT 'Tên hiển thị của vai trò',
    mo_ta         VARCHAR(255)        NULL COMMENT 'Mô tả quyền hạn của vai trò',
    ngay_tao      DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_vai_tro PRIMARY KEY (id),
    CONSTRAINT uq_vai_tro_ma UNIQUE (ma_vai_tro)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Vai trò người dùng (phân quyền)';

-- ---------------------------------------------------------------------
-- Bảng 2: nguoi_dung — Tài khoản người dùng (khách hàng & quản trị)
-- ---------------------------------------------------------------------
CREATE TABLE nguoi_dung (
    id                  BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    ho_ten              VARCHAR(100)    NOT NULL COMMENT 'Họ và tên đầy đủ',
    email               VARCHAR(150)    NOT NULL COMMENT 'Email đăng nhập, duy nhất',
    so_dien_thoai       VARCHAR(15)         NULL COMMENT 'Số điện thoại liên hệ',
    mat_khau            VARCHAR(255)    NOT NULL COMMENT 'Mật khẩu đã mã hoá BCrypt',
    gioi_tinh           ENUM('NAM','NU','KHAC') NULL,
    ngay_sinh           DATE                NULL,
    anh_dai_dien        VARCHAR(255)        NULL COMMENT 'Đường dẫn ảnh đại diện',
    vai_tro_id          INT UNSIGNED    NOT NULL COMMENT 'FK → vai_tro.id',
    trang_thai          ENUM('HOAT_DONG','BI_KHOA','CHO_XAC_THUC')
                                        NOT NULL DEFAULT 'HOAT_DONG',
    email_da_xac_thuc   TINYINT(1)      NOT NULL DEFAULT 0,
    lan_dang_nhap_cuoi  DATETIME            NULL,
    ngay_tao            DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ngay_cap_nhat       DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                        ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT pk_nguoi_dung PRIMARY KEY (id),
    CONSTRAINT uq_nguoi_dung_email UNIQUE (email),
    CONSTRAINT uq_nguoi_dung_sdt   UNIQUE (so_dien_thoai),
    CONSTRAINT fk_nguoi_dung_vai_tro
        FOREIGN KEY (vai_tro_id) REFERENCES vai_tro (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT ck_nguoi_dung_sdt
        CHECK (so_dien_thoai IS NULL OR so_dien_thoai REGEXP '^0[0-9]{9,10}$'),
    CONSTRAINT ck_nguoi_dung_tuoi
        CHECK (ngay_sinh IS NULL OR ngay_sinh >= '1900-01-01'),
    INDEX idx_nguoi_dung_vai_tro (vai_tro_id, trang_thai)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Tài khoản người dùng của website';

-- ---------------------------------------------------------------------
-- Bảng 3: dia_chi_giao_hang — Sổ địa chỉ nhận hàng của khách
-- ---------------------------------------------------------------------
CREATE TABLE dia_chi_giao_hang (
    id                BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    nguoi_dung_id     BIGINT UNSIGNED NOT NULL,
    ten_nguoi_nhan    VARCHAR(100)    NOT NULL,
    so_dien_thoai     VARCHAR(15)     NOT NULL,
    tinh_thanh        VARCHAR(100)    NOT NULL COMMENT 'Tỉnh / Thành phố',
    quan_huyen        VARCHAR(100)    NOT NULL COMMENT 'Quận / Huyện',
    phuong_xa         VARCHAR(100)    NOT NULL COMMENT 'Phường / Xã',
    dia_chi_chi_tiet  VARCHAR(255)    NOT NULL COMMENT 'Số nhà, tên đường',
    la_mac_dinh       TINYINT(1)      NOT NULL DEFAULT 0,
    ngay_tao          DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_dia_chi_giao_hang PRIMARY KEY (id),
    CONSTRAINT fk_dia_chi_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT ck_dia_chi_sdt
        CHECK (so_dien_thoai REGEXP '^0[0-9]{9,10}$'),
    INDEX idx_dia_chi_nguoi_dung (nguoi_dung_id, la_mac_dinh)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Sổ địa chỉ giao hàng của khách hàng';

-- =====================================================================
-- PHẦN 2. NHÓM BẢNG SẢN PHẨM
-- =====================================================================

-- ---------------------------------------------------------------------
-- Bảng 4: thuong_hieu — Thương hiệu trà
-- ---------------------------------------------------------------------
CREATE TABLE thuong_hieu (
    id               INT UNSIGNED NOT NULL AUTO_INCREMENT,
    ten_thuong_hieu  VARCHAR(100) NOT NULL COMMENT 'Ví dụ: Trà Olong, Trà Olong Cao Sơn',
    slug             VARCHAR(120) NOT NULL COMMENT 'Chuỗi thân thiện URL, duy nhất',
    logo_url         VARCHAR(255)     NULL,
    xuat_xu          VARCHAR(100)     NULL COMMENT 'Vùng nguyên liệu',
    nam_thanh_lap    SMALLINT         NULL,
    mo_ta            TEXT             NULL COMMENT 'Giới thiệu về thương hiệu',
    trang_thai       TINYINT(1)   NOT NULL DEFAULT 1,
    CONSTRAINT pk_thuong_hieu PRIMARY KEY (id),
    CONSTRAINT uq_thuong_hieu_ten  UNIQUE (ten_thuong_hieu),
    CONSTRAINT uq_thuong_hieu_slug UNIQUE (slug)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Thương hiệu / dòng trà';

-- ---------------------------------------------------------------------
-- Bảng 5: danh_muc — Danh mục sản phẩm (tự tham chiếu, phân cấp)
-- ---------------------------------------------------------------------
CREATE TABLE danh_muc (
    id               INT UNSIGNED NOT NULL AUTO_INCREMENT,
    danh_muc_cha_id  INT UNSIGNED     NULL COMMENT 'Danh mục cấp trên (NULL nếu là gốc)',
    ten_danh_muc     VARCHAR(100) NOT NULL,
    slug             VARCHAR(120) NOT NULL,
    mo_ta            VARCHAR(500)     NULL,
    thu_tu           INT          NOT NULL DEFAULT 0 COMMENT 'Thứ tự hiển thị',
    trang_thai       TINYINT(1)   NOT NULL DEFAULT 1,
    CONSTRAINT pk_danh_muc PRIMARY KEY (id),
    CONSTRAINT uq_danh_muc_slug UNIQUE (slug),
    CONSTRAINT fk_danh_muc_cha
        FOREIGN KEY (danh_muc_cha_id) REFERENCES danh_muc (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    -- Ràng buộc "danh mục không thể là cha của chính nó" được bảo đảm ở
    -- tầng ứng dụng (Service) vì MySQL không cho phép CHECK trên cột có
    -- tham gia khóa ngoại với hành động tham chiếu.
    INDEX idx_danh_muc_cha (danh_muc_cha_id, thu_tu)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Danh mục sản phẩm phân cấp';

-- ---------------------------------------------------------------------
-- Bảng 6: san_pham — Thông tin chung của sản phẩm trà
-- ---------------------------------------------------------------------
CREATE TABLE san_pham (
    id                    BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    ma_san_pham           VARCHAR(20)     NOT NULL COMMENT 'Mã nội bộ, ví dụ OL-001',
    ten_san_pham          VARCHAR(200)    NOT NULL,
    slug                  VARCHAR(220)    NOT NULL,
    danh_muc_id           INT UNSIGNED    NOT NULL,
    thuong_hieu_id        INT UNSIGNED    NOT NULL,
    mo_ta_ngan            VARCHAR(500)        NULL COMMENT 'Mô tả ngắn hiển thị ở danh sách',
    mo_ta_chi_tiet        LONGTEXT            NULL COMMENT 'Bài viết giới thiệu chi tiết',
    thanh_phan            VARCHAR(1000)       NULL COMMENT 'Thành phần nguyên liệu',
    huong_vi              VARCHAR(255)        NULL COMMENT 'Hương và vị đặc trưng',
    xuat_xu               VARCHAR(100)        NULL,
    quy_cach_dong_goi     VARCHAR(100)        NULL,
    huong_dan_bao_quan    VARCHAR(500)        NULL,
    nhiet_do_pha          VARCHAR(100)        NULL COMMENT 'Ví dụ: 85–90°C',
    gia_niem_yet          DECIMAL(12,0)   NOT NULL COMMENT 'Giá niêm yết (VNĐ)',
    diem_danh_gia         DECIMAL(3,2)    NOT NULL DEFAULT 0.00 COMMENT 'Điểm TB 0–5',
    luot_xem              INT UNSIGNED    NOT NULL DEFAULT 0,
    noi_bat               TINYINT(1)      NOT NULL DEFAULT 0,
    trang_thai            ENUM('NHAP','DANG_BAN','NGUNG_BAN','HET_HANG')
                                          NOT NULL DEFAULT 'DANG_BAN',
    ngay_tao              DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ngay_cap_nhat         DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                          ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT pk_san_pham PRIMARY KEY (id),
    CONSTRAINT uq_san_pham_ma   UNIQUE (ma_san_pham),
    CONSTRAINT uq_san_pham_slug UNIQUE (slug),
    CONSTRAINT fk_san_pham_danh_muc
        FOREIGN KEY (danh_muc_id) REFERENCES danh_muc (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_san_pham_thuong_hieu
        FOREIGN KEY (thuong_hieu_id) REFERENCES thuong_hieu (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT ck_san_pham_gia CHECK (gia_niem_yet >= 0),
    CONSTRAINT ck_san_pham_diem CHECK (diem_danh_gia BETWEEN 0 AND 5),
    INDEX idx_san_pham_danh_muc  (danh_muc_id, trang_thai),
    INDEX idx_san_pham_thuong_hieu (thuong_hieu_id, trang_thai),
    INDEX idx_san_pham_gia       (gia_niem_yet),
    FULLTEXT KEY ft_san_pham_tim_kiem (ten_san_pham, mo_ta_ngan)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Sản phẩm trà (thông tin chung)';

-- ---------------------------------------------------------------------
-- Bảng 7: hinh_anh_san_pham — Thư viện ảnh của sản phẩm (1-n)
-- ---------------------------------------------------------------------
CREATE TABLE hinh_anh_san_pham (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    san_pham_id   BIGINT UNSIGNED NOT NULL,
    duong_dan     VARCHAR(255)    NOT NULL,
    alt_text      VARCHAR(200)        NULL COMMENT 'Mô tả ảnh phục vụ SEO/trợ năng',
    la_anh_chinh  TINYINT(1)      NOT NULL DEFAULT 0,
    thu_tu        SMALLINT        NOT NULL DEFAULT 0,
    CONSTRAINT pk_hinh_anh_san_pham PRIMARY KEY (id),
    CONSTRAINT fk_hinh_anh_san_pham
        FOREIGN KEY (san_pham_id) REFERENCES san_pham (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    INDEX idx_hinh_anh_san_pham (san_pham_id, la_anh_chinh, thu_tu)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Hình ảnh của sản phẩm';

-- ---------------------------------------------------------------------
-- Bảng 8: bien_the_san_pham — Biến thể / quy cách đóng gói (1-n)
-- Đây là nơi lưu giá bán thực tế và số lượng tồn kho.
-- ---------------------------------------------------------------------
CREATE TABLE bien_the_san_pham (
    id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    san_pham_id     BIGINT UNSIGNED NOT NULL,
    ma_sku          VARCHAR(30)     NOT NULL COMMENT 'Mã quản lý kho, duy nhất',
    ten_bien_the    VARCHAR(150)    NOT NULL COMMENT 'Ví dụ: Hộp 20 túi lọc',
    khoi_luong_gram INT                 NULL,
    quy_cach        VARCHAR(100)        NULL COMMENT 'Ví dụ: 20 túi × 2 g',
    gia_ban         DECIMAL(12,0)   NOT NULL,
    gia_khuyen_mai  DECIMAL(12,0)       NULL COMMENT 'Giá sau giảm, NULL nếu không giảm',
    so_luong_ton    INT             NOT NULL DEFAULT 0,
    so_luong_toi_thieu INT          NOT NULL DEFAULT 5 COMMENT 'Ngưỡng cảnh báo tồn',
    trang_thai      TINYINT(1)      NOT NULL DEFAULT 1,
    CONSTRAINT pk_bien_the_san_pham PRIMARY KEY (id),
    CONSTRAINT uq_bien_the_sku UNIQUE (ma_sku),
    CONSTRAINT uq_bien_the_ten UNIQUE (san_pham_id, ten_bien_the),
    CONSTRAINT fk_bien_the_san_pham
        FOREIGN KEY (san_pham_id) REFERENCES san_pham (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT ck_bien_the_gia_ban CHECK (gia_ban > 0),
    CONSTRAINT ck_bien_the_gia_km
        CHECK (gia_khuyen_mai IS NULL
               OR (gia_khuyen_mai > 0 AND gia_khuyen_mai < gia_ban)),
    CONSTRAINT ck_bien_the_ton CHECK (so_luong_ton >= 0),
    INDEX idx_bien_the_san_pham (san_pham_id, trang_thai),
    INDEX idx_bien_the_ton (so_luong_ton)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Biến thể sản phẩm theo quy cách đóng gói';

-- =====================================================================
-- PHẦN 3. NHÓM BẢNG NHẬP HÀNG
-- =====================================================================

-- ---------------------------------------------------------------------
-- Bảng 9: nha_cung_cap — Nhà cung cấp / xưởng chè
-- ---------------------------------------------------------------------
CREATE TABLE nha_cung_cap (
    id                INT UNSIGNED NOT NULL AUTO_INCREMENT,
    ten_nha_cung_cap  VARCHAR(200) NOT NULL,
    ma_so_thue         VARCHAR(20)      NULL,
    nguoi_lien_he     VARCHAR(100)      NULL,
    so_dien_thoai     VARCHAR(15)       NULL,
    email             VARCHAR(150)      NULL,
    dia_chi           VARCHAR(255)      NULL,
    ghi_chu           VARCHAR(500)      NULL,
    trang_thai        TINYINT(1)   NOT NULL DEFAULT 1,
    CONSTRAINT pk_nha_cung_cap PRIMARY KEY (id),
    CONSTRAINT uq_nha_cung_cap_mst UNIQUE (ma_so_thue),
    CONSTRAINT ck_ncc_sdt
        CHECK (so_dien_thoai IS NULL
               OR so_dien_thoai REGEXP '^0[0-9]{9,10}$')
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Nhà cung cấp nguyên liệu trà';

-- ---------------------------------------------------------------------
-- Bảng 10: phieu_nhap — Phiếu nhập kho (header)
-- ---------------------------------------------------------------------
CREATE TABLE phieu_nhap (
    id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    ma_phieu        VARCHAR(20)     NOT NULL COMMENT 'Ví dụ PN-2025-001',
    nha_cung_cap_id INT UNSIGNED    NOT NULL,
    nguoi_dung_id   BIGINT UNSIGNED NOT NULL COMMENT 'Nhân viên lập phiếu',
    ngay_nhap       DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tong_tien       DECIMAL(14,0)   NOT NULL DEFAULT 0,
    trang_thai      ENUM('NHAP','DA_DUYET','HUY') NOT NULL DEFAULT 'NHAP',
    ghi_chu         VARCHAR(500)        NULL,
    CONSTRAINT pk_phieu_nhap PRIMARY KEY (id),
    CONSTRAINT uq_phieu_nhap_ma UNIQUE (ma_phieu),
    CONSTRAINT fk_phieu_nhap_ncc
        FOREIGN KEY (nha_cung_cap_id) REFERENCES nha_cung_cap (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_phieu_nhap_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    INDEX idx_phieu_nhap_ngay (ngay_nhap)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Phiếu nhập kho';

-- ---------------------------------------------------------------------
-- Bảng 11: chi_tiet_phieu_nhap — Chi tiết phiếu nhập (detail)
-- ---------------------------------------------------------------------
CREATE TABLE chi_tiet_phieu_nhap (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    phieu_nhap_id BIGINT UNSIGNED NOT NULL,
    bien_the_id   BIGINT UNSIGNED NOT NULL,
    so_luong      INT             NOT NULL,
    don_gia       DECIMAL(12,0)   NOT NULL COMMENT 'Giá nhập trên một đơn vị',
    thanh_tien    DECIMAL(14,0)   GENERATED ALWAYS AS (so_luong * don_gia) STORED,
    CONSTRAINT pk_chi_tiet_phieu_nhap PRIMARY KEY (id),
    CONSTRAINT uq_ctpn UNIQUE (phieu_nhap_id, bien_the_id),
    CONSTRAINT fk_ctpn_phieu_nhap
        FOREIGN KEY (phieu_nhap_id) REFERENCES phieu_nhap (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_ctpn_bien_the
        FOREIGN KEY (bien_the_id) REFERENCES bien_the_san_pham (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT ck_ctpn_so_luong CHECK (so_luong > 0),
    CONSTRAINT ck_ctpn_don_gia  CHECK (don_gia > 0)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Chi tiết phiếu nhập kho';

-- =====================================================================
-- PHẦN 4. NHÓM BẢNG GIỎ HÀNG VÀ ĐƠN HÀNG
-- =====================================================================

-- ---------------------------------------------------------------------
-- Bảng 12: gio_hang — Giỏ hàng của người dùng
-- ---------------------------------------------------------------------
CREATE TABLE gio_hang (
    id             BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    nguoi_dung_id  BIGINT UNSIGNED     NULL COMMENT 'NULL nếu là khách vãng lai',
    ma_phien       VARCHAR(64)         NULL COMMENT 'Mã phiên cho khách chưa đăng nhập',
    ngay_tao       DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ngay_cap_nhat  DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                   ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT pk_gio_hang PRIMARY KEY (id),
    CONSTRAINT uq_gio_hang_nguoi_dung UNIQUE (nguoi_dung_id),
    CONSTRAINT uq_gio_hang_phien UNIQUE (ma_phien),
    CONSTRAINT fk_gio_hang_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    -- Ràng buộc "giỏ hàng phải thuộc về một người dùng hoặc một phiên"
    -- được kiểm tra ở tầng ứng dụng vì cột nguoi_dung_id tham gia khóa
    -- ngoại có hành động tham chiếu (MySQL không cho phép CHECK).
    INDEX idx_gio_hang_phien (ma_phien)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Giỏ hàng';

-- ---------------------------------------------------------------------
-- Bảng 13: chi_tiet_gio_hang — Sản phẩm trong giỏ
-- ---------------------------------------------------------------------
CREATE TABLE chi_tiet_gio_hang (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    gio_hang_id   BIGINT UNSIGNED NOT NULL,
    bien_the_id   BIGINT UNSIGNED NOT NULL,
    so_luong      INT             NOT NULL,
    don_gia       DECIMAL(12,0)   NOT NULL COMMENT 'Giá tại thời điểm thêm vào giỏ',
    ngay_them     DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_chi_tiet_gio_hang PRIMARY KEY (id),
    CONSTRAINT uq_ctgh UNIQUE (gio_hang_id, bien_the_id),
    CONSTRAINT fk_ctgh_gio_hang
        FOREIGN KEY (gio_hang_id) REFERENCES gio_hang (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_ctgh_bien_the
        FOREIGN KEY (bien_the_id) REFERENCES bien_the_san_pham (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT ck_ctgh_so_luong CHECK (so_luong > 0)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Chi tiết giỏ hàng';

-- ---------------------------------------------------------------------
-- Bảng 14: ma_giam_gia — Mã khuyến mại / voucher
-- ---------------------------------------------------------------------
CREATE TABLE ma_giam_gia (
    id                 INT UNSIGNED  NOT NULL AUTO_INCREMENT,
    ma                 VARCHAR(30)   NOT NULL COMMENT 'Chuỗi khách nhập, ví dụ OLONG10',
    ten_chuong_trinh   VARCHAR(150)  NOT NULL,
    loai_giam          ENUM('PHAN_TRAM','SO_TIEN') NOT NULL,
    gia_tri            DECIMAL(12,0) NOT NULL COMMENT '% hoặc số tiền giảm',
    don_hang_toi_thieu DECIMAL(12,0) NOT NULL DEFAULT 0,
    giam_toi_da        DECIMAL(12,0)     NULL COMMENT 'Trần giảm khi loại = PHAN_TRAM',
    so_luong           INT           NOT NULL DEFAULT 0 COMMENT '0 = không giới hạn',
    da_su_dung         INT           NOT NULL DEFAULT 0,
    ngay_bat_dau       DATETIME      NOT NULL,
    ngay_ket_thuc      DATETIME      NOT NULL,
    trang_thai         TINYINT(1)    NOT NULL DEFAULT 1,
    CONSTRAINT pk_ma_giam_gia PRIMARY KEY (id),
    CONSTRAINT uq_ma_giam_gia UNIQUE (ma),
    CONSTRAINT ck_mgg_ngay CHECK (ngay_ket_thuc > ngay_bat_dau),
    CONSTRAINT ck_mgg_gia_tri CHECK (gia_tri > 0),
    CONSTRAINT ck_mgg_phan_tram
        CHECK (loai_giam <> 'PHAN_TRAM' OR gia_tri <= 100),
    CONSTRAINT ck_mgg_so_luong CHECK (da_su_dung <= so_luong OR so_luong = 0)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Mã giảm giá của chương trình khuyến mại';

-- ---------------------------------------------------------------------
-- Bảng 15: don_hang — Đơn hàng (header). Lưu ảnh chụp thông tin
-- giao hàng tại thời điểm đặt để bảo toàn dữ liệu lịch sử.
-- ---------------------------------------------------------------------
CREATE TABLE don_hang (
    id                    BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    ma_don_hang           VARCHAR(20)     NOT NULL COMMENT 'Ví dụ OL20251204001',
    nguoi_dung_id         BIGINT UNSIGNED     NULL COMMENT 'NULL nếu đơn bị xoá tài khoản',
    ma_giam_gia_id        INT UNSIGNED        NULL,
    ten_nguoi_nhan        VARCHAR(100)    NOT NULL,
    so_dien_thoai_nhan    VARCHAR(15)     NOT NULL,
    dia_chi_giao          VARCHAR(500)    NOT NULL COMMENT 'Địa chỉ đầy đủ (ảnh chụp)',
    tong_tien_hang        DECIMAL(14,0)   NOT NULL DEFAULT 0,
    tien_giam_gia         DECIMAL(14,0)   NOT NULL DEFAULT 0,
    phi_van_chuyen        DECIMAL(12,0)   NOT NULL DEFAULT 0,
    tong_thanh_toan       DECIMAL(14,0)   NOT NULL,
    phuong_thuc_thanh_toan ENUM('COD','CHUYEN_KHOAN','VI_DIEN_TU')
                                          NOT NULL DEFAULT 'COD',
    trang_thai            ENUM('CHO_XAC_NHAN','DA_XAC_NHAN','DANG_DONG_GOI',
                               'DANG_GIAO','DA_GIAO','DA_HUY','HOAN_TRA')
                                          NOT NULL DEFAULT 'CHO_XAC_NHAN',
    trang_thai_thanh_toan ENUM('CHUA_THANH_TOAN','DA_THANH_TOAN','DA_HOAN_TIEN')
                                          NOT NULL DEFAULT 'CHUA_THANH_TOAN',
    ghi_chu               VARCHAR(500)        NULL,
    ngay_dat              DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ngay_cap_nhat         DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                          ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT pk_don_hang PRIMARY KEY (id),
    CONSTRAINT uq_don_hang_ma UNIQUE (ma_don_hang),
    CONSTRAINT fk_don_hang_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT fk_don_hang_ma_giam_gia
        FOREIGN KEY (ma_giam_gia_id) REFERENCES ma_giam_gia (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT ck_don_hang_tong   CHECK (tong_thanh_toan >= 0),
    CONSTRAINT ck_don_hang_giam   CHECK (tien_giam_gia >= 0),
    CONSTRAINT ck_don_hang_sdt
        CHECK (so_dien_thoai_nhan REGEXP '^0[0-9]{9,10}$'),
    CONSTRAINT ck_don_hang_cong_thuc
        CHECK (tong_thanh_toan =
               tong_tien_hang - tien_giam_gia + phi_van_chuyen),
    INDEX idx_don_hang_nguoi_dung (nguoi_dung_id, ngay_dat),
    INDEX idx_don_hang_trang_thai (trang_thai, ngay_dat),
    INDEX idx_don_hang_ngay_dat  (ngay_dat)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Đơn hàng';

-- ---------------------------------------------------------------------
-- Bảng 16: chi_tiet_don_hang — Chi tiết đơn hàng (detail).
-- Lưu ảnh chụp tên và giá sản phẩm để không bị thay đổi về sau.
-- ---------------------------------------------------------------------
CREATE TABLE chi_tiet_don_hang (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    don_hang_id   BIGINT UNSIGNED NOT NULL,
    bien_the_id   BIGINT UNSIGNED NOT NULL,
    ten_san_pham  VARCHAR(200)    NOT NULL COMMENT 'Ảnh chụp tên sản phẩm',
    ten_bien_the  VARCHAR(150)    NOT NULL COMMENT 'Ảnh chụp quy cách',
    ma_sku        VARCHAR(30)     NOT NULL,
    so_luong      INT             NOT NULL,
    don_gia       DECIMAL(12,0)   NOT NULL COMMENT 'Ảnh chụp giá bán',
    thanh_tien    DECIMAL(14,0)   GENERATED ALWAYS AS (so_luong * don_gia) STORED,
    CONSTRAINT pk_chi_tiet_don_hang PRIMARY KEY (id),
    CONSTRAINT fk_ctdh_don_hang
        FOREIGN KEY (don_hang_id) REFERENCES don_hang (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_ctdh_bien_the
        FOREIGN KEY (bien_the_id) REFERENCES bien_the_san_pham (id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT ck_ctdh_so_luong CHECK (so_luong > 0),
    CONSTRAINT ck_ctdh_don_gia  CHECK (don_gia >= 0),
    INDEX idx_ctdh_don_hang (don_hang_id),
    INDEX idx_ctdh_bien_the (bien_the_id)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Chi tiết đơn hàng';

-- ---------------------------------------------------------------------
-- Bảng 17: lich_su_trang_thai_don_hang — Nhật ký đổi trạng thái đơn
-- ---------------------------------------------------------------------
CREATE TABLE lich_su_trang_thai_don_hang (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    don_hang_id   BIGINT UNSIGNED NOT NULL,
    trang_thai_cu VARCHAR(30)         NULL,
    trang_thai_moi VARCHAR(30)    NOT NULL,
    ghi_chu       VARCHAR(500)        NULL,
    nguoi_dung_id BIGINT UNSIGNED     NULL COMMENT 'Người thực hiện thay đổi',
    thoi_gian     DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_ls_tt_don_hang PRIMARY KEY (id),
    CONSTRAINT fk_ls_tt_don_hang
        FOREIGN KEY (don_hang_id) REFERENCES don_hang (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_ls_tt_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    INDEX idx_ls_tt_don_hang (don_hang_id, thoi_gian)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Lịch sử thay đổi trạng thái đơn hàng';

-- =====================================================================
-- PHẦN 5. NHÓM BẢNG NỘI DUNG VÀ TƯƠNG TÁC
-- =====================================================================

-- ---------------------------------------------------------------------
-- Bảng 18: danh_gia — Đánh giá sản phẩm của khách
-- ---------------------------------------------------------------------
CREATE TABLE danh_gia (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    san_pham_id   BIGINT UNSIGNED NOT NULL,
    nguoi_dung_id BIGINT UNSIGNED NOT NULL,
    don_hang_id   BIGINT UNSIGNED     NULL COMMENT 'Đơn đã mua (xác thực người mua)',
    diem          TINYINT         NOT NULL COMMENT 'Số sao 1–5',
    tieu_de       VARCHAR(200)        NULL,
    noi_dung      TEXT                NULL,
    trang_thai    ENUM('CHO_DUYET','DA_DUYET','TU_CHOI')
                                  NOT NULL DEFAULT 'CHO_DUYET',
    ngay_tao      DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_danh_gia PRIMARY KEY (id),
    CONSTRAINT fk_danh_gia_san_pham
        FOREIGN KEY (san_pham_id) REFERENCES san_pham (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_danh_gia_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_danh_gia_don_hang
        FOREIGN KEY (don_hang_id) REFERENCES don_hang (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT ck_danh_gia_diem CHECK (diem BETWEEN 1 AND 5),
    CONSTRAINT uq_danh_gia_mot_lan UNIQUE (san_pham_id, nguoi_dung_id, don_hang_id),
    INDEX idx_danh_gia_san_pham (san_pham_id, trang_thai, ngay_tao)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Đánh giá sản phẩm';

-- ---------------------------------------------------------------------
-- Bảng 19: danh_muc_bai_viet — Danh mục bài viết giới thiệu
-- ---------------------------------------------------------------------
CREATE TABLE danh_muc_bai_viet (
    id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
    ten        VARCHAR(100) NOT NULL,
    slug       VARCHAR(120) NOT NULL,
    mo_ta      VARCHAR(500)     NULL,
    thu_tu     INT          NOT NULL DEFAULT 0,
    trang_thai TINYINT(1)   NOT NULL DEFAULT 1,
    CONSTRAINT pk_danh_muc_bai_viet PRIMARY KEY (id),
    CONSTRAINT uq_danh_muc_bai_viet_slug UNIQUE (slug)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Danh mục bài viết giới thiệu';

-- ---------------------------------------------------------------------
-- Bảng 20: bai_viet — Bài viết giới thiệu thương hiệu, kiến thức trà
-- ---------------------------------------------------------------------
CREATE TABLE bai_viet (
    id                   BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    tieu_de              VARCHAR(250)    NOT NULL,
    slug                 VARCHAR(270)    NOT NULL,
    tom_tat              VARCHAR(500)        NULL,
    noi_dung             LONGTEXT            NULL,
    anh_dai_dien         VARCHAR(255)        NULL,
    danh_muc_bai_viet_id INT UNSIGNED        NULL,
    tac_gia_id           BIGINT UNSIGNED     NULL,
    luot_xem             INT UNSIGNED    NOT NULL DEFAULT 0,
    trang_thai           ENUM('NHAP','DA_DANG','AN') NOT NULL DEFAULT 'NHAP',
    ngay_dang            DATETIME            NULL,
    ngay_tao             DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_bai_viet PRIMARY KEY (id),
    CONSTRAINT uq_bai_viet_slug UNIQUE (slug),
    CONSTRAINT fk_bai_viet_danh_muc
        FOREIGN KEY (danh_muc_bai_viet_id) REFERENCES danh_muc_bai_viet (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT fk_bai_viet_tac_gia
        FOREIGN KEY (tac_gia_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    FULLTEXT KEY ft_bai_viet_tim_kiem (tieu_de, tom_tat)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Bài viết giới thiệu thương hiệu và kiến thức về trà';

-- ---------------------------------------------------------------------
-- Bảng 21: lien_he — Ý kiến liên hệ gửi từ website
-- ---------------------------------------------------------------------
CREATE TABLE lien_he (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    ho_ten        VARCHAR(100)    NOT NULL,
    email         VARCHAR(150)    NOT NULL,
    so_dien_thoai VARCHAR(15)         NULL,
    chu_de        VARCHAR(200)    NOT NULL,
    noi_dung      TEXT            NOT NULL,
    trang_thai    ENUM('MOI','DA_PHAN_HOI','DA_DONG') NOT NULL DEFAULT 'MOI',
    ngay_gui      DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_lien_he PRIMARY KEY (id),
    CONSTRAINT ck_lien_he_sdt
        CHECK (so_dien_thoai IS NULL
               OR so_dien_thoai REGEXP '^0[0-9]{9,10}$'),
    INDEX idx_lien_he_trang_thai (trang_thai, ngay_gui)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Liên hệ từ khách hàng';

-- ---------------------------------------------------------------------
-- Bảng 22: nhat_ky_he_thong — Nhật ký thao tác (audit log)
-- ---------------------------------------------------------------------
CREATE TABLE nhat_ky_he_thong (
    id            BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    nguoi_dung_id BIGINT UNSIGNED     NULL,
    hanh_dong     VARCHAR(50)     NOT NULL COMMENT 'THEM, SUA, XOA, DANG_NHAP...',
    bang_tac_dong VARCHAR(50)         NULL,
    khoa_chinh    VARCHAR(50)         NULL,
    du_lieu_cu    JSON                NULL,
    du_lieu_moi   JSON                NULL,
    dia_chi_ip    VARCHAR(45)         NULL,
    thoi_gian     DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_nhat_ky_he_thong PRIMARY KEY (id),
    CONSTRAINT fk_nhat_ky_nguoi_dung
        FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung (id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    INDEX idx_nhat_ky_thoi_gian (thoi_gian),
    INDEX idx_nhat_ky_nguoi_dung (nguoi_dung_id, thoi_gian)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Nhật ký thao tác trên hệ thống';

-- ---------------------------------------------------------------------
-- Bảng 23: anh_giao_dien — Ảnh giao diện do quản trị viên tải lên
-- ---------------------------------------------------------------------
CREATE TABLE anh_giao_dien (
    id           INT UNSIGNED    NOT NULL AUTO_INCREMENT,
    ma_vi_tri    VARCHAR(50)     NOT NULL COMMENT 'Khoá kỹ thuật, mã nguồn tra theo',
    ten_vi_tri   VARCHAR(150)    NOT NULL COMMENT 'Nhãn hiển thị ở trang quản trị',
    nhom         VARCHAR(30)     NOT NULL COMMENT 'TRANG_CHU, GIOI_THIEU, LIEN_HE, XAC_THUC',
    duong_dan    VARCHAR(255)        NULL COMMENT 'NULL = dùng ảnh mặc định đóng gói sẵn',
    alt_text     VARCHAR(200)        NULL COMMENT 'Mô tả ảnh cho SEO và trình đọc màn hình',
    ghi_chu      VARCHAR(255)        NULL COMMENT 'Gợi ý kích thước cho người tải lên',
    thu_tu       SMALLINT        NOT NULL DEFAULT 0,
    ngay_cap_nhat DATETIME       NOT NULL DEFAULT CURRENT_TIMESTAMP
                                 ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT pk_anh_giao_dien PRIMARY KEY (id),
    CONSTRAINT uq_anh_giao_dien_vi_tri UNIQUE (ma_vi_tri),
    INDEX idx_anh_giao_dien_nhom (nhom, thu_tu)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci
  COMMENT = 'Ảnh giao diện tĩnh cho phép quản trị viên thay thế';

SET FOREIGN_KEY_CHECKS = 1;

-- =====================================================================
-- KIỂM TRA KẾT QUẢ
-- =====================================================================
SELECT TABLE_NAME        AS 'Bảng',
       TABLE_COMMENT     AS 'Mô tả',
       TABLE_ROWS        AS 'Số dòng ước lượng'
FROM information_schema.TABLES
WHERE TABLE_SCHEMA = 'tra_olong_db'
ORDER BY TABLE_NAME;
