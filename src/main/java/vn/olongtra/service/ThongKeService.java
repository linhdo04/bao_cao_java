package vn.olongtra.service;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import vn.olongtra.entity.BienTheSanPham;
import vn.olongtra.entity.ChiTietDonHang;
import vn.olongtra.entity.DanhGia;
import vn.olongtra.entity.DonHang;
import vn.olongtra.entity.LienHe;
import vn.olongtra.entity.NguoiDung;
import vn.olongtra.entity.SanPham;
import vn.olongtra.entity.TrangThaiDanhGia;
import vn.olongtra.entity.TrangThaiDonHang;
import vn.olongtra.entity.TrangThaiLienHe;
import vn.olongtra.entity.TrangThaiSanPham;
import vn.olongtra.repository.BienTheSanPhamRepository;
import vn.olongtra.repository.ChiTietDonHangRepository;
import vn.olongtra.repository.DanhGiaRepository;
import vn.olongtra.repository.DonHangRepository;
import vn.olongtra.repository.LienHeRepository;
import vn.olongtra.repository.NguoiDungRepository;
import vn.olongtra.repository.SanPhamRepository;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Nghiệp vụ báo cáo thống kê cho trang quản trị.
 *
 * <p>Các con số ở đây đều đọc trực tiếp từ CSDL bằng truy vấn tổng hợp
 * (COUNT, SUM, GROUP BY) chứ không nạp toàn bộ bản ghi về bộ nhớ rồi đếm — nhờ
 * vậy trang tổng quan vẫn nhanh khi dữ liệu tăng.</p>
 */
@Service
public class ThongKeService {

    private static final List<TrangThaiDonHang> DON_HUY =
            List.of(TrangThaiDonHang.DA_HUY, TrangThaiDonHang.HOAN_TRA);

    private final DonHangRepository donHangRepository;
    private final ChiTietDonHangRepository chiTietDonHangRepository;
    private final SanPhamRepository sanPhamRepository;
    private final BienTheSanPhamRepository bienTheRepository;
    private final NguoiDungRepository nguoiDungRepository;
    private final DanhGiaRepository danhGiaRepository;
    private final LienHeRepository lienHeRepository;

    public ThongKeService(DonHangRepository donHangRepository,
                          ChiTietDonHangRepository chiTietDonHangRepository,
                          SanPhamRepository sanPhamRepository,
                          BienTheSanPhamRepository bienTheRepository,
                          NguoiDungRepository nguoiDungRepository,
                          DanhGiaRepository danhGiaRepository,
                          LienHeRepository lienHeRepository) {
        this.donHangRepository = donHangRepository;
        this.chiTietDonHangRepository = chiTietDonHangRepository;
        this.sanPhamRepository = sanPhamRepository;
        this.bienTheRepository = bienTheRepository;
        this.nguoiDungRepository = nguoiDungRepository;
        this.danhGiaRepository = danhGiaRepository;
        this.lienHeRepository = lienHeRepository;
    }

    /** Các chỉ số hiển thị trên bảng điều khiển. */
    @Transactional(readOnly = true)
    public Map<String, Object> tongQuan() {
        LocalDateTime dauNgay = LocalDate.now().atStartOfDay();
        LocalDateTime cuoiNgay = LocalDate.now().atTime(LocalTime.MAX);
        LocalDateTime dauThang = LocalDate.now().withDayOfMonth(1).atStartOfDay();

        Map<String, Object> m = new LinkedHashMap<>();
        m.put("donHomNay", donHangRepository.demDonTrongKy(dauNgay, cuoiNgay, DON_HUY));
        m.put("doanhThuHomNay",
                donHangRepository.tongDoanhThu(dauNgay, cuoiNgay, TrangThaiDonHang.DA_GIAO));
        m.put("doanhThuThang",
                donHangRepository.tongDoanhThu(dauThang, cuoiNgay, TrangThaiDonHang.DA_GIAO));
        m.put("doanhThuTong",
                donHangRepository.tongDoanhThuToanKy(TrangThaiDonHang.DA_GIAO));
        m.put("choXacNhan",
                donHangRepository.countByTrangThai(TrangThaiDonHang.CHO_XAC_NHAN));
        m.put("dangGiao", donHangRepository.countByTrangThai(TrangThaiDonHang.DANG_GIAO));
        m.put("daGiao", donHangRepository.countByTrangThai(TrangThaiDonHang.DA_GIAO));
        m.put("daHuy", donHangRepository.countByTrangThai(TrangThaiDonHang.DA_HUY));
        m.put("tongSanPham", sanPhamRepository.countByTrangThai(TrangThaiSanPham.DANG_BAN));
        m.put("tongNguoiDung", nguoiDungRepository.count());
        m.put("danhGiaChoDuyet",
                danhGiaRepository.countByTrangThai(TrangThaiDanhGia.CHO_DUYET));
        m.put("lienHeMoi", lienHeRepository.findByTrangThaiOrderByNgayGuiDesc(
                TrangThaiLienHe.MOI, PageRequest.of(0, 1)).getTotalElements());
        return m;
    }

