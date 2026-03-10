import requests
import os
from django.shortcuts import render, redirect
from django.contrib import messages

# Service URLs
CUSTOMER_SERVICE = os.getenv('CUSTOMER_SERVICE_URL', 'http://localhost:8002/api/customers')
BOOK_SERVICE = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')
CART_SERVICE = os.getenv('CART_SERVICE_URL', 'http://localhost:8004/api/carts')
ORDER_SERVICE = os.getenv('ORDER_SERVICE_URL', 'http://localhost:8006/api/orders')
COMMENT_RATE_SERVICE = os.getenv('COMMENT_RATE_SERVICE_URL', 'http://localhost:8010/api/ratings')
RECOMMENDER_SERVICE = os.getenv('RECOMMENDER_SERVICE_URL', 'http://localhost:8012/api/recommender')
STAFF_SERVICE = os.getenv('STAFF_SERVICE_URL', 'http://localhost:8009/api/staff')


def _require_staff_session(request):
    if 'staff_id' not in request.session:
        messages.warning(request, 'Vui lòng đăng nhập tài khoản nhân viên.')
        return False
    return True


def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        data = {
            'name': request.POST['name'],
            'email': request.POST['email'],
            'password': request.POST['password']
        }
        try:
            response = requests.post(f'{CUSTOMER_SERVICE}/register/', json=data)
            if response.status_code == 201:
                messages.success(request, 'Đăng ký thành công! Vui lòng đăng nhập.')
                return redirect('login')
            else:
                messages.error(request, 'Đăng ký thất bại!')
        except Exception as e:
            messages.error(request, f'Lỗi kết nối: {str(e)}')
    
    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        data = {
            'email': request.POST['email'],
            'password': request.POST['password']
        }
        try:
            response = requests.post(f'{CUSTOMER_SERVICE}/login/', json=data)
            if response.status_code == 200:
                user_data = response.json()
                request.session['user_id'] = user_data['id']
                request.session['user_name'] = user_data['name']
                request.session['user_email'] = user_data['email']
                messages.success(request, f'Chào mừng {user_data["name"]}!')
                return redirect('books')
            else:
                messages.error(request, 'Email hoặc mật khẩu không đúng!')
        except Exception as e:
            messages.error(request, f'Lỗi kết nối: {str(e)}')
    
    return render(request, 'login.html')


def logout_view(request):
    request.session.flush()
    messages.success(request, 'Đã đăng xuất!')
    return redirect('home')


