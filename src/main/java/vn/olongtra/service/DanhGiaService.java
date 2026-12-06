package vn.olongtra.service;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.DanhGia;
import vn.olongtra.entity.DonHang;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiDanhGia;
import vn.olongtra.repository.DanhGiaRepository;
import vn.olongtra.repository.DonHangRepository;
import vn.olongtra.repository.NguoiDungRepository;
import vn.olongtra.repository.SanPhamRepository;

/**
 * Nghiệp vụ đánh giá sản phẩm.
 *
 * <p>Đánh giá mới luôn ở trạng thái chờ duyệt; chỉ đánh giá đã duyệt mới được
 * tính vào điểm trung bình hiển thị trên thẻ sản phẩm.</p>
 */
@Service
public class DanhGiaService {

    private final DanhGiaRepository danhGiaRepository;
    private final SanPhamRepository sanPhamRepository;
    private final NguoiDungRepository nguoiDungRepository;
    private final DonHangRepository donHangRepository;

    public DanhGiaService(DanhGiaRepository danhGiaRepository,
                          SanPhamRepository sanPhamRepository,
                          NguoiDungRepository nguoiDungRepository,
                          DonHangRepository donHangRepository) {
        this.danhGiaRepository = danhGiaRepository;
        this.sanPhamRepository = sanPhamRepository;
        this.nguoiDungRepository = nguoiDungRepository;
        this.donHangRepository = donHangRepository;
    }

    @Transactional(readOnly = true)
    public Page<DanhGia> daDuyetCuaSanPham(Long sanPhamId, int trang, int kichThuoc) {
        return danhGiaRepository.findBySanPhamIdAndTrangThaiOrderByNgayTaoDesc(
                sanPhamId, TrangThaiDanhGia.DA_DUYET,
                PageRequest.of(Math.max(trang, 0), kichThuoc));
    }

    @Transactional(readOnly = true)
    public boolean daDanhGia(Long sanPhamId, Long nguoiDungId) {
        return danhGiaRepository.existsBySanPhamIdAndNguoiDungId(sanPhamId, nguoiDungId);
    }

    /**
     * Gửi đánh giá mới.
     *
     * <p>Mỗi khách chỉ được đánh giá một sản phẩm một lần — ràng buộc UNIQUE
     * {@code uq_danh_gia_san_pham_nguoi_dung} ở CSDL là chốt chặn cuối, còn
     * kiểm tra ở đây để trả về thông báo thân thiện thay vì lỗi 1062.</p>
     */
    @Transactional
    public DanhGia guiDanhGia(Long sanPhamId, Long nguoiDungId, int diem,
                              String tieuDe, String noiDung) {
        if (diem < 1 || diem > 5) {
            throw new IllegalArgumentException("Điểm đánh giá phải từ 1 đến 5");
        }
        if (danhGiaRepository.existsBySanPhamIdAndNguoiDungId(sanPhamId, nguoiDungId)) {
            throw new IllegalStateException("Bạn đã đánh giá sản phẩm này rồi");
        }
        SanPham sp = sanPhamRepository.findById(sanPhamId)
                .orElseThrow(() -> new IllegalArgumentException("Sản phẩm không tồn tại"));
        NguoiDung nd = nguoiDungRepository.findById(nguoiDungId)
                .orElseThrow(() -> new IllegalArgumentException("Tài khoản không tồn tại"));

        // Gắn với đơn hàng gần nhất của khách có chứa sản phẩm này, nếu có —
        // nhờ đó giao diện hiển thị được nhãn "đã mua hàng".
        DonHang donHang = null;
        for (DonHang dh : donHangRepository.findByNguoiDungIdOrderByNgayDatDesc(
                nguoiDungId, PageRequest.of(0, 20))) {
            boolean coSanPham = dh.getChiTiet().stream()
                    .anyMatch(ct -> ct.getBienThe() != null
                            && ct.getBienThe().getSanPham().getId().equals(sanPhamId));
            if (coSanPham) {
                donHang = dh;
                break;
            }
        }

        DanhGia dg = new DanhGia();
        dg.setSanPham(sp);
        dg.setNguoiDung(nd);
        dg.setDonHang(donHang);
        dg.setDiem(diem);
        dg.setTieuDe(tieuDe == null || tieuDe.isBlank() ? null : tieuDe.trim());
        dg.setNoiDung(noiDung == null ? "" : noiDung.trim());
        dg.setTrangThai(TrangThaiDanhGia.CHO_DUYET);
        return danhGiaRepository.save(dg);
    }
}
