# =====================================================================
# Ảnh MySQL 8.4 đã kèm sẵn kịch bản khởi tạo
# ---------------------------------------------------------------------
# Lý do đóng gói SQL vào ảnh thay vì bind-mount ./sql:
#   * Docker Desktop/colima không phải lúc nào cũng có quyền đọc thư mục
#     con của ~/Desktop, bind-mount sẽ hỏng với "operation not permitted".
#   * Đóng gói vào ảnh cho kết quả giống nhau ở mọi máy, không phụ thuộc
#     đường dẫn tuyệt đối trên máy đang chạy.
#
# MySQL chạy mọi tệp .sql trong /docker-entrypoint-initdb.d theo thứ tự
# tên tệp, và CHỈ chạy khi thư mục dữ liệu còn trống (lần đầu tạo volume).
# =====================================================================
FROM mysql:8.4

# Giữ nguyên bộ ký tự cho toàn bộ phiên làm việc của kịch bản khởi tạo:
# thiếu utf8mb4 thì tiếng Việt trong 02_du_lieu_mau.sql sẽ bị lỗi mã hoá.
COPY sql/ /docker-entrypoint-initdb.d/

RUN chmod 0644 /docker-entrypoint-initdb.d/*.sql
