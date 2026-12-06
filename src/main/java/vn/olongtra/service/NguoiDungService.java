package vn.olongtra.service;

import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.DiaChiGiaoHang;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.TrangThaiNguoiDung;
import vn.olongtra.entity.VaiTro;
import vn.olongtra.repository.DiaChiGiaoHangRepository;
import vn.olongtra.repository.NguoiDungRepository;
import vn.olongtra.repository.VaiTroRepository;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

/**
 * Nghiệp vụ tài khoản: đăng ký, cập nhật hồ sơ, sổ địa chỉ.
 */
@Service
public class NguoiDungService {

    private final NguoiDungRepository nguoiDungRepository;
    private final VaiTroRepository vaiTroRepository;
    private final DiaChiGiaoHangRepository diaChiRepository;
    private final PasswordEncoder passwordEncoder;

    public NguoiDungService(NguoiDungRepository nguoiDungRepository,
                            VaiTroRepository vaiTroRepository,
                            DiaChiGiaoHangRepository diaChiRepository,
                            PasswordEncoder passwordEncoder) {
        this.nguoiDungRepository = nguoiDungRepository;
        this.vaiTroRepository = vaiTroRepository;
        this.diaChiRepository = diaChiRepository;
        this.passwordEncoder = passwordEncoder;
    }

    /**
     * Đăng ký tài khoản khách hàng mới.
     *
     * @throws IllegalArgumentException khi email hoặc số điện thoại đã được dùng
     */
    @Transactional
    public NguoiDung dangKy(String hoTen, String email, String soDienThoai,
                            String matKhau, String xacNhanMatKhau) {
        String mail = email.trim().toLowerCase();
        if (nguoiDungRepository.existsByEmail(mail)) {
            throw new IllegalArgumentException("Email này đã được đăng ký");
        }
        if (soDienThoai != null && !soDienThoai.isBlank()
                && nguoiDungRepository.existsBySoDienThoai(soDienThoai.trim())) {
            throw new IllegalArgumentException("Số điện thoại này đã được đăng ký");
        }
        if (matKhau == null || matKhau.length() < 8) {
            throw new IllegalArgumentException("Mật khẩu phải có ít nhất 8 ký tự");
        }
        if (!matKhau.equals(xacNhanMatKhau)) {
            throw new IllegalArgumentException("Mật khẩu xác nhận không khớp");
        }

        VaiTro vaiTroKhach = vaiTroRepository.findByMaVaiTro("KHACHHANG")
                .orElseThrow(() -> new IllegalStateException("Thiếu vai trò KHACHHANG"));

        NguoiDung nd = new NguoiDung();
        nd.setHoTen(hoTen.trim());
        nd.setEmail(mail);
        nd.setSoDienThoai(soDienThoai == null ? null : soDienThoai.trim());
        nd.setMatKhau(passwordEncoder.encode(matKhau));
        nd.setVaiTro(vaiTroKhach);
        nd.setTrangThai(TrangThaiNguoiDung.HOAT_DONG);
        nd.setEmailDaXacThuc(Boolean.TRUE);
        nd.setNgayTao(LocalDateTime.now());
        nd.setNgayCapNhat(LocalDateTime.now());
        return nguoiDungRepository.save(nd);
    }

    @Transactional(readOnly = true)
    public Optional<NguoiDung> theoEmail(String email) {
        return nguoiDungRepository.findByEmail(email);
    }

    @Transactional
    public void ghiNhanDangNhap(Long nguoiDungId) {
        nguoiDungRepository.findById(nguoiDungId).ifPresent(nd ->
                nd.setLanDangNhapCuoi(LocalDateTime.now()));
    }

