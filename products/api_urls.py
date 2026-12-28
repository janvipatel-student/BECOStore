from django.urls import path
from .api_views import ProductListAPIView

urlpatterns = [
    path('', ProductListAPIView.as_view(), name='product-api'),
]