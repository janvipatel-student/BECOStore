
from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'product',
        'customer_name',
        'rating',
        'is_approved',
        'created_at'
    )

    list_filter = ('rating', 'is_approved')

    search_fields = ('product__name', 'customer_name')

    list_editable = ('is_approved',)
