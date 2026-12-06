package vn.olongtra.util;

import java.text.Normalizer;
import java.util.Locale;
import java.util.function.Predicate;
import java.util.regex.Pattern;

/**
 * Sinh slug từ chuỗi tiếng Việt.
 *
 * <p>Slug dùng làm khoá tra cứu trên đường dẫn ({@code /san-pham/<slug>},
 * {@code /bai-viet/<slug>}) nên phải bỏ dấu, bỏ ký tự đặc biệt và bảo đảm
 * không trùng. Lớp này không phụ thuộc Spring để dùng lại được ở cả tầng
 * nghiệp vụ và công cụ dòng lệnh.</p>
 */
public final class SlugHelper {

    /** Ký tự có dấu không tách được bằng NFD (chữ đ của tiếng Việt). */
    private static final Pattern DAU_DAC_BIET = Pattern.compile("[đĐ]");

    /** Mọi cụm dấu kết hợp còn lại sau khi chuẩn hoá NFD. */
    private static final Pattern DAU_KET_HOP = Pattern.compile("\\p{InCombiningDiacriticalMarks}+");

    /** Ký tự không phải chữ, số hoặc gạch nối. */
    private static final Pattern KHONG_HOP_LE = Pattern.compile("[^a-z0-9]+");

    private static final Pattern GACH_NOI_LIEN = Pattern.compile("-{2,}");

    private static final int DO_DAI_TOI_DA = 100;

    private SlugHelper() {
    }

    /**
     * Bỏ dấu tiếng Việt và chuyển về chữ thường, giữ nguyên khoảng trắng.
     *
     * <p>Dùng cho việc so khớp tìm kiếm không phân biệt dấu.</p>
     */
    public static String boDau(String goc) {
        if (goc == null) {
            return "";
        }
        String tam = DAU_DAC_BIET.matcher(goc).replaceAll("d");
        tam = Normalizer.normalize(tam, Normalizer.Form.NFD);
        tam = DAU_KET_HOP.matcher(tam).replaceAll("");
        return tam.toLowerCase(Locale.ROOT);
    }

    /**
     * Sinh slug cơ bản từ một chuỗi.
     *
     * <p>Ví dụ {@code "Trà Ô Long Thượng Hạng"} → {@code "tra-o-long-thuong-hang"}.</p>
     */
    public static String taoSlug(String goc) {
        String tam = boDau(goc).trim();
        tam = KHONG_HOP_LE.matcher(tam).replaceAll("-");
        tam = GACH_NOI_LIEN.matcher(tam).replaceAll("-");
        tam = tam.replaceAll("^-+|-+$", "");
        if (tam.isEmpty()) {
            tam = "muc";
        }
        if (tam.length() > DO_DAI_TOI_DA) {
            tam = tam.substring(0, DO_DAI_TOI_DA).replaceAll("-+$", "");
        }
        return tam;
    }

    /**
     * Sinh slug không trùng: nếu đã tồn tại thì thêm hậu tố {@code -2}, {@code -3}…
     *
     * @param goc      chuỗi nguồn (thường là tên bản ghi)
     * @param daTonTai hàm kiểm tra một slug đã có trong CSDL hay chưa
     */
    public static String taoSlugDuyNhat(String goc, Predicate<String> daTonTai) {
        String coBan = taoSlug(goc);
        if (!daTonTai.test(coBan)) {
            return coBan;
        }
        for (int i = 2; i < 1000; i++) {
            String thu = coBan + "-" + i;
            if (!daTonTai.test(thu)) {
                return thu;
            }
        }
        // Gần như không xảy ra; thêm hậu tố theo thời gian để không treo vòng lặp.
        return coBan + "-" + System.currentTimeMillis();
    }
}
