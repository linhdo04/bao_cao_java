package vn.olongtra.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Configuration;
import org.springframework.lang.NonNull;
import org.springframework.web.servlet.config.annotation.ResourceHandlerRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

import java.nio.file.Path;
import java.nio.file.Paths;

/**
 * Cấu hình tài nguyên tĩnh.
 *
 * <p>CSDL lưu đường dẫn ảnh theo dạng {@code /uploads/products/ol-001-1.jpg} —
 * đúng quy ước của một website thật, nơi ảnh do người quản trị tải lên nằm
 * ngoài thư mục mã nguồn. Khi triển khai thật thì thư mục này là nơi lưu tệp
 * tải lên; trong bộ mã kèm theo, ảnh minh hoạ được đóng gói sẵn trong
 * {@code classpath:/static/images/} nên cần ánh xạ thêm để đường dẫn trong CSDL
 * vẫn mở được.</p>
 */
@Configuration
public class WebConfig implements WebMvcConfigurer {

    @Value("${olongtra.upload-dir:uploads}")
    private String thuMucTaiLen;

    @Override
    public void addResourceHandlers(@NonNull ResourceHandlerRegistry registry) {
        Path thuMuc = Paths.get(thuMucTaiLen).toAbsolutePath().normalize();

        // Một handler, hai vị trí: thư mục tải lên thật được ưu tiên, nếu không
        // thấy thì rơi về ảnh minh hoạ đóng gói sẵn trong classpath.
        registry.addResourceHandler("/uploads/**")
                .addResourceLocations("file:" + thuMuc + "/",
                                      "classpath:/static/images/");

        registry.addResourceHandler("/images/**")
                .addResourceLocations("classpath:/static/images/");
    }
}
