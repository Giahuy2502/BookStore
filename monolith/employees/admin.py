from django.contrib import admin
from .models import Employee, WarehouseLog

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'role', 'is_active', 'hire_date')
    list_filter = ('role', 'is_active', 'hire_date')
    search_fields = ('name', 'email')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(WarehouseLog)
class WarehouseLogAdmin(admin.ModelAdmin):
    list_display = ('action', 'book', 'employee', 'quantity', 'created_at')
    list_filter = ('action', 'created_at')
    search_fields = ('book__title', 'employee__name')
    readonly_fields = ('created_at',)
