from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_orders),
    path('place/', views.place_order),
    path('customer/<int:customer_id>/', views.customer_orders),
]
