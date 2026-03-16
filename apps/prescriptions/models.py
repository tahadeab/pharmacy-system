from django.db import models
from django.conf import settings

class Prescription(models.Model):
    image = models.ImageField(upload_to='prescriptions/')
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    extracted_text = models.TextField(blank=True)
    processed = models.BooleanField(default=False)

    def __str__(self):
        return f"Prescription {self.id} - {self.uploaded_at.date()}"

class ExtractedDrug(models.Model):
    prescription = models.ForeignKey(Prescription, related_name='extracted_drugs', on_delete=models.CASCADE)
    raw_text = models.CharField(max_length=255)
    matched_drug = models.ForeignKey('inventory.Drug', on_delete=models.SET_NULL, null=True, blank=True)
    confidence_score = models.FloatField(default=0.0)
    confirmed = models.BooleanField(default=False)

    def __str__(self):
        return self.raw_text
