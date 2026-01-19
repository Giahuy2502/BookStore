# Monolithic Architecture - BookStore

## Mô tả

Ứng dụng BookStore được xây dựng theo kiến trúc Monolithic - toàn bộ chức năng nằm trong một ứng dụng Django duy nhất.

## Tính năng

- 👤 **Quản lý người dùng**: Đăng ký, đăng nhập, đăng xuất
- 📚 **Quản lý sách**: Xem danh sách sách, chi tiết sách
- 🛒 **Giỏ hàng**: Thêm sách vào giỏ, xem giỏ hàng, xóa sản phẩm
- 🔐 **Django Admin**: Quản trị hệ thống qua /admin/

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

Nhập thông tin:

- Email: admin@bookstore.com
- Name: Admin
- Password: (tùy chọn)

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
│   ├── models.py            # Book model
│   ├── views.py             # Book list/detail views
│   ├── urls.py              # Book URLs
│   └── admin.py             # Admin config
├── cart/                    # App quản lý giỏ hàng
│   ├── models.py            # Cart, CartItem models
│   ├── views.py             # Cart views
│   ├── urls.py              # Cart URLs
│   └── admin.py             # Admin config
└── templates/               # HTML templates
    ├── base.html            # Base template
    ├── home.html            # Trang chủ
    ├── login.html           # Đăng nhập
    ├── register.html        # Đăng ký
    ├── books.html           # Danh sách sách
    └── cart.html            # Giỏ hàng
```

## Models

### Customer (accounts/models.py)

- **email**: EmailField (unique, primary key for login)
- **name**: CharField
- **password**: CharField (hashed)

### Book (books/models.py)

- **title**: CharField
- **author**: CharField
- **price**: DecimalField
- **stock**: IntegerField

### Cart (cart/models.py)

- **customer**: ForeignKey to Customer

### CartItem (cart/models.py)

- **cart**: ForeignKey to Cart
- **book**: ForeignKey to Book
- **quantity**: IntegerField

## URLs

### Web Interface

- `/` - Trang chủ
- `/accounts/register/` - Đăng ký
- `/accounts/login/` - Đăng nhập
- `/accounts/logout/` - Đăng xuất
- `/books/` - Danh sách sách
- `/cart/` - Giỏ hàng
- `/cart/add/<book_id>/` - Thêm sách vào giỏ
- `/cart/remove/<item_id>/` - Xóa sản phẩm khỏi giỏ
- `/cart/update/<item_id>/` - Cập nhật số lượng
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

### Lỗi "No module named 'MySQLdb'"

```bash
pip install mysqlclient
```

### Reset database

```bash
python manage.py flush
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

## License

MIT License
