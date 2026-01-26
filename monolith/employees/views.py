from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Employee, WarehouseLog
from warehouse.models import BookInventory, ImportRecord
from books.models import Book
from django.contrib import messages

def is_employee(user):
    try:
        return Employee.objects.filter(email=user.email).exists()
    except:
        return False

@login_required
def import_books_form(request):
    """Display form to import books to warehouse"""
    if not is_employee(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    books = Book.objects.all()
    context = {'books': books}
    return render(request, 'employees/import_books.html', context)

@login_required
@require_POST
def import_books(request):
    """Handle book import"""
    if not is_employee(request.user):
        return JsonResponse({'success': False, 'message': 'Permission denied'}, status=403)
    
    try:
        book_id = request.POST.get('book_id')
        quantity = int(request.POST.get('quantity'))
        unit_cost = float(request.POST.get('unit_cost'))
        supplier = request.POST.get('supplier')
        notes = request.POST.get('notes', '')
        
        book = get_object_or_404(Book, id=book_id)
        employee = Employee.objects.get(email=request.user.email)
        
        # Create import record
        total_cost = quantity * unit_cost
        import_record = ImportRecord.objects.create(
            book=book,
            employee=employee,
            quantity=quantity,
            unit_cost=unit_cost,
            total_cost=total_cost,
            supplier=supplier,
            notes=notes
        )
        
        # Update book stock
        book.stock += quantity
        book.save()
        
        # Update inventory
        inventory, created = BookInventory.objects.get_or_create(book=book)
        inventory.quantity_on_hand += quantity
        inventory.save()
        
        # Create warehouse log
        WarehouseLog.objects.create(
            employee=employee,
            book=book,
            action='import',
            quantity=quantity,
            notes=f'Import from {supplier}'
        )
        
        messages.success(request, f'Successfully imported {quantity} copies of {book.title}')
        return redirect('import_books_form')
        
    except Exception as e:
        messages.error(request, f'Error importing books: {str(e)}')
        return redirect('import_books_form')

@login_required
def warehouse_logs(request):
    """View warehouse activity logs"""
    if not is_employee(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    logs = WarehouseLog.objects.all().order_by('-created_at')
    context = {'logs': logs}
    return render(request, 'employees/warehouse_logs.html', context)

@login_required
def inventory_status(request):
    """View current inventory status"""
    if not is_employee(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    inventories = BookInventory.objects.all()
    low_stock = inventories.filter(quantity_on_hand__lte=10)
    
    context = {
        'inventories': inventories,
        'low_stock': low_stock,
    }
    return render(request, 'employees/inventory_status.html', context)
