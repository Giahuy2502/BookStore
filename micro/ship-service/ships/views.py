import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Shipment
from .serializers import ShipmentSerializer

COST_MAP = {'standard': 2.00, 'express': 5.00, 'overnight': 10.00, 'local_pickup': 0.00}

@api_view(['POST', 'GET'])
def shipments(request):
    if request.method == 'GET':
        order_id = request.GET.get('order_id')
        queryset = Shipment.objects.all()
        if order_id:
            queryset = queryset.filter(order_id=order_id)
        return Response(ShipmentSerializer(queryset, many=True).data)

    data = request.data.copy()
    method = data.get('shipping_method', 'standard')
    data['shipping_cost'] = COST_MAP.get(method, 2.00)
    data['tracking_number'] = f"TRK-{uuid.uuid4().hex[:10].upper()}"
    data['status'] = 'processing'
    serializer = ShipmentSerializer(data=data)
    if serializer.is_valid():
        shipment = serializer.save()
        return Response(ShipmentSerializer(shipment).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
