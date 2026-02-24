from django.contrib import admin
from .models import Warehouse, WarehouseLocation, BookInventory, ImportRecord, StockAdjustment


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')
    search_fields = ('name',)


@admin.register(WarehouseLocation)
class WarehouseLocationAdmin(admin.ModelAdmin):
    list_display = ('warehouse', 'zone', 'shelf', 'position', 'capacity')
    list_filter = ('warehouse', 'zone')
    search_fields = ('warehouse__name', 'zone', 'shelf', 'position')


@admin.register(BookInventory)
class BookInventoryAdmin(admin.ModelAdmin):
    list_display = ('book', 'quantity_on_hand', 'reorder_level', 'location')
    list_filter = ('last_counted',)
    search_fields = ('book__title',)
    readonly_fields = ('last_counted',)


@admin.register(ImportRecord)
class ImportRecordAdmin(admin.ModelAdmin):
    list_display = ('book', 'employee', 'quantity', 'supplier', 'total_cost', 'import_date')
    list_filter = ('supplier', 'import_date')
    search_fields = ('book__title', 'supplier')
    readonly_fields = ('created_at',)


@admin.register(StockAdjustment)
class StockAdjustmentAdmin(admin.ModelAdmin):
    list_display = ('book', 'employee', 'quantity_change', 'reason', 'adjustment_date')
    list_filter = ('reason', 'adjustment_date')
    search_fields = ('book__title', 'employee__name')
    readonly_fields = ('created_at',)

