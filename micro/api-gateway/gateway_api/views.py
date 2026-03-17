import os
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

CUSTOMER_SERVICE_URL = os.getenv('CUSTOMER_SERVICE_URL', 'http://localhost:8002/api/customers')
BOOK_SERVICE_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')
CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL', 'http://localhost:8011/api/catalog')
CART_SERVICE_URL = os.getenv('CART_SERVICE_URL', 'http://localhost:8004/api/carts')
ORDER_SERVICE_URL = os.getenv('ORDER_SERVICE_URL', 'http://localhost:8006/api/orders')
SHIP_SERVICE_URL = os.getenv('SHIP_SERVICE_URL', 'http://localhost:8007/api/shipments')
PAY_SERVICE_URL = os.getenv('PAY_SERVICE_URL', 'http://localhost:8008/api/payments')
STAFF_SERVICE_URL = os.getenv('STAFF_SERVICE_URL', 'http://localhost:8009/api/staff')
COMMENT_SERVICE_URL = os.getenv('COMMENT_RATE_SERVICE_URL', 'http://localhost:8010/api/ratings')
RECOMMENDER_SERVICE_URL = os.getenv('RECOMMENDER_SERVICE_URL', 'http://localhost:8012/api/recommender')
MANAGER_SERVICE_URL = os.getenv('MANAGER_SERVICE_URL', 'http://localhost:8013/api/manager')


def _service_url(base_url, suffix=''):
    if suffix:
        return f"{base_url.rstrip('/')}/{suffix.lstrip('/')}"
    return f"{base_url.rstrip('/')}/"


def _proxy(method, base_url, suffix='', payload=None, params=None, timeout=6):
    try:
        resp = requests.request(
            method,
            _service_url(base_url, suffix),
            json=payload,
            params=params,
            timeout=timeout,
        )
    except requests.RequestException as exc:
        return Response(
            {'error': f'Upstream service unavailable: {str(exc)}'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    if resp.status_code == status.HTTP_204_NO_CONTENT:
        return Response(status=status.HTTP_204_NO_CONTENT)

    try:
        data = resp.json()
    except ValueError:
        data = {'detail': resp.text}
    return Response(data, status=resp.status_code)

@api_view(['POST'])
def register(request):
    return _proxy('POST', CUSTOMER_SERVICE_URL, 'register/', payload=request.data)


@api_view(['POST'])
def login(request):
    return _proxy('POST', CUSTOMER_SERVICE_URL, 'login/', payload=request.data)


@api_view(['GET'])
def customers(request):
    return _proxy('GET', CUSTOMER_SERVICE_URL)


@api_view(['GET'])
def customer_detail(request, customer_id):
    return _proxy('GET', CUSTOMER_SERVICE_URL, f'{customer_id}/')

@api_view(['GET'])
def books(request):
    query = request.GET.get('q', '')
    return _proxy('GET', CATALOG_SERVICE_URL, 'books/', params={'q': query})


@api_view(['GET', 'POST'])
def books_raw(request):
    if request.method == 'GET':
        query = request.GET.get('q', '')
        params = {'q': query} if query else None
        return _proxy('GET', BOOK_SERVICE_URL, params=params)
    return _proxy('POST', BOOK_SERVICE_URL, payload=request.data)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def book_detail(request, book_id):
    return _proxy(request.method, BOOK_SERVICE_URL, f'{book_id}/', payload=request.data)


@api_view(['PUT'])
def update_book_stock(request, book_id):
    return _proxy('PUT', BOOK_SERVICE_URL, f'{book_id}/stock/', payload=request.data)


@api_view(['GET'])
def categories(request):
    return _proxy('GET', CATALOG_SERVICE_URL, 'categories/')

@api_view(['GET', 'POST'])
def cart(request, customer_id):
    if request.method == 'GET':
        return _proxy('GET', CART_SERVICE_URL, f'{customer_id}/')
    return _proxy('POST', CART_SERVICE_URL, f'{customer_id}/', payload=request.data)


@api_view(['DELETE'])
def remove_cart_item(request, item_id):
    return _proxy('DELETE', CART_SERVICE_URL, f'items/{item_id}/')


@api_view(['PUT'])
def update_cart_item(request, item_id):
    return _proxy('PUT', CART_SERVICE_URL, f'items/{item_id}/update/', payload=request.data)

@api_view(['POST'])
def place_order(request):
    return _proxy('POST', ORDER_SERVICE_URL, 'place/', payload=request.data, timeout=8)


@api_view(['GET'])
def orders(request):
    return _proxy('GET', ORDER_SERVICE_URL)


@api_view(['GET'])
def customer_orders(request, customer_id):
    return _proxy('GET', ORDER_SERVICE_URL, f'customer/{customer_id}/')


@api_view(['GET', 'POST'])
def payments(request):
    if request.method == 'GET':
        return _proxy('GET', PAY_SERVICE_URL, params=request.GET)
    return _proxy('POST', PAY_SERVICE_URL, payload=request.data)


@api_view(['GET', 'POST'])
def shipments(request):
    if request.method == 'GET':
        return _proxy('GET', SHIP_SERVICE_URL, params=request.GET)
    return _proxy('POST', SHIP_SERVICE_URL, payload=request.data)

@api_view(['GET', 'POST'])
def ratings(request):
    if request.method == 'GET':
        return _proxy('GET', COMMENT_SERVICE_URL, params=request.GET)
    return _proxy('POST', COMMENT_SERVICE_URL, payload=request.data)

@api_view(['GET'])
def recommendations(request, customer_id):
    return _proxy('GET', RECOMMENDER_SERVICE_URL, f'{customer_id}/')


@api_view(['GET', 'POST'])
def staff_members(request):
    if request.method == 'GET':
        return _proxy('GET', STAFF_SERVICE_URL, 'staff/')
    return _proxy('POST', STAFF_SERVICE_URL, 'staff/', payload=request.data)


@api_view(['GET', 'POST'])
def staff_books(request):
    if request.method == 'GET':
        query = request.GET.get('q', '')
        params = {'q': query} if query else None
        return _proxy('GET', STAFF_SERVICE_URL, 'books/', params=params)
    return _proxy('POST', STAFF_SERVICE_URL, 'books/', payload=request.data)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def staff_book_detail(request, book_id):
    return _proxy(request.method, STAFF_SERVICE_URL, f'books/{book_id}/', payload=request.data)


@api_view(['GET', 'POST'])
def manager_notes(request):
    if request.method == 'GET':
        return _proxy('GET', MANAGER_SERVICE_URL, 'notes/')
    return _proxy('POST', MANAGER_SERVICE_URL, 'notes/', payload=request.data)


@api_view(['GET'])
def manager_dashboard(request):
    return _proxy('GET', MANAGER_SERVICE_URL, 'dashboard/')
