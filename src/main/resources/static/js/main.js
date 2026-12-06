/* ==========================================================================
   Trà Olong — hành vi giao diện
   ========================================================================== */
(function () {
    'use strict';

    /* ------------------------------------------------ số lượng +/- */
    document.querySelectorAll('[data-tang], [data-giam]').forEach(function (nut) {
        nut.addEventListener('click', function () {
            var o = nut.closest('.so-luong').querySelector('input');
            var max = parseInt(o.getAttribute('max') || '999', 10);
            var v = parseInt(o.value || '1', 10);
            if (nut.hasAttribute('data-tang')) v = Math.min(max, v + 1);
            else v = Math.max(1, v - 1);
            o.value = v;
        });
    });

    /* ------------------------------------------------ thông báo tự ẩn */
    document.querySelectorAll('.thong-bao.tu-an').forEach(function (tb) {
        setTimeout(function () {
            tb.style.transition = 'opacity .4s, transform .4s';
            tb.style.opacity = '0';
            tb.style.transform = 'translateY(-6px)';
            setTimeout(function () { tb.remove(); }, 420);
        }, 6000);
    });

    /* ------------------------------------------------ bộ lọc sản phẩm mobile */
    var moLoc = document.querySelector('[data-mo-loc]');
    var cotLoc = document.querySelector('[data-cot-loc]');
    var lopLoc = document.querySelector('[data-lop-loc]');
    var nutDongLoc = document.querySelectorAll('[data-dong-loc]');
    var nutXongLoc = document.querySelector('[data-xong-loc]');

    function batTatLoc(mo) {
        if (!cotLoc) return;
        cotLoc.classList.toggle('mo', mo);
        if (lopLoc) {
            if (mo) { lopLoc.hidden = false; requestAnimationFrame(function () { lopLoc.classList.add('hien'); }); }
            else { lopLoc.classList.remove('hien'); setTimeout(function () { lopLoc.hidden = true; }, 260); }
        }
        if (moLoc) moLoc.setAttribute('aria-expanded', mo ? 'true' : 'false');
        document.body.classList.toggle('khoa-cuon', mo);
    }

    if (moLoc) moLoc.addEventListener('click', function () { batTatLoc(true); });
    nutDongLoc.forEach(function (b) { b.addEventListener('click', function () { batTatLoc(false); }); });
    if (nutXongLoc) nutXongLoc.addEventListener('click', function () { batTatLoc(false); });
    if (lopLoc) lopLoc.addEventListener('click', function () { batTatLoc(false); });
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && cotLoc && cotLoc.classList.contains('mo')) batTatLoc(false);
    });

    /* ------------------------------------------------ form cần xác nhận */
    document.querySelectorAll('form[data-xac-nhan]').forEach(function (f) {
        f.addEventListener('submit', function (e) {
            if (!window.confirm(f.getAttribute('data-xac-nhan'))) e.preventDefault();
        });
    });

    /* ------------------------------------------------ đổi ảnh lớn */
    document.querySelectorAll('[data-anh]').forEach(function (a) {
        a.addEventListener('click', function (e) {
            e.preventDefault();
            var lon = document.querySelector('[data-anh-lon]');
            if (lon) lon.src = a.getAttribute('data-anh');
        });
    });

    /* ------------------------------------------------ tự gửi khi đổi */
    document.querySelectorAll('[data-tu-gui]').forEach(function (o) {
        o.addEventListener('change', function () { o.form.submit(); });
    });

    /* ------------------------------------------------ ô tìm kiếm bung ra */
    var hopTim = document.querySelector('[data-hop-tim]');
    var nutTim = document.querySelector('[data-mo-tim]');
    if (hopTim && nutTim) {
        var dong = function () {
            hopTim.classList.remove('mo');
            nutTim.setAttribute('aria-expanded', 'false');
        };
        nutTim.addEventListener('click', function (e) {
            e.stopPropagation();
            var mo = hopTim.classList.toggle('mo');
            nutTim.setAttribute('aria-expanded', mo ? 'true' : 'false');
            if (mo) {
                var o = hopTim.querySelector('[data-o-tim]');
                if (o) setTimeout(function () { o.focus(); }, 120);
            }
        });
        document.addEventListener('click', function (e) {
            if (!hopTim.contains(e.target) && !nutTim.contains(e.target)) dong();
        });
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') dong();
        });
    }

    /* ------------------------------------------------ ngăn kéo mobile */
    var nganKeo = document.querySelector('[data-ngan-keo]');
    var lopPhu = document.querySelector('[data-lop-phu]');
    var moMenu = document.querySelector('[data-mo-menu]');
    var dongMenu = document.querySelector('[data-dong-menu]');

    function moNganKeo() {
        if (!nganKeo) return;
        lopPhu.hidden = false;
        requestAnimationFrame(function () {
            nganKeo.classList.add('mo');
            lopPhu.classList.add('hien');
        });
        nganKeo.setAttribute('aria-hidden', 'false');
        if (moMenu) moMenu.setAttribute('aria-expanded', 'true');
        document.body.classList.add('khoa-cuon');
        var d = nganKeo.querySelector('[data-dong-menu]');
        if (d) setTimeout(function () { d.focus(); }, 320);
    }

    function dongNganKeo() {
        if (!nganKeo) return;
        nganKeo.classList.remove('mo');
        lopPhu.classList.remove('hien');
        nganKeo.setAttribute('aria-hidden', 'true');
        if (moMenu) { moMenu.setAttribute('aria-expanded', 'false'); moMenu.focus(); }
        document.body.classList.remove('khoa-cuon');
        setTimeout(function () { lopPhu.hidden = true; }, 260);
    }

    if (moMenu) moMenu.addEventListener('click', moNganKeo);
    if (dongMenu) dongMenu.addEventListener('click', dongNganKeo);
    if (lopPhu) lopPhu.addEventListener('click', dongNganKeo);

    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && nganKeo && nganKeo.classList.contains('mo')) dongNganKeo();
    });

    /* giữ focus trong ngăn kéo khi đang mở */
    if (nganKeo) {
        nganKeo.addEventListener('keydown', function (e) {
            if (e.key !== 'Tab') return;
            var ds = nganKeo.querySelectorAll('a[href], button, input, [tabindex]:not([tabindex="-1"])');
            if (!ds.length) return;
            var dau = ds[0], cuoi = ds[ds.length - 1];
            if (e.shiftKey && document.activeElement === dau) { e.preventDefault(); cuoi.focus(); }
            else if (!e.shiftKey && document.activeElement === cuoi) { e.preventDefault(); dau.focus(); }
        });
    }

    /* đóng ngăn kéo khi bấm vào liên kết trong đó */
    document.querySelectorAll('[data-ngan-keo] a[href]').forEach(function (a) {
        a.addEventListener('click', function () { setTimeout(dongNganKeo, 80); });
    });

    /* ------------------------------------------------------------------
       Ô chọn ảnh: kéo thả, xem trước, kiểm tra ngay trên trình duyệt
       ------------------------------------------------------------------ */
    var MUC_ANH = ['image/jpeg', 'image/png', 'image/webp', 'image/gif'];
    var TOI_DA = 5 * 1024 * 1024;

    function docKichThuoc(b) {
        if (b >= 1048576) return (b / 1048576).toFixed(1).replace('.', ',') + ' MB';
        return Math.max(1, Math.round(b / 1024)) + ' KB';
    }

    document.querySelectorAll('[data-o-anh]').forEach(function (o) {
        var oChon = o.querySelector('input[type="file"]');
        var vung = o.querySelector('[data-vung-tha]');
        var xemTruoc = o.querySelector('[data-xem-truoc]');
        var ghiChu = o.querySelector('[data-ghi-chu]');
        var dong = o.querySelector('[data-dong-keo]');

        if (!oChon || !vung) return;

        function baoLoi(chu) {
            if (!ghiChu) return;
            ghiChu.textContent = chu;
            ghiChu.classList.add('loi');
        }

        function veXemTruoc() {
            if (!xemTruoc) return;
            xemTruoc.innerHTML = '';
            var ds = Array.prototype.slice.call(oChon.files || []);
            if (!ds.length) {
                if (ghiChu) { ghiChu.textContent = 'Chưa chọn ảnh nào'; ghiChu.classList.remove('loi'); }
                if (dong) dong.classList.remove('co-anh');
                return;
            }
            if (dong) dong.classList.add('co-anh');
            ds.forEach(function (t) {
                var the = document.createElement('div');
                the.className = 'o-anh-xem';
                var anh = document.createElement('img');
                anh.alt = t.name;
                anh.src = URL.createObjectURL(t);
                anh.addEventListener('load', function () { URL.revokeObjectURL(anh.src); });
                the.appendChild(anh);
                var ten = document.createElement('span');
                ten.textContent = docKichThuoc(t.size);
                the.appendChild(ten);
                xemTruoc.appendChild(the);
            });
            if (ghiChu) {
                ghiChu.textContent = 'Đã chọn ' + ds.length + ' ảnh';
                ghiChu.classList.remove('loi');
            }
        }

        function kiemTra() {
            var ds = Array.prototype.slice.call(oChon.files || []);
            for (var i = 0; i < ds.length; i++) {
                if (MUC_ANH.indexOf(ds[i].type) === -1) {
                    baoLoi('"' + ds[i].name + '" không phải ảnh JPG, PNG, WEBP hoặc GIF');
                    oChon.value = '';
                    return false;
                }
                if (ds[i].size > TOI_DA) {
                    baoLoi('"' + ds[i].name + '" vượt quá 5 MB');
                    oChon.value = '';
                    return false;
                }
            }
            return true;
        }

        oChon.addEventListener('change', function () {
            if (kiemTra()) veXemTruoc();
        });

        ['dragenter', 'dragover'].forEach(function (ev) {
            vung.addEventListener(ev, function (e) {
                e.preventDefault();
                vung.classList.add('dang-tha');
            });
        });
        ['dragleave', 'drop'].forEach(function (ev) {
            vung.addEventListener(ev, function (e) {
                e.preventDefault();
                vung.classList.remove('dang-tha');
            });
        });
        vung.addEventListener('drop', function (e) {
            if (!e.dataTransfer || !e.dataTransfer.files || !e.dataTransfer.files.length) return;
            try {
                var bo = new DataTransfer();
                var cu = oChon.multiple ? Array.prototype.slice.call(oChon.files || []) : [];
                cu.forEach(function (f) { bo.items.add(f); });
                Array.prototype.forEach.call(e.dataTransfer.files, function (f) {
                    if (oChon.multiple) bo.items.add(f);
                    else if (bo.items.length === 0) bo.items.add(f);
                });
                oChon.files = bo.files;
            } catch (err) {
                return;   /* trình duyệt cũ: để người dùng bấm chọn tệp */
            }
            if (oChon.files.length && kiemTra()) veXemTruoc();
            else if (oChon.files.length) veXemTruoc();
        });

        /* bấm vào cả vùng thì mở hộp chọn tệp */
        vung.addEventListener('click', function (e) {
            if (e.target === oChon) return;
            e.preventDefault();
            oChon.click();
        });
    });
})();
