# BAI TAP 05 - BookStore Microservices

Tai lieu nay la ban huong dan chay nhanh theo dung luong da debug trong buoi lam viec.

Tai lieu API chi tiet: xem file `API_DOCUMENTATION.md` trong cung thu muc `micro`.
Tai lieu Technical Report: xem file `TECHNICAL_REPORT.md` trong cung thu muc `micro`.

## 1) Muc tieu

Phan ra BookStore monolith thanh he thong microservices dung Django REST Framework, giao tiep REST noi bo, chay bang Docker Compose, moi service co database MySQL rieng.

## 2) Danh sach service

1. customer-service (8002)
2. book-service (8003)
3. cart-service (8004)
4. order-service (8006)
5. ship-service (8007)
6. pay-service (8008)
7. staff-service (8009)
8. comment-rate-service (8010)
9. catalog-service (8011)
10. recommender-ai-service (8012)
11. manager-service (8013)
12. api-gateway (8014)

Ngoai ra co gateway (8005) la web UI de demo user flow.

## 3) Chay nhanh trong 5 phut (khuyen dung)

### Buoc 1 - Mo PowerShell va vao thu muc micro

```powershell
cd C:\assign1\Assignment_01_v3\micro
```

### Buoc 2 - Start Docker Compose

Neu terminal nhan docker binh thuong:

```powershell
docker compose up -d --build
```

Neu bi loi "docker is not recognized" thi dung duong dan day du:

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose up -d --build
```

### Buoc 3 - Kiem tra container

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose ps
```

### Buoc 4 - Nap du lieu sach (bat buoc neu trang Books trong)

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose exec -T book-service python populate_books.py
```

### Buoc 5 - Tao staff mac dinh (bat buoc neu Staff Login bao email khong hop le)

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose exec -T staff-service python manage.py shell -c "from staff.models import Staff; Staff.objects.get_or_create(email='staff@bookstore.com', defaults={'name':'Default Staff','role':'book_manager','is_active':True}); print('OK')"
```

## 4) Link truy cap de demo

- Web UI: http://localhost:8005
- API gateway: http://localhost:8014/api/
- Staff Login: http://localhost:8005/staff/login/

Tai khoan staff mac dinh:

- Email: staff@bookstore.com

## 5) Kiem tra nhanh he thong

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose exec -T gateway python -c "import requests; urls=['http://customer-service:8002/api/customers/','http://book-service:8003/api/books/','http://cart-service:8004/api/carts/1/','http://order-service:8006/api/orders/','http://ship-service:8007/api/shipments/','http://pay-service:8008/api/payments/','http://staff-service:8009/api/staff/staff/','http://comment-rate-service:8010/api/ratings/','http://catalog-service:8011/api/catalog/books/','http://recommender-ai-service:8012/api/recommender/1/','http://manager-service:8013/api/manager/dashboard/','http://api-gateway:8014/api/books/'];
for u in urls:
    try:
        r=requests.get(u,timeout=8)
        print(u, r.status_code)
    except Exception as e:
        print(u, 'ERROR', e)"
```

## 6) Loi thuong gap va cach xu ly nhanh

### 6.1 Connection refused den service khac

Nguyen nhan: service vua start, DB chua san sang hoac service chua bind cong xong.

Xu ly:

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose restart customer-service book-service cart-service order-service ship-service pay-service staff-service comment-rate-service catalog-service recommender-ai-service manager-service api-gateway gateway
```

### 6.2 Staff Login bao "Email nay khong phai tai khoan nhan vien hop le"

Nguyen nhan: staff_db chua co du lieu.

Xu ly: chay lai Buoc 5.

### 6.3 Trang Books hien "Chua co sach nao"

Nguyen nhan: bang books rong.

Xu ly: chay lai Buoc 4.

### 6.4 Build Docker loi do mang (khong resolve duoc registry-1.docker.io)

Nguyen nhan: mang/DNS/proxy.

Xu ly:

1. Kiem tra internet va DNS.
2. Kiem tra proxy trong Docker Desktop.
3. Thu lai lenh build sau.

## 7) Dung he thong

```powershell
& "C:\Program Files\Docker\Docker\resources\bin\docker.exe" compose down
```

## 8) Doi chieu yeu cau bai 5

- DRF: da co.
- REST giua cac service: da co.
- Docker Compose: da co.
- DB doc lap: da co (customer_db, book_db, cart_db, order_db, ship_db, pay_db, staff_db, manager_db, catalog_db, comment_rate_db, recommender_ai_db, api_gateway_db).
- Chuc nang chinh: dang ky tao gio, staff quan ly sach, quan ly gio, dat hang + payment + shipping, danh gia sach: da co.

## 9) Kien truc cho moi service (Bang)

### 9.1 Tong quan ket noi giua cac service

