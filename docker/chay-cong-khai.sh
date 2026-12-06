#!/usr/bin/env bash
# =====================================================================
# Mở website cho cả nhóm dùng thử mà không ai phải cài gì
# ---------------------------------------------------------------------
# Kịch bản này làm ba việc:
#   1. Dựng website + cơ sở dữ liệu bằng Docker (nếu chưa chạy)
#   2. Mở một đường hầm Cloudflare đưa website ra Internet
#   3. In ra địa chỉ công khai để gửi cho các thành viên
#
# Dùng:
#   bash docker/chay-cong-khai.sh
#
# Nhấn Ctrl+C để đóng đường hầm. Website vẫn chạy tiếp trong Docker,
# tắt hẳn bằng:  docker compose down
#
# Lưu ý: địa chỉ miễn phí của Cloudflare đổi mỗi lần chạy lại kịch bản,
# và chỉ sống chừng nào cửa sổ này còn mở.
# =====================================================================
set -euo pipefail

GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$GOC"

CONG="${WEB_PORT:-8080}"

# ---------------------------------------------------------------------
# Kiểm tra công cụ cần có
# ---------------------------------------------------------------------
if ! command -v docker >/dev/null 2>&1; then
    echo "Chưa có Docker. Cài Docker Desktop rồi chạy lại." >&2
    exit 1
fi

if ! command -v cloudflared >/dev/null 2>&1; then
    echo "Chưa có cloudflared. Cài bằng một trong hai cách:" >&2
    echo "  brew install cloudflared" >&2
    echo "  hoặc tải tại https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/" >&2
    exit 1
fi

# ---------------------------------------------------------------------
# Bước 1: dựng website nếu chưa chạy
# ---------------------------------------------------------------------
echo "==> Dựng website và cơ sở dữ liệu..."
docker compose up -d

echo "==> Chờ website sẵn sàng..."
SAN_SANG=0
for _ in $(seq 1 60); do
    if curl -fsS -o /dev/null --max-time 3 "http://127.0.0.1:${CONG}/" 2>/dev/null; then
        SAN_SANG=1
        break
    fi
    sleep 2
done

if [ "$SAN_SANG" -ne 1 ]; then
    echo "Website chưa trả lời sau 2 phút. Xem nhật ký:" >&2
    echo "  docker compose logs --tail=50 web" >&2
    exit 1
fi
echo "    Website đã chạy tại http://127.0.0.1:${CONG}"

# ---------------------------------------------------------------------
# Bước 2: mở đường hầm ra Internet
# ---------------------------------------------------------------------
NHAT_KY="$(mktemp -t cloudflared.XXXXXX)"
echo "==> Đang mở đường hầm Cloudflare..."

cloudflared tunnel --url "http://127.0.0.1:${CONG}" --no-autoupdate >"$NHAT_KY" 2>&1 &
TUNNEL_PID=$!

# Đóng đường hầm khi thoát kịch bản
dọn_dẹp() {
    kill "$TUNNEL_PID" 2>/dev/null || true
    rm -f "$NHAT_KY"
}
trap dọn_dẹp EXIT INT TERM

# ---------------------------------------------------------------------
# Bước 3: chờ lấy địa chỉ công khai
# ---------------------------------------------------------------------
DIA_CHI=""
for _ in $(seq 1 40); do
    DIA_CHI="$(grep -oE 'https://[a-z0-9-]+\.trycloudflare\.com' "$NHAT_KY" 2>/dev/null | head -1 || true)"
    [ -n "$DIA_CHI" ] && break
    sleep 1
done

if [ -z "$DIA_CHI" ]; then
    echo "Không lấy được địa chỉ công khai. Nhật ký cloudflared:" >&2
    cat "$NHAT_KY" >&2
    exit 1
fi

# Thử gọi vài lần cho chắc đường hầm đã thông. Địa chỉ mới của Cloudflare
# cần vài chục giây mới lan truyền xong trên DNS, nên phải kiên nhẫn chờ;
# gọi được lần đầu mới in ra, tránh đưa cho nhóm một địa chỉ còn "chết".
echo "==> Chờ địa chỉ công khai hoạt động (thường mất 10-60 giây)..."
THONG=0
for _ in $(seq 1 45); do
    if curl -fsS -o /dev/null --max-time 8 "$DIA_CHI/" 2>/dev/null; then
        THONG=1
        break
    fi
    sleep 3
done

if [ "$THONG" -ne 1 ]; then
    echo "Đường hầm chưa thông sau hơn 2 phút." >&2
    echo "Có thể mạng đang chặn. Nhật ký cloudflared:" >&2
    tail -20 "$NHAT_KY" >&2
    exit 1
fi

cat <<THONG_BAO

=====================================================================
  Địa chỉ gửi cho cả nhóm:

    ${DIA_CHI}

  Tài khoản dùng thử:
    Quản trị viên : admin@olongtra.vn
    Nhân viên     : hong.tt@olongtra.vn
    Khách hàng    : ha.pham@gmail.com
    Mật khẩu chung: Olong@2025

  Ai có địa chỉ này đều mở được bằng trình duyệt, không cần cài gì.
  Đường hầm chỉ sống khi cửa sổ này còn mở. Ctrl+C để đóng.
=====================================================================

THONG_BAO

# Giữ kịch bản chạy cho tới khi người dùng nhấn Ctrl+C
wait "$TUNNEL_PID"
