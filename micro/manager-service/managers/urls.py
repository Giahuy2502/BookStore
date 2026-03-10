from django.urls import path
from . import views

urlpatterns = [
    path('notes/', views.notes),
    path('dashboard/', views.dashboard),
]
