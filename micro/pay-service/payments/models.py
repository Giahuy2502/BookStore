from django.db import models

class Payment(models.Model):
    order_id = models.IntegerField()
    customer_id = models.IntegerField()
    payment_method = models.CharField(max_length=50)
    status = models.CharField(max_length=30, default='pending')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'payments'
