from rest_framework import viewsets, permissions
from .models import Drug, StockBatch
from .serializers import DrugSerializer, StockBatchSerializer

class DrugViewSet(viewsets.ModelViewSet):
    queryset = Drug.objects.all()
    serializer_class = DrugSerializer
    permission_classes = [permissions.IsAuthenticated]

class StockBatchViewSet(viewsets.ModelViewSet):
    queryset = StockBatch.objects.all()
    serializer_class = StockBatchSerializer
    permission_classes = [permissions.IsAuthenticated]
