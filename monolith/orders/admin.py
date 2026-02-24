from django.contrib import admin
from .models import Order, OrderItem, Payment, Shipping, Coupon, OrderCoupon, OrderRefund


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ('code', 'coupon_code')
    search_fields = ('code', 'coupon_code')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__email', 'id')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(OrderCoupon)
class OrderCouponAdmin(admin.ModelAdmin):
    list_display = ('order', 'coupon')
    search_fields = ('order__id', 'coupon__code')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'book', 'quantity', 'price')
    list_filter = ('order__created_at',)
    search_fields = ('order__id', 'book__title')


@admin.register(OrderRefund)
class OrderRefundAdmin(admin.ModelAdmin):
    list_display = ('order', 'refund', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('order__id', 'reason')
    readonly_fields = ('created_at',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order', 'payment_method', 'status', 'amount', 'created_at')
    list_filter = ('payment_method', 'status', 'created_at')
    search_fields = ('order__id', 'transaction_id')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Shipping)
class ShippingAdmin(admin.ModelAdmin):
    list_display = ('order', 'shipping_method', 'status', 'tracking_number', 'estimated_delivery')
    list_filter = ('shipping_method', 'status', 'created_at')
    search_fields = ('order__id', 'tracking_number')
    readonly_fields = ('created_at', 'updated_at')

