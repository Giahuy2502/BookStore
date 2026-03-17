# PI DOCUMENTATION - BookStore Microservices API (micro)

Tai lieu nay mo ta API thuc te cua he thong trong thu muc `micro/`.

## 1) Tong quan kien truc

- He thong duoc tach thanh nhieu Django microservices, giao tiep REST noi bo.
- Client co 2 diem vao chinh:
  - `gateway` (web UI): `http://localhost:8005`
  - `api-gateway` (REST facade): `http://localhost:8014/api/`
- Base URL local: `http://localhost:<port>`
- Content-Type mac dinh: `application/json` (voi API REST)
- Authentication hien tai trong `micro`:
  - Chua co JWT/Auth Service rieng nhu mau tham khao.
  - `gateway` dung Django session cho user/staff.
  - `customer-service` tra ve token gia lap dang `customer_<id>` khi login.
- Event bus:
  - Cau hinh hien tai CHUA co RabbitMQ trong `docker-compose.yml`.
  - Luong nghiep vu giua service dang la REST dong bo.

## 2) Danh sach service va port

| Service                | Port | Base path           |
| ---------------------- | ---: | ------------------- |
| gateway (web)          | 8005 | `/`                 |
| customer-service       | 8002 | `/api/customers/`   |
| book-service           | 8003 | `/api/books/`       |
| cart-service           | 8004 | `/api/carts/`       |
| order-service          | 8006 | `/api/orders/`      |
| ship-service           | 8007 | `/api/shipments/`   |
| pay-service            | 8008 | `/api/payments/`    |
| staff-service          | 8009 | `/api/staff/`       |
| comment-rate-service   | 8010 | `/api/ratings/`     |
| catalog-service        | 8011 | `/api/catalog/`     |
| recommender-ai-service | 8012 | `/api/recommender/` |
| manager-service        | 8013 | `/api/manager/`     |
| api-gateway            | 8014 | `/api/`             |

## 3) API chi tiet theo service

### 3.1 API Gateway (Port 8014)

API Gateway la REST facade, chuyen tiep request den customer/catalog/cart/order/comment/recommender.

- `POST /api/register/`
  - Dang ky user qua customer-service.
- `GET /api/books/?q=<keyword>`
  - Lay danh sach sach qua catalog-service.
- `GET /api/cart/<customer_id>/`
  - Lay gio hang theo customer.
- `POST /api/cart/<customer_id>/`
  - Them/cap nhat item trong gio.
- `POST /api/orders/place/`
  - Dat hang (goi order-service).
- `GET /api/ratings/?book_id=<id>`
  - Lay danh sach rating.
- `POST /api/ratings/`
  - Tao rating moi.
- `GET /api/recommendations/<customer_id>/`
  - Lay danh sach goi y.

### 3.2 Gateway Web UI (Port 8005)

Gateway web render template va goi cac microservice phia sau.

#### Auth va user flow

- `GET /` - Trang home.
- `GET /register/` - Form dang ky.
- `POST /register/` - Dang ky user.
- `GET /login/` - Form dang nhap.
- `POST /login/` - Dang nhap user.
- `GET /logout/` - Dang xuat, xoa session.

#### Shop flow

- `GET /books/` - Danh sach sach + goi y.
- `GET /books/<book_id>/` - Chi tiet sach + review.
- `GET /cart/` - Xem gio hang.
- `POST /cart/add/<book_id>/` - Them sach vao gio.
- `POST /cart/remove/<item_id>/` - Xoa item khoi gio.
- `POST /cart/update/<item_id>/` - Cap nhat so luong item.
- `POST /orders/place/` - Dat hang tu gio hien tai.
- `GET /orders/` - Lich su don hang theo user.
- `POST /books/<book_id>/rating/` - Gui danh gia sach.

#### Staff flow

- `GET /staff/login/`, `POST /staff/login/`
- `GET /staff/logout/`
- `GET /staff/books/`, `POST /staff/books/`
- `GET /staff/books/<book_id>/edit/`, `POST /staff/books/<book_id>/edit/`
- `POST /staff/books/<book_id>/delete/`

### 3.3 Customer Service (Port 8002)

Quan ly tai khoan customer.

- `POST /api/customers/register/`
  - Body: `name`, `email`, `password`
  - Tao customer moi.
  - Sau khi tao se thu goi cart-service tao gio rong.
- `POST /api/customers/login/`
  - Body: `email`, `password`
  - Tra ve: `id`, `name`, `email`, `token` (dang gia lap).
- `GET /api/customers/<customer_id>/`
  - Lay thong tin 1 customer.
- `GET /api/customers/`
  - Lay danh sach customer.

### 3.4 Book Service (Port 8003)

Quan ly catalog sach.

- `GET /api/books/?q=<keyword>`
  - Tim kiem theo `title`, `author`, `category`.
