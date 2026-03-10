from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('books/', views.books),
    path('cart/<int:customer_id>/', views.cart),
    path('orders/place/', views.place_order),
    path('ratings/', views.ratings),
    path('recommendations/<int:customer_id>/', views.recommendations),
]