    /** Doanh thu theo từng tháng, dùng để vẽ biểu đồ cột ở trang quản trị. */
    @Transactional(readOnly = true)
    public List<Map<String, Object>> doanhThuTheoThang() {
        List<Map<String, Object>> ds = new ArrayList<>();
        for (Object[] dong : donHangRepository.doanhThuTheoThang(TrangThaiDonHang.DA_GIAO)) {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("nam", ((Number) dong[0]).intValue());
            m.put("thang", ((Number) dong[1]).intValue());
            m.put("soDon", ((Number) dong[2]).longValue());
            m.put("doanhThu", (BigDecimal) dong[3]);
            ds.add(m);
        }
        return ds;
    }

    /** Top sản phẩm bán chạy, kèm tỉ trọng doanh thu. */
    @Transactional(readOnly = true)
    public List<Map<String, Object>> sanPhamBanChay() {
        List<Map<String, Object>> ds = new ArrayList<>();
        for (Object[] dong : chiTietDonHangRepository.sanPhamBanChay(TrangThaiDonHang.DA_GIAO)) {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("maSanPham", dong[0]);
            m.put("tenSanPham", dong[1]);
            m.put("soLuong", ((Number) dong[2]).longValue());
            m.put("doanhThu", (BigDecimal) dong[3]);
            ds.add(m);
        }
        return ds;
    }

    /** Doanh thu theo danh mục — cho biểu đồ tròn. */
    @Transactional(readOnly = true)
    public List<Map<String, Object>> doanhThuTheoDanhMuc() {
        List<Map<String, Object>> ds = new ArrayList<>();
        for (Object[] dong : chiTietDonHangRepository.doanhThuTheoDanhMuc(TrangThaiDonHang.DA_GIAO)) {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("tenDanhMuc", dong[0]);
            m.put("soLuong", ((Number) dong[1]).longValue());
            m.put("doanhThu", (BigDecimal) dong[2]);
            ds.add(m);
        }
        return ds;
    }

    /** Biến thể sắp hết hàng, cần nhập thêm. */
    @Transactional(readOnly = true)
    public List<BienTheSanPham> canhBaoTonKho() {
        return bienTheRepository.canhBaoSapHetHang();
    }

    /** Đơn mới nhất đổ về bảng điều khiển. */
    @Transactional(readOnly = true)
    public List<DonHang> donMoiNhat(int soLuong) {
        return donHangRepository.findAllByOrderByNgayDatDesc(PageRequest.of(0, soLuong))
                .getContent();
    }

    @Transactional(readOnly = true)
    public Page<DonHang> donTheoTrangThai(TrangThaiDonHang tt, int trang, int kichThuoc) {
        return donHangRepository.findByTrangThaiOrderByNgayDatAsc(
                tt, PageRequest.of(Math.max(trang, 0), kichThuoc));
    }

    @Transactional(readOnly = true)
    public List<DanhGia> danhGiaChoDuyet() {
        return danhGiaRepository.findByTrangThaiOrderByNgayTaoDesc(
                TrangThaiDanhGia.CHO_DUYET, PageRequest.of(0, 30)).getContent();
    }

    @Transactional(readOnly = true)
    public Page<LienHe> lienHeMoi(int trang) {
        return lienHeRepository.findAllByOrderByNgayGuiDesc(PageRequest.of(Math.max(trang, 0), 20));
    }

    @Transactional(readOnly = true)
    public Page<NguoiDung> danhSachNguoiDung(String tuKhoa, int trang) {
        PageRequest pr = PageRequest.of(Math.max(trang, 0), 20);
        if (tuKhoa == null || tuKhoa.isBlank()) {
            return nguoiDungRepository.findAllByOrderByIdDesc(pr);
        }
        return nguoiDungRepository.findByHoTenContainingIgnoreCaseOrderByIdDesc(tuKhoa.trim(), pr);
    }

    /** Chi tiết một dòng bán chạy: tên sản phẩm + số lượng, dùng cho ô "bán chạy nhất". */
    public Map<String, Object> sanPhamDanDau() {
        List<Map<String, Object>> ds = sanPhamBanChay();
        return ds.isEmpty() ? Map.of() : ds.get(0);
    }

    /** Tổng số dòng chi tiết đơn đã bán — chỉ số phụ để đối chiếu. */
    @Transactional(readOnly = true)
    public long tongSoLuongDaBan() {
        return chiTietDonHangRepository.sanPhamBanChay(TrangThaiDonHang.DA_GIAO).stream()
                .mapToLong(d -> ((Number) d[2]).longValue()).sum();
    }

    /** Đếm số đơn theo từng trạng thái để hiển thị thanh tiến trình xử lý. */
    @Transactional(readOnly = true)
    public Map<String, Long> soDonTheoTrangThai() {
        Map<String, Long> m = new LinkedHashMap<>();
        for (TrangThaiDonHang tt : TrangThaiDonHang.values()) {
            m.put(tt.name(), donHangRepository.countByTrangThai(tt));
        }
        return m;
    }

    /** Tồn kho của một sản phẩm, gộp từ mọi biến thể. */
    @Transactional(readOnly = true)
    public int tonKhoSanPham(Long sanPhamId) {
        return bienTheRepository.findBySanPhamId(sanPhamId).stream()
                .mapToInt(bt -> bt.getSoLuongTon() == null ? 0 : bt.getSoLuongTon()).sum();
    }
}
