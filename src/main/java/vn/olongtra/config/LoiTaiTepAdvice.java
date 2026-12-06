package vn.olongtra.config;

import jakarta.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.multipart.MaxUploadSizeExceededException;
import org.springframework.web.multipart.MultipartException;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

/**
 * Đổi lỗi tải tệp quá lớn thành một thông báo đọc được thay vì trang 413 trắng.
 *
 * <p>Tomcat đọc phần {@code multipart} theo cấu hình
 * {@code spring.servlet.multipart.*} nên lỗi bật ra ngay ở tầng servlet, trước
 * khi Spring kịp chọn controller. Vì vậy khi vào tới đây, yêu cầu đã được
 * chuyển sang {@code /error}; muốn quay lại đúng trang thì phải đọc đường dẫn
 * gốc trong thuộc tính {@code jakarta.servlet.error.request_uri} chứ không phải
 * {@code getRequestURI()} (lúc này đã là {@code /error}).</p>
 */
@ControllerAdvice
public class LoiTaiTepAdvice {

    @ExceptionHandler(MaxUploadSizeExceededException.class)
    public String quaKhoiLuong(HttpServletRequest yeuCau, RedirectAttributes redirect) {
        redirect.addFlashAttribute("loi",
                "Ảnh quá lớn: mỗi ảnh tối đa 5 MB, cả lượt tải lên tối đa 10 MB");
        return "redirect:" + duongQuayLai(yeuCau);
    }

    /** Các lỗi multipart khác (yêu cầu bị ngắt, thiếu boundary…) — vẫn phải có thông báo. */
    @ExceptionHandler(MultipartException.class)
    public String loiDocTep(HttpServletRequest yeuCau, RedirectAttributes redirect) {
        redirect.addFlashAttribute("loi",
                "Không đọc được tệp tải lên, vui lòng thử lại");
        return "redirect:" + duongQuayLai(yeuCau);
    }

    /** Quay về đúng nhóm ảnh đang xem khi lỗi phát sinh trong khu quản trị. */
    private static String duongQuayLai(HttpServletRequest yeuCau) {
        Object goc = yeuCau.getAttribute("jakarta.servlet.error.request_uri");
        String duong = goc != null ? goc.toString() : yeuCau.getRequestURI();
        if (duong == null || !duong.startsWith("/quan-tri/")) {
            return "/";
        }
        if (duong.contains("/hinh-anh/bai-viet/")) {
            return "/quan-tri/hinh-anh?nhom=bai-viet";
        }
        if (duong.contains("/hinh-anh/thuong-hieu/")) {
            return "/quan-tri/hinh-anh?nhom=thuong-hieu";
        }
        if (duong.contains("/hinh-anh/nguoi-dung/")) {
            return "/quan-tri/hinh-anh?nhom=nguoi-dung";
        }
        return "/quan-tri/hinh-anh?nhom=san-pham";
    }
}
