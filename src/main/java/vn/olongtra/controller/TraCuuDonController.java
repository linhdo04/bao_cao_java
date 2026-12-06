package vn.olongtra.controller;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import vn.olongtra.entity.DonHang;
import vn.olongtra.service.DonHangService;

import java.util.List;
import java.util.Optional;

/**
 * Tra cứu đơn hàng bằng mã đơn, không cần đăng nhập.
 */
@Controller
public class TraCuuDonController {

    private final DonHangService donHangService;

    public TraCuuDonController(DonHangService donHangService) {
        this.donHangService = donHangService;
    }

    @GetMapping("/tra-cuu-don")
    public String traCuu(@RequestParam(value = "ma", required = false) String ma, Model model) {
        model.addAttribute("maTrang", "tra-cuu");
        if (ma == null || ma.isBlank()) {
            return "tra-cuu-don";
        }
        String maChuan = ma.trim().toUpperCase();
        Optional<DonHang> tim = donHangService.traCuuTheoMa(maChuan);
        if (tim.isEmpty()) {
            model.addAttribute("loi", "Không tìm thấy đơn hàng mang mã " + maChuan);
            return "tra-cuu-don";
        }
        DonHang dh = tim.get();
        List<vn.olongtra.entity.ChiTietDonHang> dong = donHangService.dongCuaDon(dh.getId());
        model.addAttribute("ma", maChuan);
        model.addAttribute("don", dh);
        model.addAttribute("dsDong", dong);
        model.addAttribute("dsLichSu", donHangService.lichSuTrangThai(dh.getId()));
        return "tra-cuu-don";
    }
}
