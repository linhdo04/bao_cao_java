# =====================================================================
# Website Trà Olong — Dockerfile nhiều giai đoạn
# ---------------------------------------------------------------------
# Giai đoạn 1 dựng jar bằng Maven trong JDK 17; giai đoạn 2 chỉ chép jar
# sang JRE 17 nên ảnh chạy không mang theo Maven lẫn mã nguồn.
#
#   docker build -t olongtra-web .
#   docker run -p 8080:8080 olongtra-web
# =====================================================================

# ---------------------------------------------------------------------
# Giai đoạn 1: dựng gói jar
# ---------------------------------------------------------------------
FROM maven:3.9-eclipse-temurin-17 AS build

WORKDIR /build

# Chép riêng pom.xml trước rồi tải phụ thuộc: khi chỉ mã nguồn thay đổi,
# Docker dùng lại lớp này và không phải tải lại toàn bộ kho Maven.
COPY pom.xml .
RUN mvn -B -q dependency:go-offline

COPY src ./src
RUN mvn -B -q -DskipTests package

# ---------------------------------------------------------------------
# Giai đoạn 2: ảnh chạy
# ---------------------------------------------------------------------
FROM eclipse-temurin:17-jre

# curl dùng cho HEALTHCHECK; gói font cần cho Java2D/ImageIO khi kiểm tra ảnh
RUN apt-get update \
 && apt-get install -y --no-install-recommends curl fontconfig fonts-dejavu-core \
 && rm -rf /var/lib/apt/lists/*

# Chạy bằng người dùng thường thay vì root
RUN groupadd --system --gid 1001 olongtra \
 && useradd --system --uid 1001 --gid olongtra --create-home olongtra

WORKDIR /app

# Thư mục nhận tệp tải lên; đặt trước khi đổi chủ sở hữu để phân quyền đúng
RUN mkdir -p /app/uploads && chown -R olongtra:olongtra /app

COPY --from=build --chown=olongtra:olongtra /build/target/olongtra-web-1.0.0.jar app.jar

USER olongtra

ENV TZ=Asia/Ho_Chi_Minh \
    JAVA_OPTS="-XX:MaxRAMPercentage=75 -XX:+UseContainerSupport -Djava.awt.headless=true" \
    SPRING_PROFILES_ACTIVE=docker

EXPOSE 8080

# Chờ trang chủ trả về 200. Dùng 127.0.0.1 vì ứng dụng chỉ lắng nghe trong container.
HEALTHCHECK --interval=15s --timeout=5s --start-period=60s --retries=5 \
    CMD curl -fsS http://127.0.0.1:8080/ -o /dev/null || exit 1

ENTRYPOINT ["sh", "-c", "exec java $JAVA_OPTS -jar /app/app.jar"]
