from django.db import models

class Staff(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=100, default='warehouse_staff')
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'staff_members'
