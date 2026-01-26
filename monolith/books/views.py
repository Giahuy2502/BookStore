from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg
from .models import Book, Rating, Category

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
    
    # Debug: in ra giá trị nhận được
    print(f"DEBUG: rating_value from form = '{rating_value}' (type: {type(rating_value)})")
    
    try:
        rating_value = int(rating_value)
    except (ValueError, TypeError):
        rating_value = 1
    
    print(f"DEBUG: rating_value after int() = {rating_value}")
    
    rating, created = Rating.objects.update_or_create(
        book=book,
        customer=request.user,
        defaults={
            'rating': rating_value,
            'review_text': review_text,
        }
    )
    
    from django.contrib import messages
    action = 'Thêm' if created else 'Cập nhật'
    messages.success(request, f'{action} đánh giá thành công! ({rating_value} sao)')
    
    return redirect('book_detail', book_id=book_id)

@login_required
def recommendations(request):
    """Display recommended books based on customer's purchase history"""
    from orders.models import Order, OrderItem
    
    # Get customer's purchase history
    orders = Order.objects.filter(customer=request.user)
    purchased_books = OrderItem.objects.filter(order__in=orders).values_list('book_id', flat=True)
    
    if not purchased_books:
        # If no purchase history, show popular books
        recommended_books = Book.objects.annotate(
            avg_rating=Avg('rating__rating')
        ).order_by('-avg_rating')[:12]
    else:
        # Get books in same category as purchased books
        purchased_categories = Book.objects.filter(
            id__in=purchased_books
        ).values_list('category_id', flat=True)
        
        recommended_books = Book.objects.filter(
            category__in=purchased_categories
        ).exclude(
            id__in=purchased_books
        ).annotate(
            avg_rating=Avg('rating__rating')
        ).order_by('-avg_rating')[:12]
    
    is_personalized = len(purchased_books) > 0
    
    context = {
        'books': recommended_books,
        'is_personalized': is_personalized,
    }
    return render(request, 'books/recommendations.html', context)