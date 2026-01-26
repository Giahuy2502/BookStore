from django.db import models
from accounts.models import Customer
from books.models import Book

class Employee(models.Model):
    ROLE_CHOICES = [
        ('warehouse_staff', 'Warehouse Staff'),
        ('manager', 'Manager'),
        ('admin', 'Admin'),
    ]
    
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='warehouse_staff')
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    hire_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.role}"

class WarehouseLog(models.Model):
    ACTION_CHOICES = [
        ('import', 'Import Books'),
        ('export', 'Export Books'),
        ('adjust', 'Adjust Stock'),
        ('damage', 'Damage'),
    ]
    
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    quantity = models.IntegerField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} - {self.book.title} by {self.employee.name}"
