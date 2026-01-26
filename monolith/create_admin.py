from accounts.models import Customer
Customer.objects.create_superuser(email='admin@bookstore.com', password='admin123', name='Admin')
print('Superuser created successfully!')
