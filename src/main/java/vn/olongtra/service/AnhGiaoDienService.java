package vn.olongtra.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.AnhGiaoDien;
import vn.olongtra.entity.NhomAnhGiaoDien;
import vn.olongtra.repository.AnhGiaoDienRepository;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;

/**
 * Tra ảnh giao diện theo mã vị trí, tự lùi về ảnh mặc định khi chưa có ai tải lên.
 *
 * <p>Mỗi lượt hiển thị trang cần tới vài vị trí ảnh, nên toàn bộ bảng được nạp
 * một lần bằng {@link #bangAnh()} rồi tra trong {@link Map} thay vì hỏi cơ sở
 * dữ liệu nhiều lượt.</p>
 */
@Service
public class AnhGiaoDienService {

    /**
     * Danh sách vị trí ảnh khai báo trong mã nguồn, kèm ảnh mặc định đóng gói
     * sẵn trong classpath. Giữ đúng đường dẫn cũ để dữ liệu mẫu và tài liệu đã
     * chụp không phải sửa theo.
     */
    private static final Map<String, ViTriMacDinh> MAC_DINH = new LinkedHashMap<>();

    static {
        datMacDinh("trang-chu-hero", NhomAnhGiaoDien.TRANG_CHU,
                "Ảnh bìa trang chủ",
                "/uploads/products/ol-005-1.jpg",
                "Trà Ô Long Thượng Hạng",
                "Ảnh dọc 4:5, tối thiểu 900×1125, nền sáng để chữ trắng đè lên đọc rõ");
        datMacDinh("gioi-thieu-su-menh", NhomAnhGiaoDien.GIOI_THIEU,
                "Ảnh khối sứ mệnh (trang giới thiệu)",
                "/images/products/ol-005-1.jpg",
                "Hộp trà Olong Thượng Hạng",
                "Ảnh ngang 4:3, tối thiểu 1200×900");
        datMacDinh("lien-he-ban-do", NhomAnhGiaoDien.LIEN_HE,
                "Bản đồ showroom (trang liên hệ)",
                "/images/misc/ban-do.png",
                "Bản đồ minh hoạ vị trí showroom Trà Olong tại 128 Hoàng Diệu, Ba Đình, Hà Nội",
                "Ảnh ngang 16:9, tối thiểu 1200×675");
        datMacDinh("dang-nhap", NhomAnhGiaoDien.XAC_THUC,
                "Ảnh cột trái trang đăng nhập",
                "/uploads/blog/dang-nhap.jpg",
                "Trà Olong",
                "Ảnh dọc, tối thiểu 800×1000");
        datMacDinh("dang-ky", NhomAnhGiaoDien.XAC_THUC,
                "Ảnh cột trái trang đăng ký",
                "/uploads/blog/dang-ky.jpg",
                "Trà Olong",
                "Ảnh dọc, tối thiểu 800×1000");
    }

    private static void datMacDinh(String maViTri, NhomAnhGiaoDien nhom, String ten,
                                   String duongDan, String moTa, String ghiChu) {
        MAC_DINH.put(maViTri, new ViTriMacDinh(maViTri, nhom, ten, duongDan, moTa, ghiChu));
    }

    private final AnhGiaoDienRepository anhGiaoDienRepository;

    public AnhGiaoDienService(AnhGiaoDienRepository anhGiaoDienRepository) {
        this.anhGiaoDienRepository = anhGiaoDienRepository;
    }

