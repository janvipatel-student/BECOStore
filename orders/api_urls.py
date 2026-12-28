from django.urls import path
from .api_views import OrderListAPIView

urlpatterns = [
    path('', OrderListAPIView.as_view(), name='order-api'),
]