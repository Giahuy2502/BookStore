from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Customer, PasswordResetToken, Notification


@admin.register(Customer)
class CustomerAdmin(UserAdmin):
    model = Customer
    list_display = ('email', 'name', 'phone_number', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_active', 'role')
    search_fields = ('email', 'name', 'phone_number')
    ordering = ('-date_joined',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('name', 'phone_number', 'address', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'name', 'password1', 'password2', 'phone_number', 'address', 'role', 'is_staff', 'is_active')}
        ),
    )


@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    list_display = ('customer', 'token', 'create', 'is_valid')
    list_filter = ('create',)
    search_fields = ('customer__email', 'token')
    readonly_fields = ('create',)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('customer', 'notification_preview', 'create_at')
    list_filter = ('create_at',)
    search_fields = ('customer__email', 'notification')
    readonly_fields = ('create_at',)
    
    def notification_preview(self, obj):
        return obj.notification[:50] + '...' if len(obj.notification) > 50 else obj.notification
    notification_preview.short_description = 'Notification'