- `POST /api/books/`
  - Tao sach moi.
  - Body: `title`, `author`, `category`, `price`, `stock`.
- `GET /api/books/<book_id>/`
  - Chi tiet sach.
- `PUT /api/books/<book_id>/`
  - Cap nhat thong tin sach (partial update).
- `DELETE /api/books/<book_id>/`
  - Xoa sach.
- `PUT /api/books/<book_id>/stock/`
  - Body: `stock_change` (so am/de duong).
  - Tru/cong ton kho.

### 3.5 Cart Service (Port 8004)

Quan ly gio hang.

- `GET /api/carts/<customer_id>/`
  - Lay gio va danh sach items.
- `POST /api/carts/<customer_id>/`
  - Tao gio neu chua co.
  - Neu co `book_id` thi them item vao gio.
  - Body thuong dung: `book_id`, `quantity`.
- `DELETE /api/carts/items/<item_id>/`
  - Xoa 1 item.
- `PUT /api/carts/items/<item_id>/update/`
  - Cap nhat so luong item.
  - Body: `quantity`.

### 3.6 Order Service (Port 8006)

Dieu phoi dat hang (REST orchestration).

- `POST /api/orders/place/`
  - Body:
    - `customer_id`
    - `items`: danh sach `{book_id, quantity}`
    - `payment_method` (mac dinh `cod`)
    - `shipping_method` (mac dinh `standard`)
    - `shipping_address`
  - Luong xu ly:
    - Kiem tra sach/ton kho tu book-service.
    - Tru ton kho sach.
    - Goi pay-service tao payment.
    - Goi ship-service tao shipment.
    - Cap nhat trang thai order (`processing` hoac `failed`).
- `GET /api/orders/`
  - Lay tat ca don hang.
- `GET /api/orders/customer/<customer_id>/`
  - Lay don hang theo customer.

### 3.7 Ship Service (Port 8007)

Muc tieu: tao va quan ly shipment cho order-service.

Base path: `http://localhost:8007/api/shipments/`

- `GET /api/shipments/`
  - Mo ta: lay toan bo shipment.
  - Query param:
    - `order_id` (optional): loc shipment theo order.
  - Response 200: danh sach shipment, moi phan tu gom
    - `id`, `order_id`, `customer_id`, `shipping_method`, `status`, `shipping_address`, `shipping_cost`, `tracking_number`, `created_at`.

- `POST /api/shipments/`
  - Mo ta: tao shipment moi.
  - Request body toi thieu:
    - `order_id` (int)
    - `customer_id` (int)
    - `shipping_method` (string, optional, mac dinh `standard`)
    - `shipping_address` (string)
  - Xu ly noi bo:
    - Tu dong map `shipping_cost` theo method:
      - `standard=2.00`, `express=5.00`, `overnight=10.00`, `local_pickup=0.00`
    - Tu dong tao `tracking_number` dang `TRK-XXXXXXXXXX`
    - Tu dong set `status=processing`
  - Response:
    - 201: shipment vua tao
    - 400: loi validate du lieu

### 3.8 Pay Service (Port 8008)

Muc tieu: tao va quan ly payment record cho don hang.

Base path: `http://localhost:8008/api/payments/`

- `GET /api/payments/`
  - Mo ta: lay danh sach payment.
  - Query param:
    - `order_id` (optional): loc payment theo order.
  - Response 200: danh sach payment, moi phan tu gom
    - `id`, `order_id`, `customer_id`, `payment_method`, `status`, `amount`, `transaction_id`, `created_at`.

- `POST /api/payments/`
  - Mo ta: tao payment moi.
  - Request body toi thieu:
    - `order_id` (int)
    - `customer_id` (int)
    - `amount` (string/number)
    - `payment_method` (string, optional, mac dinh `cod`)
  - Rule xu ly:
    - Neu `payment_method` thuoc tap hop hop le (`credit_card`, `debit_card`, `paypal`, `bank_transfer`, `cash_on_delivery`, `cod`) -> `status=completed`
    - Neu khong hop le -> `status=failed`
    - Neu `completed` -> tao `transaction_id` UUID
  - Response:
    - 201: payment vua tao
    - 400: loi validate

### 3.9 Staff Service (Port 8009)

Muc tieu: quan ly nhan vien va dong vai tro proxy CRUD sach qua book-service.

Base path: `http://localhost:8009/api/staff/`

- `GET /api/staff/staff/`
  - Mo ta: lay danh sach nhan vien.
  - Response 200: mang staff gom `id`, `name`, `email`, `role`, `is_active`.

- `POST /api/staff/staff/`
  - Mo ta: tao nhan vien moi.
  - Body: `name`, `email`, `role`, `is_active`.
  - Response:
    - 201: tao thanh cong
    - 400: loi du lieu

- `GET /api/staff/books/?q=<keyword>`
  - Mo ta: lay danh sach sach (proxy den book-service, ho tro search q).
  - Response: giu nguyen format tra ve tu book-service.

