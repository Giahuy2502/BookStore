# Monolithic Architecture - BookStore

## Mô tả

Ứng dụng BookStore được xây dựng theo kiến trúc Monolithic - toàn bộ chức năng nằm trong một ứng dụng Django duy nhất.

## Tính năng

### Khách Hàng (Customer)

- 👤 **Quản lý người dùng**: Đăng ký, đăng nhập, đăng xuất
- 📚 **Quản lý sách**: Xem danh sách sách, tìm kiếm sách, xem chi tiết sách
- ⭐ **Đánh giá & bình luận**: Thêm đánh giá sách, bình luận
- 🛒 **Giỏ hàng**: Thêm sách vào giỏ, xem giỏ hàng, xóa sản phẩm
- 🎯 **Gợi ý sách**: Nhận gợi ý sách dựa trên lịch sử mua hàng
- 💳 **Đặt hàng**: Tạo đơn hàng từ giỏ hàng
- 💰 **Thanh toán**: Chọn phương thức thanh toán (Credit Card, PayPal, Bank Transfer, COD)
- 🚚 **Giao hàng**: Chọn phương thức giao hàng (Standard, Express, Overnight, Local Pickup)
- 📦 **Lịch sử đơn hàng**: Xem lịch sử và trạng thái đơn hàng

### Nhân Viên (Employee)

- 📥 **Nhập sách**: Nhập sách mới vào kho
- 📋 **Quản lý kho**: Xem trạng thái hàng tồn kho
- 📊 **Lịch sử nhập xuất**: Theo dõi lịch sử nhập/xuất sách

### Quản Trị (Admin)

- 🔐 **Django Admin**: Quản lý toàn bộ hệ thống tại /admin/
- 📊 **Quản lý dữ liệu**: Khách hàng, sách, giỏ hàng, đơn hàng, thanh toán, giao hàng, nhân viên, kho

## Yêu cầu hệ thống

- Python 3.8+
- MySQL 8.0+
- pip (Python package manager)

## Cài đặt

### 1. Clone repository

```bash
git clone <repository-url>
cd assignment_01/monolith
```

### 2. Tạo môi trường ảo (khuyến nghị)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 4. Thiết lập MySQL Database

#### Tạo database

Mở MySQL command line hoặc MySQL Workbench và chạy:

```sql
CREATE DATABASE monolith_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### Cấu hình database connection

Mở file `bookstore/settings.py` và kiểm tra phần DATABASES:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'monolith_db',
        'USER': 'root',           # Thay đổi nếu cần
        'PASSWORD': '',  # Thay đổi thành password MySQL của bạn
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

**Lưu ý**: Thay đổi `PASSWORD` thành mật khẩu MySQL của bạn!

### 5. Chạy migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Tạo superuser (cho Django Admin)

```bash
python manage.py createsuperuser
```

Hoặc dùng script:

```bash
python create_admin.py
```

Nhập thông tin:

- Email: admin@bookstore.com
- Name: Admin
- Password: admin123 (hoặc mật khẩu của bạn)

### 7. Populate dữ liệu mẫu (sách)

```bash
python manage.py shell
```

Sau đó chạy các lệnh sau trong shell:

```python
from books.models import Book

books_data = [
    {'title': 'Clean Code', 'author': 'Robert C. Martin', 'price': 32.00, 'stock': 10},
    {'title': 'Design Patterns', 'author': 'Gang of Four', 'price': 45.00, 'stock': 8},
    {'title': 'The Pragmatic Programmer', 'author': 'Andrew Hunt', 'price': 40.00, 'stock': 12},
    {'title': 'Introduction to Algorithms', 'author': 'Thomas H. Cormen', 'price': 65.00, 'stock': 5},
    {'title': 'Head First Design Patterns', 'author': 'Eric Freeman', 'price': 38.00, 'stock': 15},
    {'title': 'Refactoring', 'author': 'Martin Fowler', 'price': 42.00, 'stock': 9},
    {'title': 'Python Crash Course', 'author': 'Eric Matthes', 'price': 30.00, 'stock': 20},
    {'title': 'Effective Python', 'author': 'Brett Slatkin', 'price': 35.00, 'stock': 11},
    {'title': 'JavaScript: The Good Parts', 'author': 'Douglas Crockford', 'price': 28.00, 'stock': 14},
    {'title': 'You Don\'t Know JS', 'author': 'Kyle Simpson', 'price': 25.00, 'stock': 18},
    {'title': 'Eloquent JavaScript', 'author': 'Marijn Haverbeke', 'price': 30.00, 'stock': 16},
    {'title': 'The Art of Computer Programming', 'author': 'Donald Knuth', 'price': 80.00, 'stock': 3},
]