def staff_login(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        if not email:
            messages.error(request, 'Vui lòng nhập email nhân viên.')
            return render(request, 'staff_login.html')

        try:
            response = requests.get(f'{STAFF_SERVICE}/staff/', timeout=6)
            if response.status_code != 200:
                messages.error(request, 'Không thể xác thực nhân viên lúc này.')
                return render(request, 'staff_login.html')

            staff_members = response.json()
            staff_user = next(
                (staff for staff in staff_members if staff.get('email', '').lower() == email and staff.get('is_active', False)),
                None,
            )

            if not staff_user:
                messages.error(request, 'Email này không phải tài khoản nhân viên hợp lệ.')
                return render(request, 'staff_login.html')

            request.session['staff_id'] = staff_user['id']
            request.session['staff_name'] = staff_user['name']
            request.session['staff_email'] = staff_user['email']
            messages.success(request, f"Xin chào nhân viên {staff_user['name']}!")
            return redirect('staff_books')
        except Exception as e:
            messages.error(request, f'Lỗi kết nối staff-service: {str(e)}')

    return render(request, 'staff_login.html')


def staff_logout(request):
    for key in ['staff_id', 'staff_name', 'staff_email']:
        if key in request.session:
            del request.session[key]
    messages.success(request, 'Đã đăng xuất nhân viên.')
    return redirect('home')


def staff_books(request):
    if not _require_staff_session(request):
        return redirect('staff_login')

    query = request.GET.get('q', '').strip()
    books_list = []

    if request.method == 'POST':
        payload = {
            'title': request.POST.get('title', '').strip(),
            'author': request.POST.get('author', '').strip(),
            'category': request.POST.get('category', '').strip(),
            'price': request.POST.get('price', '0').strip(),
            'stock': request.POST.get('stock', '0').strip(),
        }

        if not payload['title'] or not payload['author'] or not payload['category']:
            messages.error(request, 'Tên sách, tác giả và thể loại là bắt buộc.')
        else:
            try:
                create_response = requests.post(f'{STAFF_SERVICE}/books/', json=payload, timeout=6)
                if create_response.status_code == 201:
                    messages.success(request, 'Đã thêm sách mới thành công.')
                    return redirect('staff_books')
                error_data = create_response.json() if create_response.content else {}
                messages.error(request, f"Thêm sách thất bại: {error_data}")
            except Exception as e:
                messages.error(request, f'Lỗi khi thêm sách: {str(e)}')

    try:
        params = {'q': query} if query else None
        response = requests.get(f'{STAFF_SERVICE}/books/', params=params, timeout=6)
        if response.status_code == 200:
            books_list = response.json()
        else:
            messages.error(request, 'Không thể tải danh sách sách cho nhân viên.')
    except Exception as e:
        messages.error(request, f'Lỗi khi tải danh sách sách: {str(e)}')

    return render(request, 'staff_books.html', {'books': books_list, 'query': query})


def staff_book_edit(request, book_id):
    if not _require_staff_session(request):
        return redirect('staff_login')

    if request.method == 'POST':
        payload = {
            'title': request.POST.get('title', '').strip(),
            'author': request.POST.get('author', '').strip(),
            'category': request.POST.get('category', '').strip(),
            'price': request.POST.get('price', '0').strip(),
            'stock': request.POST.get('stock', '0').strip(),
        }

        try:
            update_response = requests.put(f'{STAFF_SERVICE}/books/{book_id}/', json=payload, timeout=6)
            if update_response.status_code == 200:
                messages.success(request, f'Đã cập nhật sách #{book_id}.')
                return redirect('staff_books')
            error_data = update_response.json() if update_response.content else {}
            messages.error(request, f"Cập nhật thất bại: {error_data}")
        except Exception as e:
            messages.error(request, f'Lỗi khi cập nhật sách: {str(e)}')

    try:
        response = requests.get(f'{STAFF_SERVICE}/books/{book_id}/', timeout=6)
        if response.status_code != 200:
            messages.error(request, 'Không tìm thấy sách cần chỉnh sửa.')
            return redirect('staff_books')
        book = response.json()
    except Exception as e:
        messages.error(request, f'Lỗi khi tải sách: {str(e)}')
        return redirect('staff_books')

    return render(request, 'staff_book_form.html', {'book': book, 'is_edit': True})


def staff_book_delete(request, book_id):
    if not _require_staff_session(request):
        return redirect('staff_login')

    if request.method == 'POST':
        try:
            delete_response = requests.delete(f'{STAFF_SERVICE}/books/{book_id}/', timeout=6)
            if delete_response.status_code == 204:
                messages.success(request, f'Đã xóa sách #{book_id}.')
            else:
                messages.error(request, 'Xóa sách thất bại.')
        except Exception as e:
            messages.error(request, f'Lỗi khi xóa sách: {str(e)}')
    return redirect('staff_books')


def books(request):
    if 'user_id' not in request.session:
        messages.warning(request, 'Vui lòng đăng nhập!')
        return redirect('login')

    recommendations = []
    query = request.GET.get('q', '').strip()
    try:
        params = {'q': query} if query else None
        response = requests.get(f'{BOOK_SERVICE}/', params=params)
        books_list = response.json() if response.status_code == 200 else []
        rec_response = requests.get(f'{RECOMMENDER_SERVICE}/{request.session["user_id"]}/')
        if rec_response.status_code == 200:
            recommendations = rec_response.json().get('recommendations', [])
    except Exception as e:
        books_list = []
        messages.error(request, f'Không thể tải danh sách sách: {str(e)}')

    return render(request, 'books.html', {
        'books': books_list,
        'recommendations': recommendations,
        'query': query,
    })


def book_detail(request, book_id):
    if 'user_id' not in request.session:
        return redirect('login')

    book = None
    ratings = []
    avg_rating = 0
    try:
        book_response = requests.get(f'{BOOK_SERVICE}/{book_id}/')
        if book_response.status_code == 200:
            book = book_response.json()
        else:
            messages.error(request, 'Không tìm thấy sách.')
            return redirect('books')

        ratings_response = requests.get(f'{COMMENT_RATE_SERVICE}/', params={'book_id': book_id})
        if ratings_response.status_code == 200:
            ratings = ratings_response.json()
            if ratings:
                avg_rating = round(sum(int(r.get('rating', 0)) for r in ratings) / len(ratings), 2)
    except Exception as e:
        messages.error(request, f'Lỗi khi tải chi tiết sách: {str(e)}')
        return redirect('books')

    return render(request, 'book_detail.html', {
        'book': book,
        'ratings': ratings,
        'avg_rating': avg_rating,
    })


def add_to_cart(request, book_id):
    if 'user_id' not in request.session:
        return redirect('login')
    
    customer_id = request.session['user_id']
    data = {
        'book_id': book_id,
        'quantity': int(request.POST.get('quantity', 1))
    }
    
    try:
        response = requests.post(f'{CART_SERVICE}/{customer_id}/', json=data)
        if response.status_code == 201:
            messages.success(request, 'Đã thêm sách vào giỏ hàng!')
        else:
            messages.error(request, 'Không thể thêm vào giỏ hàng!')
    except Exception as e:
        messages.error(request, f'Lỗi: {str(e)}')
    
    return redirect('books')


def cart_view(request):
    if 'user_id' not in request.session:
        return redirect('login')

    customer_id = request.session['user_id']
    cart_items = []
    total_price = 0

    try:
        cart_response = requests.get(f'{CART_SERVICE}/{customer_id}/')
        if cart_response.status_code == 200:
            cart_data = cart_response.json()

            for item in cart_data.get('items', []):
                book_response = requests.get(f'{BOOK_SERVICE}/{item["book_id"]}/')
                if book_response.status_code == 200:
                    book = book_response.json()
                    item_total = float(book['price']) * item['quantity']
                    cart_items.append({
                        'id': item['id'],
                        'book': book,
                        'quantity': item['quantity'],
                        'total': item_total
                    })
                    total_price += item_total
    except Exception as e:
        messages.error(request, f'Lỗi khi tải giỏ hàng: {str(e)}')

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })


