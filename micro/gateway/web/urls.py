from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('books/', views.books, name='books'),
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('orders/place/', views.place_order, name='place_order'),
    path('orders/', views.orders_history, name='orders_history'),
    path('books/<int:book_id>/rating/', views.submit_rating, name='submit_rating'),
    path('staff/login/', views.staff_login, name='staff_login'),
    path('staff/logout/', views.staff_logout, name='staff_logout'),
    path('staff/books/', views.staff_books, name='staff_books'),
    path('staff/books/<int:book_id>/edit/', views.staff_book_edit, name='staff_book_edit'),
    path('staff/books/<int:book_id>/delete/', views.staff_book_delete, name='staff_book_delete'),
]
