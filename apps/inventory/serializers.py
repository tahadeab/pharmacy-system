from rest_framework import serializers
from .models import Drug, StockBatch

class StockBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockBatch
        fields = '__all__'

class DrugSerializer(serializers.ModelSerializer):
    batches = StockBatchSerializer(many=True, read_only=True)
    total_stock = serializers.IntegerField(read_only=True)

    class Meta:
        model = Drug
        fields = '__all__'
