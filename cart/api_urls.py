from django.urls import path
from .api_views import CartListAPIView

urlpatterns = [
    path('', CartListAPIView.as_view(), name='cart-api'),
]