for book in books_data:
    Book.objects.create(**book)

print("Created 12 books!")
exit()
```

### 8. Chạy server

```bash
python manage.py runserver 8000
```

## Sử dụng

### Web Application

Truy cập: **http://localhost:8000/**

#### Đăng ký tài khoản mới

1. Click "Đăng ký" trên trang chủ
2. Nhập thông tin: Name, Email, Password
3. Đăng nhập với tài khoản vừa tạo

#### Mua sách

1. Đăng nhập vào hệ thống
2. Click "Xem sách" để xem danh sách
3. Click "Thêm vào giỏ" để thêm sách
4. Click "Giỏ hàng" để xem các sản phẩm đã thêm

### Django Admin

Truy cập: **http://localhost:8000/admin/**

- Username/Email: admin@bookstore.com (hoặc superuser bạn tạo)
- Password: (password bạn đã đặt)

Quản lý:

- Customers (tài khoản người dùng)
- Books (sách)
- Carts (giỏ hàng)
- Cart Items (các sản phẩm trong giỏ)

## Cấu trúc thư mục

```
monolith/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── create_admin.py          # Script tạo admin user
├── bookstore/               # Django project settings
│   ├── settings.py          # Cấu hình chính
│   ├── urls.py              # URL routing chính
│   └── wsgi.py              # WSGI config
├── accounts/                # App quản lý người dùng
│   ├── models.py            # Customer model
│   ├── views.py             # Register/Login views
│   ├── urls.py              # Account URLs
│   └── admin.py             # Admin config
├── books/                   # App quản lý sách
│   ├── models.py            # Book, Category, Rating models
│   ├── views.py             # Book list/detail/rating views
│   ├── urls.py              # Book URLs
│   └── admin.py             # Admin config
├── cart/                    # App quản lý giỏ hàng
│   ├── models.py            # Cart, CartItem models
│   ├── views.py             # Cart views
│   ├── urls.py              # Cart URLs
│   └── admin.py             # Admin config
├── orders/                  # App quản lý đơn hàng
│   ├── models.py            # Order, OrderItem, Payment, Shipping models
│   ├── views.py             # Order checkout & history views
│   ├── urls.py              # Order URLs
│   └── admin.py             # Admin config
├── employees/               # App quản lý nhân viên
│   ├── models.py            # Employee, WarehouseLog models
│   ├── views.py             # Employee warehouse views
│   ├── urls.py              # Employee URLs
│   └── admin.py             # Admin config
├── warehouse/               # App quản lý kho
│   ├── models.py            # BookInventory, ImportRecord, StockAdjustment models
│   ├── admin.py             # Admin config
│   └── urls.py              # Warehouse URLs
└── templates/               # HTML templates
    ├── base.html            # Base template
    ├── home.html            # Trang chủ
    ├── login.html           # Đăng nhập
    ├── register.html        # Đăng ký
    ├── books.html           # Danh sách sách
    ├── cart.html            # Giỏ hàng
    └── orders/              # Order templates
        ├── checkout.html    # Thanh toán
        └── order_detail.html # Chi tiết đơn hàng
