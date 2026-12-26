
from django.contrib import admin
from .models import StoreSetting


@admin.register(StoreSetting)
class StoreSettingAdmin(admin.ModelAdmin):

    list_display = (
        'store_name',
        'store_email',
        'store_phone',
        'is_active',
        'updated_at'
    )

    list_filter = ('is_active',)

    search_fields = ('store_name', 'store_email')
