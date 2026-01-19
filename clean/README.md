# Clean Architecture - BookStore

## Mô tả

Ứng dụng BookStore được xây dựng theo kiến trúc Clean Architecture với phân tách rõ ràng các layer: Domain, Use Cases, Interfaces, Infrastructure, Framework.

## Tính năng

- 👤 **Quản lý người dùng**: Đăng ký, đăng nhập, đăng xuất
- 📚 **Quản lý sách**: Xem danh sách sách, chi tiết sách
- 🛒 **Giỏ hàng**: Thêm sách vào giỏ, xem giỏ hàng, cập nhật, xóa sản phẩm
- 🔐 **Django Admin**: Quản trị hệ thống qua /admin/

## Yêu cầu hệ thống

- Python 3.8+
- MySQL 8.0+
- pip (Python package manager)

## Kiến trúc Clean Architecture

```
┌─────────────────────────────────────────┐
│         Framework (Django)              │  ← Web UI, Views, Templates
├─────────────────────────────────────────┤
│      Infrastructure (Repository)        │  ← Django ORM, Database
├─────────────────────────────────────────┤
│      Interfaces (Abstract)              │  ← Repository Interfaces
├─────────────────────────────────────────┤
│      Use Cases (Business Logic)         │  ← Application Logic
├─────────────────────────────────────────┤
│      Domain (Entities)                  │  ← Pure Python Objects
└─────────────────────────────────────────┘
```

### Layer Responsibilities

**Domain Layer** (`domain/entities.py`)

- Các entity thuần túy (dataclasses)
- Không phụ thuộc bất kỳ framework nào
- Entities: Customer, Book, Cart, CartItem

**Use Cases Layer** (`usecases/`)

- Business logic của ứng dụng
- Độc lập với framework và database
- Use Cases: RegisterCustomer, Login, AddToCart, ViewCart...

**Interfaces Layer** (`interfaces/repositories.py`)

- Abstract base classes (ABC)
- Định nghĩa contracts cho repositories
- CustomerRepository, BookRepository, CartRepository

**Infrastructure Layer** (`infrastructure/`)

- Implementations cụ thể của repositories
- Django ORM models và repositories
- Tương tác với database

**Framework Layer** (`framework/`)

- Django web application
- Views, URLs, Templates
- Gọi use cases và truyền repositories

## Cài đặt

### 1. Clone repository

```bash
git clone <repository-url>
cd assignment_01/clean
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
CREATE DATABASE clean_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### Cấu hình database connection

Mở file `framework/bookstore_clean/settings.py` và kiểm tra phần DATABASES:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'clean_db',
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
cd framework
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
from infrastructure.django_models import BookModel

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
    BookModel.objects.create(**book)

print("Created 12 books!")
exit()
```

### 8. Chạy server

```bash
python manage.py runserver 8001
```

## Sử dụng

### Web Application

Truy cập: **http://localhost:8001/**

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

Truy cập: **http://localhost:8001/admin/**

- Username/Email: admin@bookstore.com (hoặc superuser bạn tạo)
- Password: (password bạn đã đặt)

Quản lý:

- Customers
- Books
- Carts
- Cart Items

## Cấu trúc thư mục

```
clean/
├── domain/                       # Domain Layer
│   ├── __init__.py
│   └── entities.py               # Pure Python entities (Customer, Book, Cart)
│
├── usecases/                     # Use Cases Layer
│   ├── __init__.py
│   ├── customer_usecases.py      # RegisterCustomer, Login
│   └── book_usecases.py          # (future: book operations)
│
├── interfaces/                   # Interfaces Layer
│   ├── __init__.py
│   └── repositories.py           # ABC Repository interfaces
│
├── infrastructure/               # Infrastructure Layer
│   ├── __init__.py
│   ├── django_models.py          # Django ORM models
│   └── django_repositories.py    # Repository implementations
│
└── framework/                    # Framework Layer
    ├── manage.py
    ├── bookstore_clean/          # Django project
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    ├── web/                      # Django app
    │   ├── views.py              # Views calling use cases
    │   ├── urls.py
    │   └── admin.py              # Django admin
    └── templates/                # HTML templates
        ├── base.html
        ├── home.html
        ├── login.html
        ├── register.html
        ├── books.html
        └── cart.html
```

## Clean Architecture Principles

### 1. Dependency Rule

Các dependencies chỉ đi vào trong, không bao giờ đi ra ngoài:

- Framework → Infrastructure → Interfaces → Use Cases → Domain
- Domain không biết gì về các layer bên ngoài
- Use Cases không biết gì về database hay framework

### 2. Entities (Domain Layer)

```python
@dataclass
class Customer:
    id: Optional[int]
    name: str
    email: str
    password_hash: str
```

- Pure Python objects
- Không phụ thuộc Django, MySQL hay bất kỳ thư viện nào

### 3. Use Cases (Business Logic)

```python
class RegisterCustomerUseCase:
    def __init__(self, customer_repo: CustomerRepository):
        self.customer_repo = customer_repo

    def execute(self, name: str, email: str, password: str) -> Customer:
        # Business logic here
        return customer
```

- Nhận repository qua dependency injection
- Có thể test độc lập với database

### 4. Repository Pattern

```python
# Interface (ABC)
class CustomerRepository(ABC):
    @abstractmethod
    def create(self, customer: Customer) -> Customer:
        pass

# Implementation (Django)
class DjangoCustomerRepository(CustomerRepository):
    def create(self, customer: Customer) -> Customer:
        # Django ORM implementation
```

### 5. Framework Layer (Django Views)

```python
def register(request):
    repo = DjangoCustomerRepository()
    use_case = RegisterCustomerUseCase(repo)
    customer = use_case.execute(name, email, password)
    # ...
```

## Ưu điểm Clean Architecture

✅ **Testability**: Có thể test business logic mà không cần database
✅ **Independence**: Domain và Use Cases độc lập với framework
✅ **Flexibility**: Dễ thay đổi framework hoặc database
✅ **Maintainability**: Code rõ ràng, dễ bảo trì
✅ **Scalability**: Dễ mở rộng và thêm features mới

## So sánh với Monolithic

| Aspect          | Monolithic                    | Clean Architecture   |
| --------------- | ----------------------------- | -------------------- |
| Coupling        | Tight coupling                | Loose coupling       |
| Testability     | Khó test logic riêng          | Dễ test từng layer   |
| Dependencies    | Framework phụ thuộc trực tiếp | Dependency Inversion |
| Maintainability | Khó khi project lớn           | Dễ maintain          |
| Learning curve  | Dễ học                        | Phức tạp hơn         |

## Dependencies

```
Django==5.2.10
mysqlclient==2.2.8
```

## Troubleshooting

### Lỗi import modules

Nếu gặp lỗi "No module named 'domain'" khi chạy Django:

```bash
# Thêm parent directory vào PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:/path/to/clean"  # Linux/Mac
set PYTHONPATH=%PYTHONPATH%;C:\path\to\clean     # Windows
```

Hoặc trong `framework/manage.py` đã có:

```python
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
```

### Lỗi kết nối MySQL

Kiểm tra password trong `framework/bookstore_clean/settings.py`

### Reset database

```bash
cd framework
python manage.py flush
python manage.py migrate
```

## Technology Stack

- **Framework**: Django 5.2.10
- **Database**: MySQL 8.0
- **Architecture Pattern**: Clean Architecture
- **Design Patterns**: Repository Pattern, Dependency Injection

## References

- [The Clean Architecture - Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Domain-Driven Design](https://en.wikipedia.org/wiki/Domain-driven_design)

## License

MIT License
