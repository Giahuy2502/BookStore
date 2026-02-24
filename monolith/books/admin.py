from django.contrib import admin
from .models import (Book, Category, Rating, Author, Publisher, BookSeries,
                     BookAuthor, BookLanguage, BookImage, BookTag, FlashSale)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(BookSeries)
class BookSeriesAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'stock', 'category', 'publisher', 'isbn', 'created_at')
    list_filter = ('category', 'publisher', 'created_at', 'price')
    search_fields = ('title', 'isbn')
    ordering = ('-created_at', 'title')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Thông Tin Cơ Bản', {
            'fields': ('title', 'category', 'publisher', 'book_series')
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


@admin.register(BookAuthor)
class BookAuthorAdmin(admin.ModelAdmin):
    list_display = ('book', 'author')
    list_filter = ('author',)
    search_fields = ('book__title', 'author__name')


@admin.register(BookLanguage)
class BookLanguageAdmin(admin.ModelAdmin):
    list_display = ('book', 'language')
    list_filter = ('language',)
    search_fields = ('book__title',)


@admin.register(BookImage)
class BookImageAdmin(admin.ModelAdmin):
    list_display = ('book', 'image_url')
    search_fields = ('book__title', 'image_url')


@admin.register(BookTag)
class BookTagAdmin(admin.ModelAdmin):
    list_display = ('book', 'tag')
    list_filter = ('tag',)
    search_fields = ('book__title', 'tag__name')


@admin.register(FlashSale)
class FlashSaleAdmin(admin.ModelAdmin):
    list_display = ('sale_title', 'book', 'quantity_available', 'discount_percent', 'start_date', 'end_date')
    search_fields = ('sale_title', 'book__title')
    list_filter = ('start_date', 'end_date')


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('book', 'customer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('book__title', 'customer__email')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

