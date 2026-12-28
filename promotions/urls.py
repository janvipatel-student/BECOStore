
from django.urls import path
from . import views

app_name = 'promotions'

urlpatterns = [
    path('', views.promotion_list, name='promotion_list'),
    path('apply-coupon/', views.apply_coupon, name='apply_coupon'),
]