def remove_from_cart(request, item_id):
    if request.method == 'POST':
        try:
            response = requests.delete(f'{CART_SERVICE}/items/{item_id}/')
            if response.status_code == 200:
                messages.success(request, 'Đã xóa sách khỏi giỏ hàng!')
            else:
                messages.error(request, 'Không thể xóa!')
        except Exception as e:
            messages.error(request, f'Lỗi: {str(e)}')
    
    return redirect('cart')


def update_cart_item(request, item_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity < 1:
            quantity = 1
        data = {'quantity': quantity}
        try:
            response = requests.put(f'{CART_SERVICE}/items/{item_id}/update/', json=data)
            if response.status_code == 200:
                messages.success(request, 'Đã cập nhật số lượng!')
            else:
                messages.error(request, 'Không thể cập nhật!')
        except Exception as e:
            messages.error(request, f'Lỗi: {str(e)}')

    return redirect('cart')


def place_order(request):
    if 'user_id' not in request.session:
        return redirect('login')

    if request.method != 'POST':
        return redirect('cart')

    customer_id = request.session['user_id']
    payment_method = request.POST.get('payment_method', 'cod')
    shipping_method = request.POST.get('shipping_method', 'standard')
    shipping_address = request.POST.get('shipping_address', '').strip()

    if not shipping_address:
        messages.error(request, 'Vui lòng nhập địa chỉ giao hàng.')
        return redirect('cart')

    try:
        cart_response = requests.get(f'{CART_SERVICE}/{customer_id}/')
        if cart_response.status_code != 200:
            messages.error(request, 'Không thể lấy dữ liệu giỏ hàng.')
            return redirect('cart')

        cart_data = cart_response.json()
        cart_items = cart_data.get('items', [])
        if not cart_items:
            messages.error(request, 'Giỏ hàng đang trống.')
            return redirect('cart')

        payload = {
            'customer_id': customer_id,
            'items': [{'book_id': item['book_id'], 'quantity': item['quantity']} for item in cart_items],
            'payment_method': payment_method,
            'shipping_method': shipping_method,
            'shipping_address': shipping_address,
        }

        order_response = requests.post(f'{ORDER_SERVICE}/place/', json=payload)
        if order_response.status_code == 201:
            for item in cart_items:
                requests.delete(f'{CART_SERVICE}/items/{item["id"]}/')
            messages.success(request, 'Đặt hàng thành công!')
            return redirect('orders_history')

        try:
            error_data = order_response.json()
            messages.error(request, f"Đặt hàng thất bại: {error_data.get('error', 'Không xác định')}")
        except Exception:
            messages.error(request, 'Đặt hàng thất bại.')
    except Exception as e:
        messages.error(request, f'Lỗi khi đặt hàng: {str(e)}')

    return redirect('cart')


def orders_history(request):
    if 'user_id' not in request.session:
        return redirect('login')

    customer_id = request.session['user_id']
    orders = []
    try:
        response = requests.get(f'{ORDER_SERVICE}/customer/{customer_id}/')
        if response.status_code == 200:
            orders = response.json()
    except Exception as e:
        messages.error(request, f'Lỗi khi tải lịch sử đơn hàng: {str(e)}')

    return render(request, 'orders.html', {'orders': orders})


def submit_rating(request, book_id):
    if 'user_id' not in request.session:
        return redirect('login')

    if request.method != 'POST':
        return redirect('books')

    rating = int(request.POST.get('rating', 5))
    review_text = request.POST.get('review_text', '').strip()
    if rating < 1:
        rating = 1
    if rating > 5:
        rating = 5

    payload = {
        'book_id': book_id,
        'customer_id': request.session['user_id'],
        'rating': rating,
        'review_text': review_text,
    }

    try:
        response = requests.post(f'{COMMENT_RATE_SERVICE}/', json=payload)
        if response.status_code == 201:
            messages.success(request, 'Đánh giá sách thành công!')
        else:
            messages.error(request, 'Không thể gửi đánh giá.')
    except Exception as e:
        messages.error(request, f'Lỗi khi gửi đánh giá: {str(e)}')

    return redirect('books')

