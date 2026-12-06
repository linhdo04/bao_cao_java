package vn.olongtra.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.util.matcher.AntPathRequestMatcher;
import vn.olongtra.service.NguoiDungDetailsService;

/**
 * Cấu hình bảo mật: xác thực bằng email/mật khẩu, phân quyền theo ba vai trò.
 *
 * <p>Quy ước đường dẫn:</p>
 * <ul>
 *   <li>{@code /quan-tri/**} – chỉ vai trò ADMIN và NHANVIEN</li>
 *   <li>{@code /tai-khoan/**}, {@code /gio-hang/**}, {@code /thanh-toan/**} –
 *       người dùng đã đăng nhập</li>
 *   <li>phần còn lại – công khai</li>
 * </ul>
 */
@Configuration
@EnableWebSecurity
public class SecurityConfig {

    private final NguoiDungDetailsService nguoiDungDetailsService;

    public SecurityConfig(NguoiDungDetailsService nguoiDungDetailsService) {
        this.nguoiDungDetailsService = nguoiDungDetailsService;
    }

    /** Băm mật khẩu bằng BCrypt với hệ số 10, đúng như dữ liệu mẫu đã lưu. */
    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder(10);
    }

    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/quan-tri/**").hasAnyRole("ADMIN", "NHANVIEN")
                .requestMatchers("/tai-khoan/**").authenticated()
                .requestMatchers("/thanh-toan/**", "/danh-gia/**").authenticated()
                .requestMatchers("/", "/san-pham/**", "/gioi-thieu", "/bai-viet/**",
                                 "/lien-he", "/tra-cuu-don", "/dang-nhap", "/dang-nhap-thanh-cong",
                                 "/dang-ky",
                                 "/gio-hang/**", "/css/**", "/js/**", "/images/**",
                                 "/uploads/**", "/error").permitAll()
                .anyRequest().permitAll())
            .formLogin(form -> form
                .loginPage("/dang-nhap")
                .loginProcessingUrl("/dang-nhap")
                .usernameParameter("email")
                .passwordParameter("matKhau")
                .defaultSuccessUrl("/dang-nhap-thanh-cong", true)
                .failureUrl("/dang-nhap?loi=true")
                .permitAll())
            .logout(logout -> logout
                .logoutRequestMatcher(new AntPathRequestMatcher("/dang-xuat"))
                .logoutSuccessUrl("/dang-nhap?dang-xuat=true")
                .invalidateHttpSession(true)
                .deleteCookies("JSESSIONID"))
            .userDetailsService(nguoiDungDetailsService);
        return http.build();
    }
}