```

## Models

### Customer (accounts/models.py)

- **email**: EmailField (unique, primary key for login)
- **name**: CharField
- **password**: CharField (hashed)

### Category (books/models.py)

- **name**: CharField
- **description**: TextField

### Book (books/models.py)

- **title**: CharField
- **author**: CharField
- **description**: TextField
- **price**: DecimalField
- **stock**: IntegerField
- **category**: ForeignKey to Category
- **isbn**: CharField (unique, optional)
- **published_date**: DateField
- **created_at**: DateTimeField (auto)
- **updated_at**: DateTimeField (auto)

### Rating (books/models.py)

- **book**: ForeignKey to Book
- **customer**: ForeignKey to Customer
- **rating**: IntegerField (1-5 stars)
- **review_text**: TextField
- **created_at**: DateTimeField (auto)

### Cart (cart/models.py)

- **customer**: ForeignKey to Customer

### CartItem (cart/models.py)

- **cart**: ForeignKey to Cart
- **book**: ForeignKey to Book
- **quantity**: IntegerField

### Order (orders/models.py)

- **customer**: ForeignKey to Customer
- **status**: CharField (pending, processing, shipped, delivered, cancelled)
- **total_price**: DecimalField
- **created_at**: DateTimeField (auto)

### OrderItem (orders/models.py)

- **order**: ForeignKey to Order
- **book**: ForeignKey to Book
- **quantity**: IntegerField
- **price**: DecimalField

### Payment (orders/models.py)

- **order**: OneToOneField to Order
- **payment_method**: CharField (credit_card, debit_card, paypal, bank_transfer, cash_on_delivery)
- **status**: CharField (pending, completed, failed, refunded)
- **amount**: DecimalField
- **transaction_id**: CharField

### Shipping (orders/models.py)

- **order**: OneToOneField to Order
- **shipping_method**: CharField (standard, express, overnight, local_pickup)
- **status**: CharField (pending, processing, shipped, in_transit, delivered, failed)
- **shipping_address**: TextField
- **shipping_cost**: DecimalField
- **tracking_number**: CharField
- **estimated_delivery**: DateField
- **actual_delivery**: DateField

### Employee (employees/models.py)

- **name**: CharField
- **email**: EmailField (unique)
- **phone**: CharField
- **role**: CharField (warehouse_staff, manager, admin)
- **salary**: DecimalField
- **hire_date**: DateField
- **is_active**: BooleanField

### WarehouseLog (employees/models.py)

- **employee**: ForeignKey to Employee
- **book**: ForeignKey to Book
- **action**: CharField (import, export, adjust, damage)
- **quantity**: IntegerField
- **notes**: TextField

### BookInventory (warehouse/models.py)

- **book**: OneToOneField to Book
- **location**: ForeignKey to WarehouseLocation
- **quantity_on_hand**: IntegerField
- **reorder_level**: IntegerField
- **last_counted**: DateTimeField

### ImportRecord (warehouse/models.py)

- **book**: ForeignKey to Book
- **employee**: ForeignKey to Employee
- **quantity**: IntegerField
- **unit_cost**: DecimalField
- **total_cost**: DecimalField
- **supplier**: CharField
- **import_date**: DateField

### WarehouseLocation (warehouse/models.py)

- **zone**: CharField
- **shelf**: CharField
- **position**: CharField
- **capacity**: IntegerField

## URLs

### Web Interface

#### Accounts

- `/accounts/register/` - Đăng ký
- `/accounts/login/` - Đăng nhập
- `/accounts/logout/` - Đăng xuất

#### Books

- `/books/` - Danh sách sách (hỗ trợ search: `?q=search_term`)
- `/books/` - Lọc theo danh mục: `?category=category_name`
- `/books/` - Sắp xếp: `?sort=title|price_low|price_high|newest|rating`
- `/books/<book_id>/` - Chi tiết sách
- `/books/<book_id>/rating/` - Thêm đánh giá sách
- `/books/recommendations/` - Gợi ý sách

#### Cart

- `/cart/` - Xem giỏ hàng
- `/cart/add/<book_id>/` - Thêm sách vào giỏ
- `/cart/remove/<item_id>/` - Xóa sản phẩm khỏi giỏ
- `/cart/update/<item_id>/` - Cập nhật số lượng

#### Orders

- `/orders/checkout/` - Trang thanh toán
- `/orders/place/` - Đặt hàng (POST)
- `/orders/<order_id>/` - Chi tiết đơn hàng
- `/orders/history/` - Lịch sử đơn hàng
- `/orders/<order_id>/payment/` - Xác nhận thanh toán

#### Employees

- `/employees/import/` - Form nhập sách
- `/employees/import/save/` - Lưu nhập sách (POST)
- `/employees/logs/` - Lịch sử nhập/xuất
- `/employees/inventory/` - Trạng thái kho

#### Admin

- `/admin/` - Django Admin

## Troubleshooting

### Lỗi kết nối MySQL

```
django.db.utils.OperationalError: (2003, "Can't connect to MySQL server")
```

**Giải quyết:**

- Kiểm tra MySQL đã chạy: `mysql -u root -p`
- Kiểm tra password trong `settings.py`
- Kiểm tra database đã tạo: `SHOW DATABASES;`

### Lỗi "No module named 'pymysql'"

```bash
pip install pymysql
```

### Reset database

```bash
# Drop và recreate database
python -c "import pymysql; conn = pymysql.connect(user='root', host='localhost'); cursor = conn.cursor(); cursor.execute('DROP DATABASE IF EXISTS monolith_db'); cursor.execute('CREATE DATABASE monolith_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci'); cursor.close(); conn.close()"

