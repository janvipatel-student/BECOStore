from django.urls import path
from .api_views import (
    ReviewListCreateAPIView,
    ReviewDetailAPIView
)

urlpatterns = [
    path('', ReviewListCreateAPIView.as_view(), name='review-api'),
    path('<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail-api'),
]