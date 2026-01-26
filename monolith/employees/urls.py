from django.urls import path
from . import views

urlpatterns = [
    path('import/', views.import_books_form, name='import_books_form'),
    path('import/save/', views.import_books, name='import_books'),
    path('logs/', views.warehouse_logs, name='warehouse_logs'),
    path('inventory/', views.inventory_status, name='inventory_status'),
]
