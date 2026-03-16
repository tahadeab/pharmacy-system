import cv2
import pytesseract
import numpy as np
from rapidfuzz import process, fuzz
from apps.inventory.models import Drug

class OCREngine:
    @staticmethod
    def preprocess_image(image_path):
        # Load image using OpenCV
        img = cv2.imread(image_path)
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # Denoise
        denoised = cv2.fastNlMeansDenoising(gray, h=10)
        # Thresholding
        _, thresh = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return thresh

    @staticmethod
    def extract_text(image_path):
        processed_img = OCREngine.preprocess_image(image_path)
        # Use Tesseract to extract text
        text = pytesseract.image_to_string(processed_img)
        return text

    @staticmethod
    def match_drug(query_text):
        drugs = Drug.objects.all()
        drug_names = {d.name: d for d in drugs}
        
        if not drug_names:
            return None, 0.0

        # Fuzzy match the query text against drug names
        match = process.extractOne(
            query_text, 
            drug_names.keys(), 
            scorer=fuzz.WRatio
        )
        
        if match:
            name, score, _ = match
            return drug_names[name], score
        
        return None, 0.0

    @classmethod
    def process_prescription(cls, prescription_instance):
        text = cls.extract_text(prescription_instance.image.path)
        prescription_instance.extracted_text = text
        prescription_instance.processed = True
        prescription_instance.save()
        
        # Simple line-by-line parsing (can be improved)
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        from apps.prescriptions.models import ExtractedDrug
        
        for line in lines:
            drug, score = cls.match_drug(line)
            ExtractedDrug.objects.create(
                prescription=prescription_instance,
                raw_text=line,
                matched_drug=drug,
                confidence_score=score
            )
        return True
