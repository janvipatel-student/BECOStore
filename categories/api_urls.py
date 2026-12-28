from django.urls import path
from .api_views import CategoryListAPIView


urlpatterns = [
    path('', CategoryListAPIView.as_view(), name='category-api'),
]