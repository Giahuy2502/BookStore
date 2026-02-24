from django.db import models
from accounts.models import Customer
from books.models import Book


class Coupon(models.Model):
    """Coupon model - mã giảm giá"""
    code = models.CharField(max_length=50, unique=True)
    coupon_code = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.code


class Order(models.Model):
    """Order model - đơn hàng"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.email}"


class OrderCoupon(models.Model):
    """OrderCoupon model - áp dụng coupon cho order"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_coupons')
    coupon = models.ForeignKey(Coupon, on_delete=models.CASCADE, related_name='order_coupons')
    
    class Meta:
        unique_together = ('order', 'coupon')
    
    def __str__(self):
        return f"Order #{self.order.id} - Coupon {self.coupon.code}"


class OrderItem(models.Model):
    """OrderItem model - sản phẩm trong đơn hàng"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.book.title}"


class OrderRefund(models.Model):
    """OrderRefund model - hoàn tiền đơn hàng"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='refunds')
    refund = models.DecimalField(max_digits=12, decimal_places=2)
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Refund for Order #{self.order.id} - ${self.refund}"


class Payment(models.Model):
    """Payment model - thanh toán"""
    PAYMENT_METHOD_CHOICES = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('paypal', 'PayPal'),
        ('bank_transfer', 'Bank Transfer'),
        ('cash_on_delivery', 'Cash On Delivery'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    transaction_id = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment for Order #{self.order.id} - {self.status}"


class Shipping(models.Model):
    """Shipping model - giao hàng (updated with Shipper relationship)"""
    SHIPPING_METHOD_CHOICES = [
        ('standard', 'Standard Shipping (5-7 days)'),
        ('express', 'Express Shipping (2-3 days)'),
        ('overnight', 'Overnight Shipping'),
        ('local_pickup', 'Local Pickup'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('failed', 'Delivery Failed'),
    ]
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    shipper = models.ForeignKey('logistics.Shipper', on_delete=models.SET_NULL, null=True, blank=True, related_name='shipments')
    shipping_method = models.CharField(max_length=50, choices=SHIPPING_METHOD_CHOICES, default='standard')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    shipping_address = models.TextField()
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tracking_number = models.CharField(max_length=255, blank=True)
    estimated_delivery = models.DateField(null=True, blank=True)
    actual_delivery = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Shipping for Order #{self.order.id} - {self.status}"


