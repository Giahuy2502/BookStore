from django.db import models
from accounts.models import Customer
from core.models import Language, Tag


class Category(models.Model):
    """Category model - danh mục sách"""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categories"
    
    def __str__(self):
        return self.name


class Publisher(models.Model):
    """Publisher model - nhà xuất bản"""
    name = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.name


class Author(models.Model):
    """Author model - tác giả"""
    name = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.name


class BookSeries(models.Model):
    """BookSeries model - bộ sách"""
    name = models.CharField(max_length=255, unique=True)
    
    class Meta:
        verbose_name_plural = "Book Series"
    
    def __str__(self):
        return self.name


class Book(models.Model):
    """Book model - sách (updated with all fields from diagram)"""
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    publisher = models.ForeignKey(Publisher, on_delete=models.SET_NULL, null=True, blank=True)
    book_series = models.ForeignKey(BookSeries, on_delete=models.SET_NULL, null=True, blank=True)
    isbn = models.CharField(max_length=13, unique=True, blank=True, null=True)
    published_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    def average_rating(self):
        ratings = self.rating_set.all()
        if ratings.count() == 0:
            return 0
        return sum([r.rating for r in ratings]) / ratings.count()


class BookAuthor(models.Model):
    """BookAuthor model - many-to-many relationship between Book and Author"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='book_authors')
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='book_authors')
    
    class Meta:
        unique_together = ('book', 'author')
    
    def __str__(self):
        return f"{self.book.title} - {self.author.name}"


class BookLanguage(models.Model):
    """BookLanguage model - many-to-many relationship between Book and Language"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='book_languages')
    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name='book_languages')
    
    class Meta:
        unique_together = ('book', 'language')
    
    def __str__(self):
        return f"{self.book.title} - {self.language.name}"


class BookImage(models.Model):
    """BookImage model - ảnh sách (multiple images per book)"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='images')
    image_url = models.CharField(max_length=255)  # URL or path to image
    
    def __str__(self):
        return f"Image for {self.book.title}"


class BookTag(models.Model):
    """BookTag model - many-to-many relationship between Book and Tag"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='book_tags')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='book_tags')
    
    class Meta:
        unique_together = ('book', 'tag')
    
    def __str__(self):
        return f"{self.book.title} - {self.tag.name}"


class FlashSale(models.Model):
    """FlashSale model - flash sale cho sách"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='flash_sales')
    sale_title = models.CharField(max_length=255)
    quantity_available = models.IntegerField()
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    
    def __str__(self):
        return f"Flash Sale: {self.sale_title}"


class Rating(models.Model):
    """Rating model - đánh giá sách"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])  # 1-5 stars
    review_text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('book', 'customer')

    def __str__(self):
        return f"{self.book.title} - {self.rating} stars"