# Run migrations
python manage.py migrate
```

## Technology Stack

- **Framework**: Django 5.2.10
- **Database**: MySQL 8.0
- **ORM**: Django ORM
- **Template Engine**: Django Templates
- **Authentication**: Django AbstractBaseUser

## Đặc điểm Monolithic Architecture

- ✅ Đơn giản, dễ phát triển
- ✅ Dễ deploy (1 ứng dụng duy nhất)
- ✅ Dễ debug và test
- ✅ Hiệu suất cao (không có network latency giữa các module)
- ⚠️ Khó scale (phải scale toàn bộ ứng dụng)
- ⚠️ Tight coupling giữa các module
- ⚠️ Khó áp dụng công nghệ mới cho từng phần riêng

## Ghi Chú Về Các Tính Năng Mới

### 1. Tìm Kiếm Sách

- Tìm kiếm theo tiêu đề, tác giả, hoặc mô tả
- URL: `/books/?q=search_term`

### 2. Lọc & Sắp Xếp

- Lọc theo danh mục: `/books/?category=category_name`
- Sắp xếp: theo tiêu đề, giá (thấp/cao), mới nhất, hoặc rating cao nhất

### 3. Đánh Giá & Bình Luận

- Khách hàng có thể đánh giá sách (1-5 sao)
- Viết bình luận đánh giá
- Xem các đánh giá từ khách hàng khác
- Tính trung bình rating của sách

### 4. Gợi Ý Sách (Recommendations)

- Gợi ý dựa trên lịch sử mua hàng của khách hàng
- Nếu chưa có lịch sử, hiển thị những sách được đánh giá cao nhất
- URL: `/books/recommendations/`

### 5. Đặt Hàng & Thanh Toán

- Kiểm tra giỏ hàng và thanh toán qua `/orders/checkout/`
- Chọn phương thức thanh toán: Credit Card, Debit Card, PayPal, Bank Transfer, COD
- Chọn phương thức giao hàng với chi phí khác nhau

### 6. Giao Hàng

- Theo dõi trạng thái giao hàng (pending, processing, shipped, in_transit, delivered, failed)
- Xem tracking number và thời gian dự kiến giao
- Ghi nhận thời gian giao hàng thực tế

### 7. Quản Lý Kho (Warehouse)

- Nhân viên có thể nhập sách vào kho tại `/employees/import/`
- Xem lịch sử nhập/xuất sách tại `/employees/logs/`
- Xem trạng thái kho và cảnh báo hàng còn lại ít tại `/employees/inventory/`

### 8. Admin Dashboard

- Quản lý tất cả khách hàng, sách, đơn hàng, thanh toán, giao hàng
- Quản lý nhân viên và lịch sử kho
- Xem danh sách ratings và reviews

## Hướng Dẫn Sử Dụng Các Tính Năng Mới

### Khách Hàng

#### Tìm Kiếm Sách

1. Truy cập `/books/`
2. Sử dụng ô tìm kiếm hoặc URL params: `?q=python`

#### Đánh Giá Sách

1. Xem chi tiết sách: `/books/<book_id>/`
2. Scroll xuống phần "Add Rating"
3. Chọn số sao và viết bình luận
4. Click "Submit Rating"

#### Mua Hàng Hoàn Chỉnh

1. Xem danh sách sách: `/books/`
2. Click "Add to Cart" cho các sách muốn mua
3. Truy cập `/cart/` để xem giỏ
4. Click "Checkout" để thanh toán
5. Chọn phương thức thanh toán
6. Chọn phương thức giao hàng
7. Nhập địa chỉ giao hàng
8. Click "Place Order"
9. Xem lịch sử đơn hàng tại `/orders/history/`

### Nhân Viên

#### Nhập Sách vào Kho

1. Truy cập `/employees/import/`
2. Chọn sách từ danh sách
3. Nhập số lượng
4. Nhập giá mỗi quyển
5. Nhập nhà cung cấp
6. Nhập ghi chú (tùy chọn)
7. Click "Import"

#### Xem Lịch Sử Nhập/Xuất

1. Truy cập `/employees/logs/`
2. Xem tất cả hoạt động nhập/xuất/điều chỉnh kho

#### Xem Trạng Thái Kho

1. Truy cập `/employees/inventory/`
2. Xem số lượng của từng sách
3. Xem cảnh báo hàng còn lại ít (< 10 quyển)

## License

MIT License
