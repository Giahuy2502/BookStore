from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('<int:book_id>/', views.book_detail, name='book_detail'),
    path('<int:book_id>/rating/', views.add_rating, name='add_rating'),
    path('recommendations/', views.recommendations, name='recommendations'),
    
    # Admin views
    path('admin/add/', views.admin_add_book, name='admin_add_book'),
    path('admin/list/', views.admin_book_list, name='admin_book_list'),
]