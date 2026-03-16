from django.db import models
from django.utils import timezone

class Drug(models.Model):
    name = models.CharField(max_length=255)
    brand = models.CharField(max_length=255, blank=True)
    strength = models.CharField(max_length=100, blank=True)
    form = models.CharField(max_length=100, blank=True) # e.g. Tablet, Syrup
    barcode = models.CharField(max_length=100, unique=True, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} {self.strength}"

    @property
    def total_stock(self):
        return self.batches.filter(expiry_date__gt=timezone.now().date()).aggregate(
            models.Sum('quantity'))['quantity__sum'] or 0

class StockBatch(models.Model):
    drug = models.ForeignKey(Drug, related_name='batches', on_delete=models.CASCADE)
    batch_number = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    expiry_date = models.DateField()
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2)
    received_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.drug.name} - Batch {self.batch_number}"

    class Meta:
        verbose_name_plural = "Stock Batches"
