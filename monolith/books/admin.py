from django.contrib import admin
from .models import Book, Category, Rating

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'stock', 'category', 'isbn', 'created_at')
    list_filter = ('author', 'category', 'created_at', 'price')
    search_fields = ('title', 'author', 'isbn')
    ordering = ('-created_at', 'title')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Thông Tin Cơ Bản', {
            'fields': ('title', 'author', 'category')
        }),
        ('Chi Tiết Sách', {
            'fields': ('isbn', 'published_date', 'description')
        }),
        ('Thông Tin Bán Hàng', {
            'fields': ('price', 'stock')
        }),
        ('Thời Gian', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    list_per_page = 20

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('book', 'customer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('book__title', 'customer__email')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