| Nguon                  | Dich                   | Muc dich                             |
| ---------------------- | ---------------------- | ------------------------------------ |
| User/Browser           | gateway (8005)         | Truy cap giao dien web               |
| User/Client            | api-gateway (8014)     | Truy cap API tap trung               |
| gateway                | customer-service       | Dang ky/dang nhap/ho so khach hang   |
| gateway                | book-service           | Xem danh sach sach, chi tiet sach    |
| gateway                | cart-service           | Tao va cap nhat gio hang             |
| gateway                | order-service          | Dat hang                             |
| gateway                | comment-rate-service   | Danh gia va binh luan sach           |
| gateway                | recommender-ai-service | Goi y sach                           |
| gateway                | staff-service          | Dang nhap staff, quan ly sach        |
| api-gateway            | customer-service       | Gateway API route customer           |
| api-gateway            | catalog-service        | Gateway API route catalog            |
| api-gateway            | cart-service           | Gateway API route cart               |
| api-gateway            | order-service          | Gateway API route order              |
| api-gateway            | comment-rate-service   | Gateway API route rating/comment     |
| api-gateway            | recommender-ai-service | Gateway API route recommender        |
| order-service          | book-service           | Kiem tra thong tin sach khi dat hang |
| order-service          | pay-service            | Tao/kiem tra thanh toan              |
| order-service          | ship-service           | Tao/kiem tra van chuyen              |
| staff-service          | book-service           | Staff quan ly sach                   |
| catalog-service        | book-service           | Dong bo/xu ly du lieu catalog        |
| recommender-ai-service | book-service           | Lay du lieu sach de goi y            |
| recommender-ai-service | comment-rate-service   | Lay diem danh gia cho goi y          |
| manager-service        | customer-service       | Dashboard thong ke khach hang        |
| manager-service        | book-service           | Dashboard thong ke sach              |
| manager-service        | order-service          | Dashboard thong ke don hang          |

### 9.2 Bang kien truc chi tiet tung service

| Service                | Port | API Layer            | Serialization Layer    | Data Layer chinh                                        | Database          | Goi service khac                                                                                                         |
| ---------------------- | ---: | -------------------- | ---------------------- | ------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
| customer-service       | 8002 | customers API        | customer serializer    | Customers, Customer DTO                                 | customer_db       | cart-service                                                                                                             |
| book-service           | 8003 | books API            | book serializer        | Books, Book Status, Book DTO                            | book_db           | -                                                                                                                        |
| cart-service           | 8004 | carts API            | cart serializer        | Carts, Cart Items, Cart DTO                             | cart_db           | -                                                                                                                        |
| order-service          | 8006 | orders API           | order serializer       | Orders, Order Items, Order DTO                          | order_db          | book-service, pay-service, ship-service                                                                                  |
| ship-service           | 8007 | shipments API        | ship serializer        | Shipments, Shipping Status, Shipment DTO                | ship_db           | -                                                                                                                        |
| pay-service            | 8008 | payments API         | payment serializer     | Payments, Payment Status, Payment DTO                   | pay_db            | -                                                                                                                        |
| staff-service          | 8009 | staff API            | staff serializer       | Staff, Staff Role, Staff DTO                            | staff_db          | book-service                                                                                                             |
| comment-rate-service   | 8010 | ratings/comments API | review serializer      | Comments, Ratings, Review DTO                           | comment_rate_db   | -                                                                                                                        |
| catalog-service        | 8011 | catalog API          | catalog serializer     | Catalog Views, Category Index, Catalog DTO              | catalog_db        | book-service                                                                                                             |
| recommender-ai-service | 8012 | recommender API      | recommender serializer | Recommendation Model, Feature Store, Recommendation DTO | recommender_ai_db | book-service, comment-rate-service                                                                                       |
| manager-service        | 8013 | manager API          | manager serializer     | Dashboard Aggregate, KPI Snapshot, Manager DTO          | manager_db        | customer-service, book-service, order-service                                                                            |
| api-gateway            | 8014 | routing API          | gateway serializer     | Request Log, Gateway DTO                                | api_gateway_db    | customer-service, catalog-service, cart-service, order-service, comment-rate-service, recommender-ai-service             |
| gateway                | 8005 | web controller       | template/view mapping  | Session, Form DTO                                       | sqlite (local)    | customer-service, book-service, cart-service, order-service, comment-rate-service, recommender-ai-service, staff-service |

### 9.3 Bang mapping service va database

| Service                | DB_NAME           |
| ---------------------- | ----------------- |
| customer-service       | customer_db       |
| book-service           | book_db           |
| cart-service           | cart_db           |
| order-service          | order_db          |
| ship-service           | ship_db           |
| pay-service            | pay_db            |
| staff-service          | staff_db          |
| comment-rate-service   | comment_rate_db   |
| catalog-service        | catalog_db        |
| recommender-ai-service | recommender_ai_db |
| manager-service        | manager_db        |
| api-gateway            | api_gateway_db    |
