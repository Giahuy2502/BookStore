from django.urls import path
from . import views

urlpatterns = [
    path('staff/', views.staff_list),
    path('books/', views.create_book),
    path('books/<int:book_id>/', views.update_book),
    path('books/<int:book_id>/stock/', views.update_book_stock),
]
