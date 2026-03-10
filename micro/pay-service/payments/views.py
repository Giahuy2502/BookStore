import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Payment
from .serializers import PaymentSerializer

VALID_METHODS = {'credit_card', 'debit_card', 'paypal', 'bank_transfer', 'cash_on_delivery', 'cod'}

@api_view(['POST', 'GET'])
def payments(request):
    if request.method == 'GET':
        order_id = request.GET.get('order_id')
        queryset = Payment.objects.all()
        if order_id:
            queryset = queryset.filter(order_id=order_id)
        return Response(PaymentSerializer(queryset, many=True).data)

    data = request.data.copy()
    method = data.get('payment_method', 'cod')
    data['status'] = 'completed' if method in VALID_METHODS else 'failed'
    data['transaction_id'] = str(uuid.uuid4()) if data['status'] == 'completed' else None
    serializer = PaymentSerializer(data=data)
    if serializer.is_valid():
        payment = serializer.save()
        return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
