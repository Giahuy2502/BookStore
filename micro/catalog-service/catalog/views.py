import os
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Category
from .serializers import CategorySerializer

BOOK_SERVICE_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')

@api_view(['GET'])
def books(request):
    query = request.GET.get('q', '').lower().strip()
    response = requests.get(f"{BOOK_SERVICE_URL}/", timeout=5)
    payload = response.json() if response.status_code == 200 else []
    if query:
        payload = [b for b in payload if query in b.get('title', '').lower() or query in b.get('author', '').lower()]
    return Response(payload)

@api_view(['GET', 'POST'])
def categories(request):
    if request.method == 'GET':
        return Response(CategorySerializer(Category.objects.all(), many=True).data)
    serializer = CategorySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
