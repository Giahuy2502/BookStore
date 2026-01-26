from django.contrib import admin
from .models import Book, Category, Rating

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'stock', 'category')
    list_filter = ('author', 'category')
    search_fields = ('title', 'author')
    ordering = ('title',)

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('book', 'customer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('book__title', 'customer__email')
    readonly_fields = ('created_at', 'updated_at')
