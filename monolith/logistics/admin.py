from django.contrib import admin
from .models import LogisticsCompany, Shipper


@admin.register(LogisticsCompany)
class LogisticsCompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')
    search_fields = ('name',)


@admin.register(Shipper)
class ShipperAdmin(admin.ModelAdmin):
    list_display = ('name', 'logistics_company')
    list_filter = ('logistics_company',)
    search_fields = ('name',)