    /**
     * Toàn bộ vị trí ảnh dưới dạng bảng tra: chỗ nào đã tải ảnh lên thì lấy ảnh
     * đó, chỗ nào chưa thì lấy ảnh mặc định. Vị trí khai báo trong mã nguồn mà
     * chưa có bản ghi vẫn xuất hiện để trang quản trị hiện đủ danh sách.
     */
    public Map<String, AnhHienThi> bangAnh() {
        Map<String, AnhGiaoDien> conLai = new LinkedHashMap<>();
        for (AnhGiaoDien a : anhGiaoDienRepository.findAllByOrderByNhomAscThuTuAsc()) {
            conLai.put(a.getMaViTri(), a);
        }

        Map<String, AnhHienThi> ketQua = new LinkedHashMap<>();
        for (ViTriMacDinh macDinh : MAC_DINH.values()) {
            ketQua.put(macDinh.maViTri(), gop(macDinh, conLai.remove(macDinh.maViTri())));
        }
        // Bản ghi do quản trị viên thêm sau này, không nằm trong danh sách khai báo.
        for (AnhGiaoDien a : conLai.values()) {
            ketQua.put(a.getMaViTri(), new AnhHienThi(
                    a.getId(), a.getMaViTri(), a.getTenViTri(), a.getNhom(),
                    a.isCoAnh() ? a.getDuongDan() : null,
                    moTaCua(a, ""), a.getGhiChu(), a.isCoAnh(), null));
        }
        return ketQua;
    }

    private AnhHienThi gop(ViTriMacDinh macDinh, AnhGiaoDien a) {
        if (a == null) {
            return new AnhHienThi(null, macDinh.maViTri(), macDinh.ten(), macDinh.nhom(),
                    macDinh.duongDan(), macDinh.moTa(), macDinh.ghiChu(), false,
                    macDinh.duongDan());
        }
        boolean coAnh = a.isCoAnh();
        return new AnhHienThi(
                a.getId(),
                a.getMaViTri(),
                a.getTenViTri() == null ? macDinh.ten() : a.getTenViTri(),
                a.getNhom() == null ? macDinh.nhom() : a.getNhom(),
                coAnh ? a.getDuongDan() : macDinh.duongDan(),
                moTaCua(a, macDinh.moTa()),
                a.getGhiChu() == null ? macDinh.ghiChu() : a.getGhiChu(),
                coAnh,
                macDinh.duongDan());
    }

    /** Mô tả ảnh: ưu tiên giá trị người dùng nhập, thiếu thì dùng mặc định. */
    private static String moTaCua(AnhGiaoDien a, String macDinh) {
        return a.getAltText() == null || a.getAltText().isBlank() ? macDinh : a.getAltText();
    }

    /** Ảnh của một vị trí, tra riêng lẻ (dùng cho trang quản trị). */
    public AnhHienThi anh(String maViTri) {
        AnhGiaoDien a = anhGiaoDienRepository.findByMaViTri(maViTri).orElse(null);
        ViTriMacDinh macDinh = MAC_DINH.get(maViTri);
        if (macDinh == null) {
            return a == null
                    ? new AnhHienThi(null, maViTri, maViTri, null, null, "", null, false, null)
                    : new AnhHienThi(a.getId(), a.getMaViTri(), a.getTenViTri(), a.getNhom(),
                            a.getDuongDan(), moTaCua(a, ""), a.getGhiChu(), a.isCoAnh(), null);
        }
        return gop(macDinh, a);
    }

    public List<AnhHienThi> tatCa() {
        return new ArrayList<>(bangAnh().values());
    }

    public List<AnhHienThi> theoNhom(NhomAnhGiaoDien nhom) {
        return bangAnh().values().stream()
                .filter(a -> a.getNhom() == nhom)
                .toList();
    }

    public Optional<AnhGiaoDien> theoMa(String maViTri) {
        return anhGiaoDienRepository.findByMaViTri(maViTri);
    }

    /** Đường dẫn mặc định của một vị trí, hiện ở trang quản trị khi chưa có ảnh. */
    public String macDinhCua(String maViTri) {
        ViTriMacDinh macDinh = MAC_DINH.get(maViTri);
        return macDinh == null ? null : macDinh.duongDan();
    }

