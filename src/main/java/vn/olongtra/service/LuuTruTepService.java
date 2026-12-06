package vn.olongtra.service;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import javax.imageio.ImageIO;
import javax.imageio.ImageReader;
import javax.imageio.stream.ImageInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.Iterator;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.util.Locale;
import java.util.Set;
import java.util.UUID;

/**
 * Lưu tệp ảnh do người dùng tải lên vào thư mục ngoài mã nguồn.
 *
 * <p>Ba lớp kiểm tra trước khi ghi tệp: kích thước, đuôi tệp và <em>byte đầu
 * tệp</em>. Hai lớp đầu đều do phía máy khách khai báo nên có thể làm giả; lớp
 * thứ ba đọc trực tiếp nội dung nên không thể lừa — đó là lý do vẫn phải kiểm
 * tra dù đã lọc theo {@code Content-Type}.</p>
 *
 * <p>Tên tệp luôn được sinh lại (UUID) chứ không dùng tên gốc: tên gốc có thể
 * chứa {@code ../} hoặc ký tự lạ, dẫn tới ghi đè ra ngoài thư mục đích.</p>
 */
@Service
public class LuuTruTepService {

    private static final Logger log = LoggerFactory.getLogger(LuuTruTepService.class);

    /** Dung lượng tối đa cho một ảnh, khớp cấu hình multipart. */
    public static final long KICH_THUOC_TOI_DA = 5L * 1024 * 1024;

    /** Cạnh tối đa của một ảnh, chặn ảnh khổng lồ làm cạn bộ nhớ khi giải mã. */
    private static final int CANH_TOI_DA = 12_000;

    /** Tổng số điểm ảnh tối đa (khoảng 100 megapixel). */
    private static final long DIEM_TOI_DA = 100_000_000L;

    /** Đuôi tệp được chấp nhận (không nhận SVG vì có thể chứa mã kịch bản). */
    private static final Set<String> DUOI_CHO_PHEP = Set.of("jpg", "jpeg", "png", "webp", "gif");

    /** Kiểu nội dung tương ứng, dùng cho thẻ img và kiểm tra của trình duyệt. */
    private static final Set<String> KIEU_CHO_PHEP =
            Set.of("image/jpeg", "image/png", "image/webp", "image/gif");

    private final Path thuMucGoc;

    public LuuTruTepService(@Value("${olongtra.upload-dir:uploads}") String thuMucTaiLen) {
        this.thuMucGoc = Paths.get(thuMucTaiLen).toAbsolutePath().normalize();
    }

    /** Loại ảnh, quyết định thư mục con và tiền tố đường dẫn công khai. */
    public enum LoaiAnh {
        SAN_PHAM("products"),
        BAI_VIET("blog"),
        NGUOI_DUNG("avatars"),
        THUONG_HIEU("brands"),
        GIAO_DIEN("giao-dien");

        private final String thuMuc;

        LoaiAnh(String thuMuc) {
            this.thuMuc = thuMuc;
        }

        public String getThuMuc() {
            return thuMuc;
        }
    }

    /**
     * Ghi một tệp ảnh xuống đĩa.
     *
     * @return đường dẫn công khai dạng {@code /uploads/products/<uuid>.jpg}
     * @throws IllegalArgumentException khi tệp rỗng, quá lớn, sai định dạng
     * @throws RuntimeException         khi không ghi được xuống đĩa
     */
    public String luu(MultipartFile tep, LoaiAnh loai) {
        if (tep == null || tep.isEmpty()) {
            throw new IllegalArgumentException("Chưa chọn tệp ảnh nào");
        }
        if (tep.getSize() > KICH_THUOC_TOI_DA) {
            throw new IllegalArgumentException("Ảnh vượt quá 5 MB");
        }
        String duoi = duoiTep(tep.getOriginalFilename());
        if (!DUOI_CHO_PHEP.contains(duoi)) {
            throw new IllegalArgumentException("Chỉ nhận ảnh JPG, PNG, WEBP hoặc GIF");
        }
        String kieu = tep.getContentType() == null ? "" : tep.getContentType().toLowerCase(Locale.ROOT);
        if (!KIEU_CHO_PHEP.contains(kieu)) {
            throw new IllegalArgumentException("Định dạng ảnh không hợp lệ");
        }
        byte[] dau = docDauTep(tep);
        if (!dungChuKy(dau, duoi)) {
            throw new IllegalArgumentException("Nội dung tệp không phải ảnh " + duoi.toUpperCase(Locale.ROOT));
        }
        kiemTraGiaiMaDuoc(tep, duoi);

        String tenMoi = UUID.randomUUID().toString().replace("-", "") + "." + duoi;
        Path thuMuc = thuMucGoc.resolve(loai.getThuMuc()).normalize();
        // Chốt chặn cuối: thư mục đích phải nằm trong gốc, kể cả khi cấu hình sai.
        if (!thuMuc.startsWith(thuMucGoc)) {
            throw new IllegalStateException("Thư mục lưu ảnh không hợp lệ");
        }
        try {
            Files.createDirectories(thuMuc);
            Path dich = thuMuc.resolve(tenMoi);
            try (InputStream vao = tep.getInputStream()) {
                Files.copy(vao, dich, StandardCopyOption.REPLACE_EXISTING);
            }
        } catch (IOException e) {
            log.error("Không ghi được ảnh tải lên", e);
            throw new IllegalStateException("Không lưu được ảnh, vui lòng thử lại");
        }
        return "/uploads/" + loai.getThuMuc() + "/" + tenMoi;
    }

