from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Invoice
from .serializers import InvoiceSerializer
import uuid

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Auto-generate unique invoice number
        invoice_number = f"INV-{uuid.uuid4().hex[:8].upper()}"
        serializer.save(user=self.request.user, invoice_number=invoice_number)
