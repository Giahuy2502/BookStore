from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager
import uuid
from datetime import timedelta
from django.utils import timezone


class CustomUserManager(UserManager):
    def create_superuser(self, email, password, name=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if not email:
            raise ValueError('Email must be set')
        user = self.model(email=email, name=name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user


class Customer(AbstractUser):
    """Customer model - khách hàng (updated with new fields from diagram)"""
    name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.ForeignKey('core.Address', on_delete=models.SET_NULL, null=True, blank=True, related_name='customers')
    role = models.ForeignKey('core.Role', on_delete=models.SET_NULL, null=True, blank=True)
    username = None  # Sử dụng email thay username
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']
    
    objects = CustomUserManager()

    def __str__(self):
        return self.email


# Alias for consistency with diagram (Member = Customer)
Member = Customer


class PasswordResetToken(models.Model):
    """Password Reset Token model - token để reset password"""
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='reset_tokens')
    token = models.CharField(max_length=255, unique=True, default=uuid.uuid4)
    create = models.DateTimeField(auto_now_add=True)
    
    def is_valid(self):
        """Check if token is still valid (24 hours)"""
        return timezone.now() < self.create + timedelta(hours=24)
    
    def __str__(self):
        return f"Reset token for {self.customer.email}"


class Notification(models.Model):
    """Notification model - thông báo cho customer"""
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='notifications')
    notification = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-create_at']
    
    def __str__(self):
        return f"Notification for {self.customer.email} at {self.create_at}"
