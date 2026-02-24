from django.db import models
from core.models import Address


class LogisticsCompany(models.Model):
    """LogisticsCompany model - công ty logistics"""
    name = models.CharField(max_length=255, unique=True)
    address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name_plural = "Logistics Companies"
    
    def __str__(self):
        return self.name


class Shipper(models.Model):
    """Shipper model - người giao hàng"""
    name = models.CharField(max_length=255)
    logistics_company = models.ForeignKey(LogisticsCompany, on_delete=models.CASCADE, related_name='shippers')
    
    def __str__(self):
        return f"{self.name} - {self.logistics_company.name}"

