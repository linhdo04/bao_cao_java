package vn.olongtra.service;

import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.userdetails.User;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.TrangThaiNguoiDung;
import vn.olongtra.repository.NguoiDungRepository;

import java.util.List;

/**
 * Nạp thông tin người dùng cho Spring Security.
 *
 * <p>Tài khoản bị khoá hoặc chưa xác thực email đều bị từ chối đăng nhập bằng
 * cách ném {@link UsernameNotFoundException} với thông điệp tương ứng, tránh
 * để lộ việc email có tồn tại hay không.</p>
 */
@Service
public class NguoiDungDetailsService implements UserDetailsService {

    private final NguoiDungRepository nguoiDungRepository;

    public NguoiDungDetailsService(NguoiDungRepository nguoiDungRepository) {
        this.nguoiDungRepository = nguoiDungRepository;
    }

    @Override
    @Transactional(readOnly = true)
    public UserDetails loadUserByUsername(String email) throws UsernameNotFoundException {
        NguoiDung nd = nguoiDungRepository.findByEmail(email)
                .orElseThrow(() -> new UsernameNotFoundException("Không tìm thấy tài khoản"));

        if (nd.getTrangThai() == TrangThaiNguoiDung.BI_KHOA) {
            throw new UsernameNotFoundException("Tài khoản đã bị khoá");
        }
        if (nd.getTrangThai() == TrangThaiNguoiDung.CHO_XAC_THUC) {
            throw new UsernameNotFoundException("Tài khoản chưa được xác thực");
        }

        String vaiTro = nd.getVaiTro() == null ? "KHACHHANG" : nd.getVaiTro().getMaVaiTro();

        return User.withUsername(nd.getEmail())
                .password(nd.getMatKhau())
                .authorities(List.of(new SimpleGrantedAuthority("ROLE_" + vaiTro)))
                .accountExpired(false)
                .accountLocked(false)
                .credentialsExpired(false)
                .disabled(false)
                .build();
    }

    /** Tiện ích cho controller: lấy entity theo email đang đăng nhập. */
    @Transactional(readOnly = true)
    public NguoiDung theoEmail(String email) {
        return nguoiDungRepository.findByEmail(email)
                .orElseThrow(() -> new UsernameNotFoundException("Không tìm thấy tài khoản"));
    }
}
