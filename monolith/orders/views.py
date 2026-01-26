from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db import transaction
from decimal import Decimal
from cart.models import Cart, CartItem
from books.models import Book
from .models import Order, OrderItem, Payment, Shipping
from datetime import timedelta, datetime

@login_required
def checkout(request):
    """Display checkout page with payment and shipping options"""
    try:
        cart = Cart.objects.get(customer=request.user)
        cart_items = CartItem.objects.filter(cart=cart)
        
        if not cart_items.exists():
            messages.warning(request, 'Your cart is empty')
            return redirect('view_cart')
        
        total_price = sum(item.book.price * item.quantity for item in cart_items)
        
        context = {
            'cart': cart,
            'cart_items': cart_items,
            'total_price': total_price,
            'payment_methods': Payment.PAYMENT_METHOD_CHOICES,
            'shipping_methods': Shipping.SHIPPING_METHOD_CHOICES,
        }
        return render(request, 'orders/checkout.html', context)
    except Cart.DoesNotExist:
        messages.warning(request, 'Your cart is empty')
        return redirect('home')

@login_required
@require_POST
@transaction.atomic
def place_order(request):
    """Process order placement"""
    try:
        cart = Cart.objects.get(customer=request.user)
        cart_items = CartItem.objects.filter(cart=cart)
        
        if not cart_items.exists():
            return redirect('view_cart')
        
        payment_method = request.POST.get('payment_method')
        shipping_method = request.POST.get('shipping_method')
        shipping_address = request.POST.get('shipping_address')
        
        # Calculate totals
        total_price = sum(item.book.price * item.quantity for item in cart_items)
        
        # Determine shipping cost
        shipping_costs = {
            'standard': Decimal('0.00'),
            'express': Decimal('30000.00'),
            'overnight': Decimal('50000.00'),
            'local_pickup': Decimal('0.00'),
        }
        shipping_cost = shipping_costs.get(shipping_method, Decimal('0.00'))
        
        # Create order
        order = Order.objects.create(
            customer=request.user,
            total_price=total_price + shipping_cost,
            status='pending'
        )
        
        # Create order items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                book=item.book,
                quantity=item.quantity,
                price=item.book.price
            )
            
            # Update book stock
            item.book.stock -= item.quantity
            item.book.save()
        
        # Create payment
        Payment.objects.create(
            order=order,
            payment_method=payment_method,
            amount=order.total_price,
            status='pending'
        )
        
        # Create shipping
        estimated_delivery = None
        if shipping_method == 'standard':
            estimated_delivery = timedelta(days=7)
        elif shipping_method == 'express':
            estimated_delivery = timedelta(days=3)
        elif shipping_method == 'overnight':
            estimated_delivery = timedelta(days=1)
        
        Shipping.objects.create(
            order=order,
            shipping_method=shipping_method,
            shipping_address=shipping_address,
            shipping_cost=shipping_cost,
            status='pending',
            estimated_delivery=datetime.now().date() + estimated_delivery if estimated_delivery else None
        )
        
        # Clear cart
        cart_items.delete()
        
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('order_detail', order_id=order.id)
        
    except Cart.DoesNotExist:
        messages.error(request, 'Cart not found')
        return redirect('view_cart')
    except Exception as e:
        import traceback
        print(f"DEBUG: Exception in place_order: {str(e)}")
        print(traceback.format_exc())
        messages.error(request, f'Error placing order: {str(e)}')
        return redirect('checkout')

@login_required
def order_detail(request, order_id):
    """Display order details"""
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    order_items = OrderItem.objects.filter(order=order)
    
    try:
        payment = Payment.objects.get(order=order)
    except Payment.DoesNotExist:
        payment = None
    
    try:
        shipping = Shipping.objects.get(order=order)
    except Shipping.DoesNotExist:
        shipping = None
    
    context = {
        'order': order,
        'order_items': order_items,
        'payment': payment,
        'shipping': shipping,
    }
    return render(request, 'orders/order_detail.html', context)

@login_required
def order_history(request):
    """Display customer's order history"""
    orders = Order.objects.filter(customer=request.user).order_by('-created_at')
    
    context = {'orders': orders}
    return render(request, 'orders/order_history.html', context)

@login_required
@require_POST
def update_payment_status(request, order_id):
    """Update payment status (simulate payment processing)"""
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    
    try:
        payment = Payment.objects.get(order=order)
        payment.status = 'completed'
        payment.transaction_id = f"TXN{order.id}{request.user.id}"
        payment.save()
        
        order.status = 'processing'
        order.save()
        
        messages.success(request, 'Payment processed successfully!')
        return redirect('order_detail', order_id=order.id)
    except Payment.DoesNotExist:
        messages.error(request, 'Payment not found')
        return redirect('order_detail', order_id=order.id)
