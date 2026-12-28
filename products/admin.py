
from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'price',
        'stock',
        'stock_status',
        'is_active',
        'created_at'
    )

    list_filter = (
        'category',
        'is_active',
    )

    search_fields = (
        'name',
        'description'
    )

    list_editable = (
        'price',
        'stock',
        'is_active'
    )

    @admin.display(description='Stock Status')
    def stock_status(self, obj):
        if obj.stock == 0:
            return 'Out of Stock'
        elif obj.stock <= 5:
            return 'Low Stock'
        return 'In Stock'
