
from django.contrib import admin
from .models import ProductVariant


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):

    list_display = (
        'product',
        'name',
        'value',
        'additional_price',
        'stock',
        'is_active'
    )

    list_filter = ('is_active', 'name')

    search_fields = ('product__name', 'name', 'value')
