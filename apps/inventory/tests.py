from datetime import date, timedelta
from decimal import Decimal

from django.test import TestCase
from django.utils import timezone

from apps.inventory.models import Drug, StockBatch
from apps.sales.models import Invoice, InvoiceItem


class InventoryModelTests(TestCase):
    def setUp(self):
        self.drug = Drug.objects.create(
            name="Paracetamol",
            brand="Panadol",
            strength="500mg",
            form="Tablet",
            price=Decimal("12.50"),
        )

    def test_drug_str_includes_name_and_strength(self):
        self.assertEqual(str(self.drug), "Paracetamol 500mg")

    def test_total_stock_counts_only_non_expired_batches(self):
        StockBatch.objects.create(
            drug=self.drug,
            batch_number="B-1",
            quantity=10,
            expiry_date=timezone.now().date() + timedelta(days=30),
            purchase_price=Decimal("8.00"),
        )
        StockBatch.objects.create(
            drug=self.drug,
            batch_number="B-2",
            quantity=5,
            expiry_date=timezone.now().date() - timedelta(days=1),
            purchase_price=Decimal("8.00"),
        )
        self.assertEqual(self.drug.total_stock, 10)


class SalesModelTests(TestCase):
    def test_invoice_and_items_are_linked(self):
        drug = Drug.objects.create(name="Ibuprofen", price=Decimal("15.00"))
        invoice = Invoice.objects.create(
            invoice_number="INV-0001",
            subtotal=Decimal("30.00"),
            tax=Decimal("0.00"),
            total=Decimal("30.00"),
        )
        InvoiceItem.objects.create(
            invoice=invoice,
            drug=drug,
            quantity=2,
            price=Decimal("15.00"),
            line_total=Decimal("30.00"),
        )
        self.assertEqual(str(invoice), "INV-0001")
        self.assertEqual(invoice.items.count(), 1)
        self.assertEqual(invoice.items.first().line_total, Decimal("30.00"))
