from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('login/', views.login),
    path('customers/', views.customers),
    path('customers/<int:customer_id>/', views.customer_detail),
    path('books/', views.books),
    path('books/raw/', views.books_raw),
    path('books/raw/<int:book_id>/', views.book_detail),
    path('books/raw/<int:book_id>/stock/', views.update_book_stock),
    path('categories/', views.categories),
    path('cart/<int:customer_id>/', views.cart),
    path('cart/items/<int:item_id>/', views.remove_cart_item),
    path('cart/items/<int:item_id>/update/', views.update_cart_item),
    path('orders/', views.orders),
    path('orders/place/', views.place_order),
    path('orders/customer/<int:customer_id>/', views.customer_orders),
    path('payments/', views.payments),
    path('shipments/', views.shipments),
    path('ratings/', views.ratings),
    path('recommendations/<int:customer_id>/', views.recommendations),
    path('staff/', views.staff_members),
    path('staff/books/', views.staff_books),
    path('staff/books/<int:book_id>/', views.staff_book_detail),
    path('manager/notes/', views.manager_notes),
    path('manager/dashboard/', views.manager_dashboard),
]
