from django.urls import path
from . import views

urlpatterns = [
    path('staff/', views.staff_list),
    path('books/', views.manage_books),
    path('books/<int:book_id>/', views.manage_book_detail),
]
