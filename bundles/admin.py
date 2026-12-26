
from django.contrib import admin
from .models import Bundle


@admin.register(Bundle)
class BundleAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'price',
        'is_active',
        'created_at'
    )

    list_filter = ('is_active',)

    search_fields = ('name',)

    filter_horizontal = ('products',)
