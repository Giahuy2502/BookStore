import os
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

CUSTOMER_SERVICE_URL = os.getenv('CUSTOMER_SERVICE_URL', 'http://localhost:8002/api/customers')
CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL', 'http://localhost:8011/api/catalog')
CART_SERVICE_URL = os.getenv('CART_SERVICE_URL', 'http://localhost:8004/api/carts')
ORDER_SERVICE_URL = os.getenv('ORDER_SERVICE_URL', 'http://localhost:8006/api/orders')
COMMENT_SERVICE_URL = os.getenv('COMMENT_RATE_SERVICE_URL', 'http://localhost:8010/api/ratings')
RECOMMENDER_SERVICE_URL = os.getenv('RECOMMENDER_SERVICE_URL', 'http://localhost:8012/api/recommender')

@api_view(['POST'])
def register(request):
    resp = requests.post(f"{CUSTOMER_SERVICE_URL}/register/", json=request.data, timeout=6)
    return Response(resp.json(), status=resp.status_code)

@api_view(['GET'])
def books(request):
    query = request.GET.get('q', '')
    resp = requests.get(f"{CATALOG_SERVICE_URL}/books/", params={'q': query}, timeout=6)
    return Response(resp.json(), status=resp.status_code)

@api_view(['GET', 'POST'])
def cart(request, customer_id):
    if request.method == 'GET':
        resp = requests.get(f"{CART_SERVICE_URL}/{customer_id}/", timeout=6)
    else:
        resp = requests.post(f"{CART_SERVICE_URL}/{customer_id}/", json=request.data, timeout=6)
    return Response(resp.json(), status=resp.status_code)

@api_view(['POST'])
def place_order(request):
    resp = requests.post(f"{ORDER_SERVICE_URL}/place/", json=request.data, timeout=8)
    return Response(resp.json(), status=resp.status_code)

@api_view(['GET', 'POST'])
def ratings(request):
    if request.method == 'GET':
        resp = requests.get(f"{COMMENT_SERVICE_URL}/", params=request.GET, timeout=6)
    else:
        resp = requests.post(f"{COMMENT_SERVICE_URL}/", json=request.data, timeout=6)
    return Response(resp.json(), status=resp.status_code)

@api_view(['GET'])
def recommendations(request, customer_id):
    resp = requests.get(f"{RECOMMENDER_SERVICE_URL}/{customer_id}/", timeout=6)
    return Response(resp.json(), status=resp.status_code)
