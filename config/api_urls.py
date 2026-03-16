from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.accounts.views import UserViewSet
from apps.inventory.views import DrugViewSet, StockBatchViewSet
from apps.sales.views import InvoiceViewSet
from apps.prescriptions.views import PrescriptionViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'drugs', DrugViewSet)
router.register(r'batches', StockBatchViewSet)
router.register(r'sales', InvoiceViewSet)
router.register(r'prescriptions', PrescriptionViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
