import os
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Staff
from .serializers import StaffSerializer

BOOK_SERVICE_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')


def _request_book_service(method, path='', payload=None, params=None):
    try:
        url = f"{BOOK_SERVICE_URL.rstrip('/')}/{path.lstrip('/')}" if path else f"{BOOK_SERVICE_URL.rstrip('/')}/"
        response = requests.request(method, url, json=payload, params=params, timeout=6)
        if response.status_code == status.HTTP_204_NO_CONTENT:
            return Response(status=status.HTTP_204_NO_CONTENT)
        try:
            return Response(response.json(), status=response.status_code)
        except ValueError:
            return Response({'error': 'Invalid response from book service'}, status=status.HTTP_502_BAD_GATEWAY)
    except requests.RequestException as exc:
        return Response({'error': f'Book service unavailable: {str(exc)}'}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

@api_view(['GET', 'POST'])
def staff_list(request):
    if request.method == 'GET':
        return Response(StaffSerializer(Staff.objects.all(), many=True).data)
    serializer = StaffSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
def manage_books(request):
    if request.method == 'GET':
        query = request.GET.get('q', '').strip()
        params = {'q': query} if query else None
        return _request_book_service('GET', params=params)
    return _request_book_service('POST', payload=request.data)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def manage_book_detail(request, book_id):
    if request.method == 'GET':
        return _request_book_service('GET', path=f'{book_id}/')
    if request.method == 'PUT':
        return _request_book_service('PUT', path=f'{book_id}/', payload=request.data)
    if request.method == 'PATCH':
        return _request_book_service('PATCH', path=f'{book_id}/', payload=request.data)
    return _request_book_service('DELETE', path=f'{book_id}/')
