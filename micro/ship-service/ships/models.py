from django.db import models

class Shipment(models.Model):
    order_id = models.IntegerField()
    customer_id = models.IntegerField()
    shipping_method = models.CharField(max_length=50)
    status = models.CharField(max_length=30, default='processing')
    shipping_address = models.TextField()
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tracking_number = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'shipments'
