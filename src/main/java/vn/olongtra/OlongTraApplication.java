package vn.olongtra;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/**
 * Điểm khởi động ứng dụng website Trà Olong.
 *
 * <p>Ứng dụng chạy ở cổng 8080, kết nối tới CSDL {@code tra_olong_db} trên
 * MySQL 8. Cấu hình chi tiết nằm trong {@code application.properties}.</p>
 */
@SpringBootApplication
public class OlongTraApplication {

    public static void main(String[] args) {
        SpringApplication.run(OlongTraApplication.class, args);
    }
}
