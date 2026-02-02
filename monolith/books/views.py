from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q, Avg
from django.contrib import messages
from .models import Book, Rating, Category

def is_admin(user):
    """Check if user is admin"""
    return user.is_superuser or (hasattr(user, 'role') and user.role == 'admin')

@login_required
def book_list(request):
    """Display all books with optional search and filter"""
    books = Book.objects.all()
    search_query = request.GET.get('q', '')
    category_filter = request.GET.get('category', '')
    sort_by = request.GET.get('sort', 'title')
    
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    if category_filter:
        books = books.filter(category__name=category_filter)
    
    # Sort options
    if sort_by == 'price_low':
        books = books.order_by('price')
    elif sort_by == 'price_high':
        books = books.order_by('-price')
    elif sort_by == 'newest':
        books = books.order_by('-created_at')
    elif sort_by == 'rating':
        books = books.annotate(avg_rating=Avg('rating__rating')).order_by('-avg_rating')
    else:
        books = books.order_by('title')
    
    # Get unique categories for filter
    categories = Category.objects.all()
    
    context = {
        'books': books,
        'search_query': search_query,
        'categories': categories,
        'current_category': category_filter,
        'current_sort': sort_by,
    }
    return render(request, 'books/book_list.html', context)

@login_required
def book_detail(request, book_id):
    """Display book details and ratings"""
    book = get_object_or_404(Book, id=book_id)
    ratings = Rating.objects.filter(book=book)
    user_rating = None
    
    if request.user.is_authenticated:
        try:
            user_rating = Rating.objects.get(book=book, customer=request.user)
        except Rating.DoesNotExist:
            pass
    
    context = {
        'book': book,
        'ratings': ratings,
        'user_rating': user_rating,
        'ratings_count': ratings.count(),
    }
    return render(request, 'books/book_detail.html', context)

@login_required
def add_rating(request, book_id):
    """Add or update book rating"""
    if request.method != 'POST':
        return redirect('book_detail', book_id=book_id)
    
    book = get_object_or_404(Book, id=book_id)
    rating_value = request.POST.get('rating', '1')
    review_text = request.POST.get('review_text', '')
    
    try:
        rating_value = int(rating_value)
    except (ValueError, TypeError):
        rating_value = 1
    
    rating, created = Rating.objects.update_or_create(
        book=book,
        customer=request.user,
        defaults={
            'rating': rating_value,
            'review_text': review_text,
        }
    )
    
    action = 'Thêm' if created else 'Cập nhật'
    messages.success(request, f'{action} đánh giá thành công! ({rating_value} sao)')
    
    return redirect('book_detail', book_id=book_id)

@login_required
def recommendations(request):
    """Display recommended books based on customer's purchase history"""
    from orders.models import Order, OrderItem
    from django.db.models import F
    
    # Get customer's purchase history
    orders = Order.objects.filter(customer=request.user)
    purchased_books = OrderItem.objects.filter(order__in=orders).values_list('book_id', flat=True)
    
    if not purchased_books:
        # If no purchase history, show popular books (with newest books if no ratings)
        recommended_books = Book.objects.annotate(
            avg_rating=Avg('rating__rating')
        ).order_by('-avg_rating', '-created_at')[:12]
        is_personalized = False
    else:
        # Get books in same category as purchased books (excluding already purchased)
        purchased_categories = Book.objects.filter(
            id__in=purchased_books
        ).values_list('category_id', flat=True).distinct()
        
        recommended_books = Book.objects.filter(
            category__in=purchased_categories
        ).exclude(
            id__in=purchased_books
        ).annotate(
            avg_rating=Avg('rating__rating')
        ).order_by('-avg_rating', '-created_at')[:12]
        
        # If not enough books in same category, add popular books
        if recommended_books.count() < 12:
            additional_books = Book.objects.exclude(
                id__in=list(purchased_books) + list(recommended_books.values_list('id', flat=True))
            ).annotate(
                avg_rating=Avg('rating__rating')
            ).order_by('-avg_rating', '-created_at')[:12 - recommended_books.count()]
            
            recommended_books = list(recommended_books) + list(additional_books)
        
        is_personalized = True
    
    context = {
        'books': recommended_books,
        'is_personalized': is_personalized,
    }
    return render(request, 'books/recommendations.html', context)

@user_passes_test(lambda u: u.is_superuser)
def admin_add_book(request):
    """Admin view to add book manually"""
    categories = Category.objects.all()
    
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        author = request.POST.get('author', '').strip()
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price', '0')
        stock = request.POST.get('stock', '0')
        category_id = request.POST.get('category', '')
        isbn = request.POST.get('isbn', '').strip()
        published_date = request.POST.get('published_date', '')
        
        # Validation
        errors = []
        if not title:
            errors.append('Tên sách không được để trống')
        if not author:
            errors.append('Tác giả không được để trống')
        
        try:
            price = float(price)
            if price < 0:
                errors.append('Giá không được âm')
        except ValueError:
            errors.append('Giá phải là số')
        
        try:
            stock = int(stock)
            if stock < 0:
                errors.append('Số lượng không được âm')
        except ValueError:
            errors.append('Số lượng phải là số nguyên')
        
        if isbn and Book.objects.filter(isbn=isbn).exists():
            errors.append('ISBN này đã tồn tại')
        
        if errors:
            context = {
                'categories': categories,
                'errors': errors,
                'form_data': request.POST,
            }
            return render(request, 'books/admin_add_book.html', context)
        
        try:
            category = None
            if category_id:
                category = Category.objects.get(id=category_id)
            
            book = Book.objects.create(
                title=title,
                author=author,
                description=description,
                price=price,
                stock=stock,
                category=category,
                isbn=isbn if isbn else None,
                published_date=published_date if published_date else None,
            )
            messages.success(request, f'✅ Thêm sách "{book.title}" thành công!')
            return redirect('admin_add_book')
        except Exception as e:
            messages.error(request, f'❌ Lỗi khi thêm sách: {str(e)}')
    
    context = {
        'categories': categories,
    }
    return render(request, 'books/admin_add_book.html', context)

@user_passes_test(lambda u: u.is_superuser)
def admin_book_list(request):
    """Admin view to manage books"""
    books = Book.objects.all().order_by('-created_at')
    search_query = request.GET.get('q', '')
    
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__icontains=search_query)
        )
    
    context = {
        'books': books,
        'search_query': search_query,
        'total_books': Book.objects.count(),
        'low_stock_count': Book.objects.filter(stock__lt=5).count(),
    }
    return render(request, 'books/admin_book_list.html', context)