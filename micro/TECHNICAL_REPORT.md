# 5. Technical Report

## 5.1. Tong Quan Du An

Du an Bookstore Microservice System trong thu muc micro la he thong nha sach truc tuyen duoc tach thanh nhieu Django microservices, trien khai bang Docker Compose, giao tiep voi nhau qua REST HTTP.

He thong gom 12 API services chuyen biet (customer, book, cart, order, pay, ship, staff, comment-rate, catalog, recommender-ai, manager, api-gateway) va 1 web gateway de render giao dien nguoi dung. Tong cong la 13 services ung dung, van hanh tren mot MySQL container trung tam nhung moi service su dung schema DB rieng.

Kien truc nay giup phan tach ro trach nhiem nghiep vu, tang kha nang scale theo tung thanh phan, va giam anh huong lan nhau khi bao tri.

## 5.2. Diem Nhan Kien Truc va Ky Thuat (Key Highlights)

- Kien truc Microservices theo domain
  - Moi service phu trach mot bounded context rieng: Customer, Book, Cart, Order, Payment, Shipment, Review, Recommender, Staff, Manager.
  - API Gateway (port 8014) dong vai tro facade cho client REST.
  - Web Gateway (port 8005) dong vai tro BFF cho giao dien template.

- Giao tiep phan tan theo REST dong bo
  - Service-to-service call duoc thuc hien bang HTTP (thu vien requests), ket hop timeout de han che treo request.
  - Cac luong nghiep vu chinh (register, cart, place order, rating, recommendation) duoc ket noi xuyen service qua API.
  - Hien trang: chua bat RabbitMQ/Event-Driven trong docker-compose, nen luong xu ly hien tai la synchronous orchestration.

- Mo hinh dat hang theo orchestration tai Order Service
  - Luong xu ly checkout: validate ton kho sach -> tao order -> tru stock -> tao payment -> tao shipment.
  - Trang thai order duoc chot thanh processing hoac failed dua tren ket qua payment va shipment.
  - Day la mo hinh orchestration don gian cho distributed flow; chua co compensation rollback day du theo Saga pattern.

- Phan tach du lieu theo service
  - Moi service su dung DB_NAME rieng (customer_db, book_db, cart_db, order_db, ship_db, pay_db, staff_db, manager_db, catalog_db, comment_rate_db, recommender_ai_db, api_gateway_db).
  - Cach to chuc nay giam coupling o tang data va phu hop nguyen tac database-per-service.

- Bao mat va quan ly phien
  - Customer password duoc bam qua co che set_password cua Django (PBKDF2 mac dinh).
  - Web gateway su dung session cho login user/staff.
  - Hien trang: chua co JWT middleware tap trung va chua co rate limiting toan he thong.

- Van hanh va trien khai
  - Tat ca services duoc container hoa va khoi dong dong bo bang docker compose up --build.
  - Cac service duoc cau hinh endpoint noi bo qua bien moi truong, de thay doi linh hoat theo moi truong deploy.

## 5.3. Cac Chuc Nang Da Hien Thuc

- Xac thuc va tai khoan khach hang
  - Dang ky/dang nhap customer qua customer-service.
  - Sau khi dang ky, he thong tu dong goi cart-service de khoi tao gio hang.

- Nghiep vu mua sam
  - Xem danh sach sach, tim kiem sach theo tu khoa, xem chi tiet sach.
  - Them, xoa, cap nhat so luong item trong gio hang.

- Xu ly dat hang, thanh toan, giao hang
  - Dat hang tu gio hang thong qua order-service.
  - Order-service phoi hop voi book-service, pay-service, ship-service de hoan tat checkout.
  - Theo doi lich su don hang theo customer.

- Tuong tac sau mua
  - Gui danh gia va review sach qua comment-rate-service.
  - Goi y sach ca nhan qua recommender-ai-service.

- Quan tri noi bo
  - Staff login va CRUD sach thong qua staff-service (proxy sang book-service).
  - Manager dashboard tong hop thong ke customer, book, order tu cac service lien quan.

## 5.4. Cong Nghe va Van Hanh

- Tech stack
  - Python 3.11
  - Django 5.x
  - Django REST Framework
  - Requests cho giao tiep service-to-service
  - MySQL 8 (container) + schema rieng cho tung service

- Deployment
  - He thong chay bang Docker Compose voi tong cong 14 containers: 13 app services (12 API services + 1 web gateway) va 1 MySQL container.
  - Moi service duoc migrate va runserver doc lap trong container rieng.

- Kiem thu
  - Moi app deu co test scaffold theo cau truc Django (tests.py).
  - Hien trang: chua co bo integration test tap trung kieu test_all.py trong thu muc micro.

- Danh gia muc do hoan thien kien truc
  - Da dat duoc: tach service theo domain, API gateway facade, web gateway BFF, checkout orchestration, database-per-service.
  - Chua day du so voi kien truc microservice nang cao: JWT tap trung, rate limiting, asynchronous messaging (RabbitMQ), Saga compensation rollback, health-check aggregator va metrics tap trung.
