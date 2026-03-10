# BÀI TẬP_05 – Triển khai Microservice Học thuật (BookStore)

## 1) Mục tiêu
Phân rã BookStore monolith thành hệ thống microservices bằng **Django REST Framework**, giao tiếp **REST nội bộ**, triển khai bằng **Docker Compose**, mỗi service có **database MySQL độc lập**.

## 2) Danh sách dịch vụ (đã có trong thư mục `micro`)

1. `customer-service` (8002)
2. `book-service` (8003)
3. `cart-service` (8004)
4. `order-service` (8006)
5. `ship-service` (8007)
6. `pay-service` (8008)
7. `staff-service` (8009)
8. `comment-rate-service` (8010)
9. `catalog-service` (8011)
10. `recommender-ai-service` (8012)
11. `manager-service` (8013)
12. `api-gateway` (8014)

Ngoài ra có `gateway` (8005) giữ web UI theo chủ đề monolith để demo luồng người dùng.

## 3) Đáp ứng yêu cầu chức năng

### 3.1 Đăng ký khách hàng tự động tạo giỏ hàng
- `customer-service` endpoint `POST /api/customers/register/`
- Sau khi tạo customer thành công, service gọi REST sang `cart-service` để tạo cart rỗng.

### 3.2 Nhân viên quản lý sách
- `staff-service`:
  - `POST /api/staff/books/` tạo sách
  - `PUT /api/staff/books/<book_id>/` cập nhật sách
  - `PUT /api/staff/books/<book_id>/stock/` cập nhật tồn kho
- Các thao tác này gọi REST vào `book-service`.

### 3.3 Khách hàng quản lý giỏ hàng
- `cart-service`:
  - `GET /api/carts/<customer_id>/`
  - `POST /api/carts/<customer_id>/` (thêm item hoặc tạo cart rỗng)
  - `PUT /api/carts/items/<item_id>/update/`
  - `DELETE /api/carts/items/<item_id>/`

### 3.4 Đặt hàng kích hoạt thanh toán và vận chuyển
- `order-service`:
  - `POST /api/orders/place/`
  - `GET /api/orders/customer/<customer_id>/`
- Khi đặt hàng, service gọi REST:
  - `pay-service` để tạo payment
  - `ship-service` để tạo shipment
  - `book-service` để trừ tồn kho

### 3.5 Đánh giá sách
- `comment-rate-service`:
  - `POST /api/ratings/`
  - `GET /api/ratings/?book_id=<id>`

## 4) Yêu cầu kỹ thuật
- Django REST Framework: ✅
- REST call giữa dịch vụ: ✅
- Docker Compose: ✅ (`docker-compose.yml`)
- Database độc lập: ✅ (mỗi service dùng DB riêng trong MySQL)

## 5) Database (giống định hướng monolith)
Các DB được khởi tạo tự động từ `mysql-init.sql`:

- `customer_db`
- `book_db`
- `cart_db`
- `order_db`
- `ship_db`
- `pay_db`
- `staff_db`
- `manager_db`
- `catalog_db`
- `comment_rate_db`
- `recommender_ai_db`
- `api_gateway_db`

> Cách đặt bảng và trường dữ liệu giữ cùng domain nghiệp vụ với monolith: customer, book, cart, order, payment, shipping, rating, recommendation...

## 6) Chạy toàn bộ hệ thống bằng Docker

### 6.1 Build + Run
```bash
cd micro
docker compose up --build
```

### 6.2 Truy cập nhanh
- Web UI gateway: `http://localhost:8005/`
- API gateway: `http://localhost:8014/api/`

Ví dụ:
- `POST http://localhost:8014/api/register/`
- `GET http://localhost:8014/api/books/`
- `POST http://localhost:8014/api/orders/place/`
- `POST http://localhost:8014/api/ratings/`
- `GET http://localhost:8014/api/recommendations/<customer_id>/`

## 7) Chạy local không Docker (tuỳ chọn)
Bạn có thể chạy từng service bằng `python manage.py runserver <port>` trong thư mục service tương ứng.

## 8) Ghi chú
- Toàn bộ settings đã hỗ trợ biến môi trường `DB_NAME/DB_USER/DB_PASSWORD/DB_HOST/DB_PORT` để chạy linh hoạt local hoặc Docker.
- `PyMySQL` đã được thêm trong `requirements.txt` để tương thích MySQL.
