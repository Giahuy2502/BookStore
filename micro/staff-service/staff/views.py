import os
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Staff
from .serializers import StaffSerializer

BOOK_SERVICE_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')

@api_view(['GET', 'POST'])
def staff_list(request):
    if request.method == 'GET':
        return Response(StaffSerializer(Staff.objects.all(), many=True).data)
    serializer = StaffSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_book(request):
    response = requests.post(f"{BOOK_SERVICE_URL}/", json=request.data, timeout=5)
    return Response(response.json(), status=response.status_code)

@api_view(['PUT'])
def update_book(request, book_id):
    response = requests.put(f"{BOOK_SERVICE_URL}/{book_id}/", json=request.data, timeout=5)
    return Response(response.json(), status=response.status_code)

@api_view(['PUT'])
def update_book_stock(request, book_id):
    response = requests.put(f"{BOOK_SERVICE_URL}/{book_id}/stock/", json=request.data, timeout=5)
    return Response(response.json(), status=response.status_code)