    /**
     * Bản ghi của một vị trí, tạo mới nếu cơ sở dữ liệu chưa có — nhờ vậy quản
     * trị viên tải ảnh lên được ngay cả khi bảng vừa được dựng lại từ script mà
     * chưa chạy phần dữ liệu mẫu.
     */
    @Transactional
    public AnhGiaoDien layHoacTao(String maViTri) {
        Optional<AnhGiaoDien> sanCo = anhGiaoDienRepository.findByMaViTri(maViTri);
        if (sanCo.isPresent()) {
            return sanCo.get();
        }
        ViTriMacDinh macDinh = MAC_DINH.get(maViTri);
        AnhGiaoDien moi = new AnhGiaoDien();
        moi.setMaViTri(maViTri);
        moi.setTenViTri(macDinh == null ? maViTri : macDinh.ten());
        moi.setNhom(macDinh == null ? NhomAnhGiaoDien.TRANG_CHU : macDinh.nhom());
        moi.setAltText(macDinh == null ? null : macDinh.moTa());
        moi.setGhiChu(macDinh == null ? null : macDinh.ghiChu());
        long soDong = anhGiaoDienRepository.count();
        moi.setThuTu((int) soDong + 1);
        return anhGiaoDienRepository.save(moi);
    }

    @Transactional
    public AnhGiaoDien luu(AnhGiaoDien anh) {
        return anhGiaoDienRepository.save(anh);
    }

    /** Một dòng khai báo ảnh mặc định trong mã nguồn. */
    private record ViTriMacDinh(String maViTri, NhomAnhGiaoDien nhom, String ten,
                                String duongDan, String moTa, String ghiChu) {
    }

    /**
     * Cặp giá trị template cần: đường dẫn hiển thị và mô tả thay thế.
     *
     * <p>Viết getter kiểu {@code getX()} chứ không dùng accessor của record vì
     * Thymeleaf truy cập thuộc tính qua getter, không qua {@code x()}.</p>
     */
    public static final class AnhHienThi {

        private final Integer id;
        private final String maViTri;
        private final String tenViTri;
        private final NhomAnhGiaoDien nhom;
        /** Đường dẫn thực tế để đổ vào thẻ img, đã tính cả trường hợp mặc định. */
        private final String duongDan;
        private final String altText;
        private final String ghiChu;
        private final boolean coAnh;
        /** Ảnh đóng gói sẵn, hiện ở trang quản trị để đối chiếu khi gỡ ảnh riêng. */
        private final String duongDanMacDinh;

        public AnhHienThi(Integer id, String maViTri, String tenViTri, NhomAnhGiaoDien nhom,
                          String duongDan, String altText, String ghiChu, boolean coAnh,
                          String duongDanMacDinh) {
            this.id = id;
            this.maViTri = maViTri;
            this.tenViTri = tenViTri;
            this.nhom = nhom;
            this.duongDan = duongDan;
            this.altText = altText;
            this.ghiChu = ghiChu;
            this.coAnh = coAnh;
            this.duongDanMacDinh = duongDanMacDinh;
        }

        public Integer getId() {
            return id;
        }

        public String getMaViTri() {
            return maViTri;
        }

        public String getTenViTri() {
            return tenViTri;
        }

        public NhomAnhGiaoDien getNhom() {
            return nhom;
        }

        public String getDuongDan() {
            return duongDan;
        }

        public String getAltText() {
            return altText;
        }

        public String getGhiChu() {
            return ghiChu;
        }

        public boolean isCoAnh() {
            return coAnh;
        }

        public String getDuongDanMacDinh() {
            return duongDanMacDinh;
        }

        /**
         * Khoá tìm kiếm không dấu. Gạch nối trong mã vị trí được đổi thành dấu cách
         * để gõ "ban do" khớp với "lien-he-ban-do", và mọi khoảng trắng được gộp lại.
         * Cụm "anh giao dien" được ghép vào đầu để gõ đúng tên nhóm thì ra đủ cả nhóm.
         */
        public String getKhoaTim() {
            String goc = ("anh giao dien " + maViTri + " " + tenViTri + " "
                    + (nhom == null ? "" : nhom.getMoTa())).toLowerCase(Locale.ROOT);
            return java.text.Normalizer.normalize(goc, java.text.Normalizer.Form.NFD)
                    .replaceAll("\\p{InCombiningDiacriticalMarks}+", "")
                    .replace('-', ' ')
                    .replaceAll("\\s+", " ");
        }
    }
}
