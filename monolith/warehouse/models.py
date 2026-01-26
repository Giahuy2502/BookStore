from django.db import models
from books.models import Book
from employees.models import Employee

class WarehouseLocation(models.Model):
    zone = models.CharField(max_length=10)  # A, B, C, etc
    shelf = models.CharField(max_length=10)  # 1, 2, 3, etc
    position = models.CharField(max_length=10)  # A, B, C, etc
    capacity = models.IntegerField()

    class Meta:
        unique_together = ('zone', 'shelf', 'position')

    def __str__(self):
        return f"Zone {self.zone}, Shelf {self.shelf}, Pos {self.position}"

class BookInventory(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE)
    location = models.ForeignKey(WarehouseLocation, on_delete=models.SET_NULL, null=True, blank=True)
    quantity_on_hand = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=10)
    last_counted = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.book.title} - {self.quantity_on_hand} units"

class ImportRecord(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField()
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2)
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    supplier = models.CharField(max_length=255)
    import_date = models.DateField(auto_now_add=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Import: {self.quantity} x {self.book.title}"

class StockAdjustment(models.Model):
    REASON_CHOICES = [
        ('damage', 'Damage'),
        ('loss', 'Loss/Theft'),
        ('correction', 'Count Correction'),
        ('return', 'Customer Return'),
        ('other', 'Other'),
    ]
    
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)
    quantity_change = models.IntegerField()  # negative for decrease, positive for increase
    reason = models.CharField(max_length=50, choices=REASON_CHOICES)
    notes = models.TextField(blank=True)
    adjustment_date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Adjustment: {self.book.title} ({self.quantity_change})"
