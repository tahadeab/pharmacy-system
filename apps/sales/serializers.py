from rest_framework import serializers
from .models import Invoice, InvoiceItem
from apps.inventory.serializers import DrugSerializer

class InvoiceItemSerializer(serializers.ModelSerializer):
    drug_details = DrugSerializer(source='drug', read_only=True)
    
    class Meta:
        model = InvoiceItem
        fields = ('id', 'drug', 'drug_details', 'quantity', 'price', 'line_total')

class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Invoice
        fields = ('id', 'invoice_number', 'user', 'date', 'payment_method', 'subtotal', 'tax', 'total', 'items')
        read_only_fields = ('invoice_number', 'date')