    /** Cập nhật hồ sơ cá nhân; bỏ trống trường nào thì giữ nguyên trường đó. */
    @Transactional
    public NguoiDung capNhatHoSo(Long id, String hoTen, String soDienThoai,
                                 String anhDaiDien, java.time.LocalDate ngaySinh,
                                 vn.olongtra.entity.GioiTinh gioiTinh) {
        NguoiDung nd = nguoiDungRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));
        if (hoTen != null && !hoTen.isBlank()) {
            nd.setHoTen(hoTen.trim());
        }
        if (soDienThoai != null && !soDienThoai.isBlank()) {
            nd.setSoDienThoai(soDienThoai.trim());
        }
        if (anhDaiDien != null && !anhDaiDien.isBlank()) {
            nd.setAnhDaiDien(anhDaiDien);
        }
        if (ngaySinh != null) {
            nd.setNgaySinh(ngaySinh);
        }
        if (gioiTinh != null) {
            nd.setGioiTinh(gioiTinh);
        }
        nd.setNgayCapNhat(LocalDateTime.now());
        return nguoiDungRepository.save(nd);
    }

    /** Đặt hoặc gỡ ảnh đại diện; truyền {@code null} để gỡ. */
    @Transactional
    public void capNhatAnhDaiDien(Long id, String duongDan) {
        NguoiDung nd = nguoiDungRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));
        nd.setAnhDaiDien(duongDan);
        nd.setNgayCapNhat(LocalDateTime.now());
        nguoiDungRepository.save(nd);
    }

    /** Đổi mật khẩu, kiểm tra mật khẩu cũ trước khi cho phép. */
    @Transactional
    public void doiMatKhau(Long id, String matKhauCu, String matKhauMoi, String xacNhan) {
        NguoiDung nd = nguoiDungRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));
        if (!passwordEncoder.matches(matKhauCu, nd.getMatKhau())) {
            throw new IllegalArgumentException("Mật khẩu hiện tại không đúng");
        }
        if (matKhauMoi == null || matKhauMoi.length() < 8) {
            throw new IllegalArgumentException("Mật khẩu mới phải có ít nhất 8 ký tự");
        }
        if (!matKhauMoi.equals(xacNhan)) {
            throw new IllegalArgumentException("Mật khẩu xác nhận không khớp");
        }
        nd.setMatKhau(passwordEncoder.encode(matKhauMoi));
        nd.setNgayCapNhat(LocalDateTime.now());
        nguoiDungRepository.save(nd);
    }

    // ------------------------------------------------------------ sổ địa chỉ

    @Transactional(readOnly = true)
    public List<DiaChiGiaoHang> soDiaChi(Long nguoiDungId) {
        return diaChiRepository.findByNguoiDungIdOrderByLaMacDinhDescIdDesc(nguoiDungId);
    }

    @Transactional(readOnly = true)
    public Optional<DiaChiGiaoHang> diaChiMacDinh(Long nguoiDungId) {
        return diaChiRepository.findByNguoiDungIdOrderByLaMacDinhDescIdDesc(nguoiDungId)
                .stream().filter(d -> Boolean.TRUE.equals(d.getLaMacDinh())).findFirst();
    }

    @Transactional
    public DiaChiGiaoHang themDiaChi(Long nguoiDungId, String tenNguoiNhan, String soDienThoai,
                                     String tinhThanh, String quanHuyen, String phuongXa,
                                     String diaChiChiTiet, boolean macDinh) {
        NguoiDung nd = nguoiDungRepository.findById(nguoiDungId)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));
        if (macDinh) {
            diaChiRepository.boMacDinhTatCa(nguoiDungId);
        }
        DiaChiGiaoHang dc = new DiaChiGiaoHang();
        dc.setNguoiDung(nd);
        dc.setTenNguoiNhan(tenNguoiNhan.trim());
        dc.setSoDienThoai(soDienThoai.trim());
        dc.setTinhThanh(tinhThanh.trim());
        dc.setQuanHuyen(quanHuyen.trim());
        dc.setPhuongXa(phuongXa.trim());
        dc.setDiaChiChiTiet(diaChiChiTiet.trim());
        dc.setLaMacDinh(macDinh);
        return diaChiRepository.save(dc);
    }

    @Transactional
    public void xoaDiaChi(Long nguoiDungId, Long diaChiId) {
        diaChiRepository.findByIdAndNguoiDungId(diaChiId, nguoiDungId)
                .ifPresent(diaChiRepository::delete);
    }

    /**
     * Quản trị viên tạo tài khoản mới và chọn vai trò trực tiếp.
     *
     * <p>Khác {@link #dangKy} ở chỗ vai trò do người tạo chọn (quản trị viên,
     * nhân viên hoặc khách hàng) và tài khoản được coi là đã xác thực email.</p>
     *
     * @throws IllegalArgumentException khi email/số điện thoại trùng hoặc mật khẩu quá ngắn
     */
    @Transactional
    public NguoiDung taoNguoiDung(String hoTen, String email, String soDienThoai, String matKhau,
                                  String maVaiTro, TrangThaiNguoiDung trangThai) {
        if (hoTen == null || hoTen.isBlank()) {
            throw new IllegalArgumentException("Chưa nhập họ tên");
        }
        if (email == null || email.isBlank() || !email.contains("@")) {
            throw new IllegalArgumentException("Email không hợp lệ");
        }
        String mail = email.trim().toLowerCase();
        if (nguoiDungRepository.existsByEmail(mail)) {
            throw new IllegalArgumentException("Email này đã được đăng ký");
        }
        String sdt = soDienThoai == null || soDienThoai.isBlank() ? null : soDienThoai.trim();
        if (sdt != null && nguoiDungRepository.existsBySoDienThoai(sdt)) {
            throw new IllegalArgumentException("Số điện thoại này đã được đăng ký");
        }
        if (matKhau == null || matKhau.length() < 8) {
            throw new IllegalArgumentException("Mật khẩu phải có ít nhất 8 ký tự");
        }

        VaiTro vaiTro = vaiTroRepository.findByMaVaiTro(
                        maVaiTro == null || maVaiTro.isBlank() ? "KHACHHANG" : maVaiTro.trim())
                .orElseThrow(() -> new IllegalArgumentException("Vai trò không tồn tại"));

        NguoiDung nd = new NguoiDung();
        nd.setHoTen(hoTen.trim());
        nd.setEmail(mail);
        nd.setSoDienThoai(sdt);
        nd.setMatKhau(passwordEncoder.encode(matKhau));
        nd.setVaiTro(vaiTro);
        nd.setTrangThai(trangThai == null ? TrangThaiNguoiDung.HOAT_DONG : trangThai);
        nd.setEmailDaXacThuc(Boolean.TRUE);
        nd.setNgayTao(LocalDateTime.now());
        nd.setNgayCapNhat(LocalDateTime.now());
        return nguoiDungRepository.save(nd);
    }

    /** Đổi vai trò và trạng thái tài khoản từ khu quản trị. */
    @Transactional
    public void capNhatVaiTroVaTrangThai(Long id, String maVaiTro, TrangThaiNguoiDung trangThai) {
        NguoiDung nd = nguoiDungRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));
        if (maVaiTro != null && !maVaiTro.isBlank()) {
            VaiTro vaiTro = vaiTroRepository.findByMaVaiTro(maVaiTro.trim())
                    .orElseThrow(() -> new IllegalArgumentException("Vai trò không tồn tại"));
            nd.setVaiTro(vaiTro);
        }
        if (trangThai != null) {
            nd.setTrangThai(trangThai);
        }
        nd.setNgayCapNhat(LocalDateTime.now());
        nguoiDungRepository.save(nd);
    }

    /** Đặt lại mật khẩu của một tài khoản, không cần mật khẩu cũ. */
    @Transactional
    public void datLaiMatKhau(Long id, String matKhauMoi) {
        if (matKhauMoi == null || matKhauMoi.length() < 8) {
            throw new IllegalArgumentException("Mật khẩu phải có ít nhất 8 ký tự");
        }
        NguoiDung nd = nguoiDungRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));
        nd.setMatKhau(passwordEncoder.encode(matKhauMoi));
        nd.setNgayCapNhat(LocalDateTime.now());
        nguoiDungRepository.save(nd);
    }
}
