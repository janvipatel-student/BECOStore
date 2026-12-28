
from django.contrib import admin
from .models import Bundle


@admin.register(Bundle)
class BundleAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'price',
        'total_products',
        'is_active',
        'created_at',
    )

    list_filter = (
        'is_active',
        'created_at',
    )

    search_fields = (
        'name',
        'description',
    )

    filter_horizontal = (
        'products',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    list_editable = (
        'is_active',
    )