    /**
     * Xoá tệp đã lưu. Bỏ qua im lặng nếu tệp không còn — ảnh trong CSDL có thể
     * trỏ tới bộ ảnh minh hoạ đóng gói sẵn trong classpath, không xoá được.
     */
    public void xoa(String duongDan) {
        if (duongDan == null || !duongDan.startsWith("/uploads/")) {
            return;
        }
        String tuongDoi = duongDan.substring("/uploads/".length());
        Path tep = thuMucGoc.resolve(tuongDoi).normalize();
        if (!tep.startsWith(thuMucGoc)) {
            log.warn("Bỏ qua yêu cầu xoá ngoài thư mục tải lên: {}", duongDan);
            return;
        }
        try {
            Files.deleteIfExists(tep);
        } catch (IOException e) {
            log.warn("Không xoá được tệp {}: {}", tep, e.getMessage());
        }
    }

    // ------------------------------------------------------- kiểm tra nội dung

    /**
     * Chữ ký chỉ là vài byte đầu nên một tệp văn bản gắn đúng ba byte
     * {@code FF D8 FF} vẫn lọt qua. Bước này nhờ {@code ImageIO} mở tệp đúng
     * như một ảnh thật: tệp hỏng hay tệp giả sẽ không có đầu đọc nào, và kích
     * thước khai báo trong phần đầu ảnh bị chặn để tránh ảnh "bom" giải mã.
     */
    private static void kiemTraGiaiMaDuoc(MultipartFile tep, String duoi) {
        String dinhDang = duoi.equals("jpg") ? "jpeg" : duoi;
        try (InputStream vao = tep.getInputStream();
             ImageInputStream dong = ImageIO.createImageInputStream(vao)) {
            if (dong == null) {
                throw new IllegalArgumentException("Nội dung tệp không phải ảnh " + duoi.toUpperCase(Locale.ROOT));
            }
            Iterator<ImageReader> dsDauDoc = ImageIO.getImageReadersByFormatName(dinhDang);
            if (!dsDauDoc.hasNext()) {
                return; // máy ảo không hỗ trợ định dạng này thì bỏ qua, không chặn oan
            }
            ImageReader dauDoc = dsDauDoc.next();
            try {
                dauDoc.setInput(dong);
                int rong = dauDoc.getWidth(0);
                int cao = dauDoc.getHeight(0);
                if (rong <= 0 || cao <= 0) {
                    throw new IllegalArgumentException("Không đọc được kích thước ảnh");
                }
                if (rong > CANH_TOI_DA || cao > CANH_TOI_DA || (long) rong * cao > DIEM_TOI_DA) {
                    throw new IllegalArgumentException(
                            "Ảnh quá lớn: mỗi cạnh tối đa " + CANH_TOI_DA + " điểm ảnh");
                }
            } finally {
                dauDoc.dispose();
            }
        } catch (IOException e) {
            throw new IllegalArgumentException("Nội dung tệp không phải ảnh " + duoi.toUpperCase(Locale.ROOT));
        }
    }

    private static String duoiTep(String ten) {
        if (ten == null) {
            return "";
        }
        int cham = ten.lastIndexOf('.');
        return cham < 0 ? "" : ten.substring(cham + 1).toLowerCase(Locale.ROOT);
    }

    private static byte[] docDauTep(MultipartFile tep) {
        try (InputStream vao = tep.getInputStream()) {
            return vao.readNBytes(12);
        } catch (IOException e) {
            throw new IllegalArgumentException("Không đọc được tệp tải lên");
        }
    }

    /** So chuỗi byte mở đầu với chữ ký của từng định dạng ảnh. */
    private static boolean dungChuKy(byte[] b, String duoi) {
        if (b.length < 4) {
            return false;
        }
        return switch (duoi) {
            case "jpg", "jpeg" -> (b[0] & 0xFF) == 0xFF && (b[1] & 0xFF) == 0xD8 && (b[2] & 0xFF) == 0xFF;
            case "png" -> (b[0] & 0xFF) == 0x89 && b[1] == 'P' && b[2] == 'N' && b[3] == 'G';
            case "gif" -> b[0] == 'G' && b[1] == 'I' && b[2] == 'F' && b[3] == '8';
            case "webp" -> b.length >= 12
                    && b[0] == 'R' && b[1] == 'I' && b[2] == 'F' && b[3] == 'F'
                    && b[8] == 'W' && b[9] == 'E' && b[10] == 'B' && b[11] == 'P';
            default -> false;
        };
    }
}
