from django.urls import path
from .views import QRGenerateView, QRDetailView, QRHistoryListView

app_name = 'qrapp'

urlpatterns = [
    path('', QRGenerateView.as_view(), name='qr-generate'),
    path('qr/<int:pk>/', QRDetailView.as_view(), name='qr-detail'),
    path('history/', QRHistoryListView.as_view(), name='qr-history'),
]
