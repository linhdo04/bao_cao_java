package vn.olongtra.config;

import jakarta.servlet.http.HttpSession;
import org.springframework.security.authentication.AnonymousAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ModelAttribute;
import vn.olongtra.entity.GioHang;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.service.AnhGiaoDienService;
import vn.olongtra.service.DanhMucService;
import vn.olongtra.service.GioHangService;
import vn.olongtra.service.NguoiDungService;

import java.math.BigDecimal;
import java.util.List;
import java.util.Optional;

/**
 * Bổ sung dữ liệu dùng chung cho mọi trang: menu danh mục, thương hiệu ở chân
 * trang và số món trong giỏ hiển thị trên đầu trang.
 *
 * <p>Đặt ở {@code @ControllerAdvice} để mọi controller không phải lặp lại việc
 * nạp menu — đây là chỗ hay bị bỏ sót khi thêm trang mới.</p>
 */
@ControllerAdvice
public class GlobalModelAdvice {

    /** Tên thuộc tính session giữ mã phiên giỏ hàng của khách vãng lai. */
    public static final String SESSION_GIO = "maPhienGio";

    private final DanhMucService danhMucService;
    private final GioHangService gioHangService;
    private final NguoiDungService nguoiDungService;
    private final AnhGiaoDienService anhGiaoDienService;

    public GlobalModelAdvice(DanhMucService danhMucService,
                             GioHangService gioHangService,
                             NguoiDungService nguoiDungService,
                             AnhGiaoDienService anhGiaoDienService) {
        this.danhMucService = danhMucService;
        this.gioHangService = gioHangService;
        this.nguoiDungService = nguoiDungService;
        this.anhGiaoDienService = anhGiaoDienService;
    }

    @ModelAttribute("dsDanhMucMenu")
    public List<?> dsDanhMucMenu() {
        return danhMucService.danhMucGoc();
    }

    @ModelAttribute("dsThuongHieu")
    public List<?> dsThuongHieu() {
        return danhMucService.thuongHieuDangBan();
    }

    @ModelAttribute("soMonTrongGio")
    public int soMonTrongGio(Authentication auth, HttpSession session) {
        Optional<GioHang> gio = gioHienTai(auth, session);
        return gio.map(g -> gioHangService.demSoMon(g.getId())).orElse(0);
    }

    @ModelAttribute("nguoiDungHienTai")
    public NguoiDung nguoiDungHienTai(Authentication auth) {
        if (auth == null || auth instanceof AnonymousAuthenticationToken) {
            return null;
        }
        return nguoiDungService.theoEmail(auth.getName()).orElse(null);
    }

    /** Giỏ hàng của người dùng đã đăng nhập, hoặc của khách theo mã phiên. */
    private Optional<GioHang> gioHienTai(Authentication auth, HttpSession session) {
        if (auth != null && !(auth instanceof AnonymousAuthenticationToken)) {
            Optional<NguoiDung> nd = nguoiDungService.theoEmail(auth.getName());
            if (nd.isPresent()) {
                return gioHangService.theoNguoiDung(nd.get().getId());
            }
        }
        Object maPhien = session == null ? null : session.getAttribute(SESSION_GIO);
        return gioHangService.theoPhien(maPhien == null ? null : String.valueOf(maPhien));
    }

    /** Đổi mã trạng thái đơn (CHO_XAC_NHAN…) sang nhãn tiếng Việt để hiển thị. */
    @ModelAttribute("nhanTrangThaiDon")
    public java.util.function.Function<String, String> nhanTrangThaiDon() {
        return ma -> {
            if (ma == null || ma.isBlank()) return "";
            try {
                return vn.olongtra.entity.TrangThaiDonHang.valueOf(ma).getMoTa();
            } catch (IllegalArgumentException e) {
                return ma;
            }
        };
    }

    /** Năm hiện tại cho dòng bản quyền ở chân trang. */
    @ModelAttribute("namHienTai")
    public int namHienTai() {
        return java.time.LocalDate.now().getYear();
    }

    /**
     * Bảng tra ảnh giao diện theo mã vị trí. Template dùng
     * {@code ${anhGiaoDien['trang-chu-hero'].duongDan}} để lấy đường dẫn và
     * {@code .altText} cho thuộc tính {@code alt}; vị trí chưa được tải ảnh lên
     * tự nhận ảnh mặc định nên không cần xử lý hai nhánh trong template.
     */
    @ModelAttribute("anhGiaoDien")
    public java.util.Map<String, AnhGiaoDienService.AnhHienThi> anhGiaoDien() {
        return anhGiaoDienService.bangAnh();
    }

    /** Định dạng tiền Việt dùng trong biểu mẫu nhập. */
    @ModelAttribute("hamTien")
    public java.util.function.Function<BigDecimal, String> hamTien() {
        return tien -> tien == null ? "0 đ"
                : String.format("%,.0f", tien).replace(',', '.') + " đ";
    }
}