- `POST /api/staff/books/`
  - Mo ta: tao sach moi (proxy den book-service).
  - Body: `title`, `author`, `category`, `price`, `stock`.
  - Response: pass-through status/data tu book-service.

- `GET /api/staff/books/<book_id>/`
  - Mo ta: lay chi tiet sach (proxy).

- `PUT /api/staff/books/<book_id>/`
- `PATCH /api/staff/books/<book_id>/`
  - Mo ta: cap nhat sach (proxy).

- `DELETE /api/staff/books/<book_id>/`
  - Mo ta: xoa sach (proxy).
  - Response thuong gap: 204.

- Loi khi dependency book-service khong san sang:
  - 503: `Book service unavailable`
  - 502: response JSON khong hop le tu book-service

### 3.10 Manager Service (Port 8013)

Muc tieu: dashboard tong hop va ghi chu quan tri.

Base path: `http://localhost:8013/api/manager/`

- `GET /api/manager/notes/`
  - Mo ta: lay danh sach ghi chu quan tri.
  - Response 200: mang note gom `id`, `title`, `note`, `created_at`.

- `POST /api/manager/notes/`
  - Mo ta: tao ghi chu moi.
  - Body: `title`, `note`.
  - Response:
    - 201: tao thanh cong
    - 400: loi validate

- `GET /api/manager/dashboard/`
  - Mo ta: tong hop thong ke nhanh.
  - Noi bo se goi:
    - customer-service `/api/customers/`
    - book-service `/api/books/`
    - order-service `/api/orders/`
  - Response 200:
    - `customers` (int)
    - `books` (int)
    - `orders` (int)
  - Neu service backend loi/timeout: gia tri fallback = `0`.

### 3.11 Catalog Service (Port 8011)

Muc tieu: facade tim kiem sach va quan ly category.

Base path: `http://localhost:8011/api/catalog/`

- `GET /api/catalog/books/?q=<keyword>`
  - Mo ta: lay sach tu book-service va loc theo `title`/`author`.
  - Query param: `q` (optional).
  - Response 200: danh sach sach (format tu book-service).

- `GET /api/catalog/categories/`
  - Mo ta: lay danh sach category noi bo.
  - Response 200: mang category gom `id`, `name`, `description`.

- `POST /api/catalog/categories/`
  - Mo ta: tao category.
  - Body: `name`, `description`.
  - Response:
    - 201: tao thanh cong
    - 400: loi validate

### 3.12 Comment & Rate Service (Port 8010)

Muc tieu: quan ly review/rating cho sach.

Base path: `http://localhost:8010/api/ratings/`

- `GET /api/ratings/?book_id=<id>`
  - Mo ta: lay danh sach review.
  - Query param: `book_id` (optional) de loc theo sach.
  - Response 200: mang review gom
    - `id`, `book_id`, `customer_id`, `rating`, `review_text`, `created_at`.

- `POST /api/ratings/`
  - Mo ta: tao review moi.
  - Body:
    - `book_id` (int)
    - `customer_id` (int)
    - `rating` (int)
    - `review_text` (string)
  - Response:
    - 201: tao thanh cong
    - 400: loi validate

### 3.13 Recommender AI Service (Port 8012)

Muc tieu: goi y sach dua tren du lieu rating.

Base path: `http://localhost:8012/api/recommender/`

- `GET /api/recommender/<customer_id>/`
  - Mo ta: tra ve goi y cho 1 customer.
  - Luong xu ly:
    - Goi book-service de lay tat ca sach.
    - Goi comment-rate-service de lay ratings.
    - Tinh diem: uu tien rating >= 4, lay top 5 book co diem cao.
    - Neu khong du du lieu thi fallback lay 5 sach dau tien.
    - Ghi log vao bang `recommendation_logs` voi `source='top_rated'`.
  - Response 200:
    - `customer_id`
    - `recommendations` (mang book objects)

## 4) Du lieu mau request/response nhanh

### Dang ky customer

`POST http://localhost:8002/api/customers/register/`

```json
{
  "name": "Nguyen Van A",
  "email": "a@example.com",
  "password": "123456"
}
```

### Them sach vao gio

`POST http://localhost:8004/api/carts/1/`

```json
{
  "book_id": 2,
  "quantity": 1
}
```

### Dat hang

`POST http://localhost:8006/api/orders/place/`

```json
{
  "customer_id": 1,
  "items": [
    { "book_id": 2, "quantity": 1 },
    { "book_id": 5, "quantity": 2 }
  ],
  "payment_method": "cod",
  "shipping_method": "standard",
  "shipping_address": "123 Le Loi, Q1"
}
```

## 5) Ghi chu quan trong

- Tai lieu nay phan anh dung implementation hien tai trong `micro/`.
- Neu ban muon dung JWT/Auth Service va RabbitMQ nhu mau PI, can bo sung service moi + update luong API.
