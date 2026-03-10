import os
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import ManagerNote
from .serializers import ManagerNoteSerializer

CUSTOMER_URL = os.getenv('CUSTOMER_SERVICE_URL', 'http://localhost:8002/api/customers')
BOOK_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')
ORDER_URL = os.getenv('ORDER_SERVICE_URL', 'http://localhost:8006/api/orders')

@api_view(['GET', 'POST'])
def notes(request):
    if request.method == 'GET':
        return Response(ManagerNoteSerializer(ManagerNote.objects.all(), many=True).data)
    serializer = ManagerNoteSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def dashboard(request):
    def safe_len(url):
        try:
            resp = requests.get(url, timeout=5)
            if resp.status_code == 200 and isinstance(resp.json(), list):
                return len(resp.json())
        except requests.RequestException:
            return 0
        return 0

    return Response({
        'customers': safe_len(f"{CUSTOMER_URL}/"),
        'books': safe_len(f"{BOOK_URL}/"),
        'orders': safe_len(f"{ORDER_URL}/"),
    })
