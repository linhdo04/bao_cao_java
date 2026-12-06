package vn.olongtra.service;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.LienHe;
import vn.olongtra.entity.TrangThaiLienHe;
import vn.olongtra.repository.LienHeRepository;

/**
 * Tiếp nhận thông điệp từ biểu mẫu liên hệ.
 */
@Service
public class LienHeService {

    private final LienHeRepository lienHeRepository;

    public LienHeService(LienHeRepository lienHeRepository) {
        this.lienHeRepository = lienHeRepository;
    }

    @Transactional
    public LienHe tiepNhan(String hoTen, String email, String soDienThoai,
                           String chuDe, String noiDung) {
        LienHe lh = new LienHe();
        lh.setHoTen(hoTen.trim());
        lh.setEmail(email.trim().toLowerCase());
        lh.setSoDienThoai(soDienThoai == null ? null : soDienThoai.trim());
        lh.setChuDe(chuDe.trim());
        lh.setNoiDung(noiDung.trim());
        lh.setTrangThai(TrangThaiLienHe.MOI);
        return lienHeRepository.save(lh);
    }
}
