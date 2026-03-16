from rest_framework import serializers
from .models import Prescription, ExtractedDrug
from apps.inventory.serializers import DrugSerializer

class ExtractedDrugSerializer(serializers.ModelSerializer):
    matched_drug_details = DrugSerializer(source='matched_drug', read_only=True)
    
    class Meta:
        model = ExtractedDrug
        fields = ('id', 'raw_text', 'matched_drug', 'matched_drug_details', 'confidence_score', 'confirmed')

class PrescriptionSerializer(serializers.ModelSerializer):
    extracted_drugs = ExtractedDrugSerializer(many=True, read_only=True)
    
    class Meta:
        model = Prescription
        fields = ('id', 'image', 'uploaded_by', 'uploaded_at', 'extracted_text', 'processed', 'extracted_drugs')
        read_only_fields = ('uploaded_by', 'uploaded_at', 'extracted_text', 'processed')
