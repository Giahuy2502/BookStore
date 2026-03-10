import os
from decimal import Decimal
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Order, OrderItem
from .serializers import OrderSerializer

BOOK_SERVICE_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')
PAY_SERVICE_URL = os.getenv('PAY_SERVICE_URL', 'http://localhost:8008/api/payments')
SHIP_SERVICE_URL = os.getenv('SHIP_SERVICE_URL', 'http://localhost:8007/api/shipments')

@api_view(['POST'])
def place_order(request):
    customer_id = request.data.get('customer_id')
    items = request.data.get('items', [])
    payment_method = request.data.get('payment_method', 'cod')
    shipping_method = request.data.get('shipping_method', 'standard')
    shipping_address = request.data.get('shipping_address', '')

    if not customer_id or not items:
        return Response({'error': 'customer_id and items are required'}, status=status.HTTP_400_BAD_REQUEST)

    total = Decimal('0.00')
    prepared_items = []

    for item in items:
        book_id = item.get('book_id')
        quantity = int(item.get('quantity', 1))
        book_resp = requests.get(f"{BOOK_SERVICE_URL}/{book_id}/", timeout=5)
        if book_resp.status_code != 200:
            return Response({'error': f'Book {book_id} not found'}, status=status.HTTP_400_BAD_REQUEST)

        book = book_resp.json()
        if int(book.get('stock', 0)) < quantity:
            return Response({'error': f'Insufficient stock for book {book_id}'}, status=status.HTTP_400_BAD_REQUEST)

        price = Decimal(str(book['price']))
        total += price * quantity
        prepared_items.append({'book_id': book_id, 'quantity': quantity, 'price': price})

    order = Order.objects.create(
        customer_id=customer_id,
        status='pending',
        total_price=total,
        payment_method=payment_method,
        shipping_method=shipping_method,
        shipping_address=shipping_address,
    )

    for item in prepared_items:
        OrderItem.objects.create(order=order, **item)
        requests.put(f"{BOOK_SERVICE_URL}/{item['book_id']}/stock/", json={'stock_change': -item['quantity']}, timeout=5)

    payment_resp = requests.post(
        f"{PAY_SERVICE_URL}/",
        json={
            'order_id': order.id,
            'customer_id': customer_id,
            'amount': str(total),
            'payment_method': payment_method,
        },
        timeout=5,
    )

    shipping_resp = requests.post(
        f"{SHIP_SERVICE_URL}/",
        json={
            'order_id': order.id,
            'customer_id': customer_id,
            'shipping_method': shipping_method,
            'shipping_address': shipping_address,
        },
        timeout=5,
    )

    payment_data = payment_resp.json() if payment_resp.status_code in (200, 201) else {'status': 'failed'}
    shipping_data = shipping_resp.json() if shipping_resp.status_code in (200, 201) else {'status': 'failed'}

    if payment_data.get('status') == 'completed' and shipping_data.get('status') in ('processing', 'shipped'):
        order.status = 'processing'
    else:
        order.status = 'failed'
    order.save()

    return Response({
        'order': OrderSerializer(order).data,
        'payment': payment_data,
        'shipment': shipping_data,
    }, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def list_orders(request):
    return Response(OrderSerializer(Order.objects.all(), many=True).data)

@api_view(['GET'])
def customer_orders(request, customer_id):
    orders = Order.objects.filter(customer_id=customer_id).order_by('-created_at')
    return Response(OrderSerializer(orders, many=True).data)
