from django.db import models
from accounts.models import Customer
from books.models import Book


class Cart(models.Model):
    """Cart model - giỏ hàng"""
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart for {self.customer.email}"


class CartItem(models.Model):
    """CartItem model - sản phẩm trong giỏ hàng"""
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} of {self.book.title}"


class Wishlist(models.Model):
    """Wishlist model - danh sách yêu thích"""
    member = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='wishlists')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='wishlists')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('member', 'book')
    
    def __str__(self):
        return f"{self.member.email} - {self.book.title}"
