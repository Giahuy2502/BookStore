from django.db import models


class Country(models.Model):
    """Country model - quốc gia"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=3, unique=True)  # ISO code (VN, US, etc)
    
    class Meta:
        verbose_name_plural = "Countries"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class City(models.Model):
    """City model - thành phố"""
    name = models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='cities')
    
    class Meta:
        verbose_name_plural = "Cities"
        ordering = ['name']
        unique_together = ('name', 'country')
    
    def __str__(self):
        return f"{self.name}, {self.country.name}"


class Address(models.Model):
    """Address model - địa chỉ (dùng cho Member, Warehouse, LogisticsCompany)"""
    address_number = models.CharField(max_length=50, blank=True)
    street_name = models.CharField(max_length=255)
    city = models.ForeignKey(City, on_delete=models.PROTECT)
    district = models.CharField(max_length=255, blank=True)  # khu vực/quận
    
    class Meta:
        verbose_name_plural = "Addresses"
    
    def __str__(self):
        parts = [self.address_number, self.street_name, self.district, str(self.city)]
        return ", ".join([p for p in parts if p])


class Language(models.Model):
    """Language model - ngôn ngữ của sách"""
    name = models.CharField(max_length=100, unique=True)  # English, Vietnamese, etc
    code = models.CharField(max_length=10, unique=True)   # en, vi, etc
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Tag(models.Model):
    """Tag model - thẻ tag cho sách"""
    name = models.CharField(max_length=100, unique=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Role(models.Model):
    """Role model - vai trò người dùng"""
    role_name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        ordering = ['role_name']
    
    def __str__(self):
        return self.role_name
