
from django.db import models


class StoreSetting(models.Model):

    store_name = models.CharField(
        max_length=150,
        default='BECOStore'
    )

    store_email = models.EmailField(blank=True)

    store_phone = models.CharField(
        max_length=15,
        blank=True
    )

    store_address = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.store_name

    class Meta:
        verbose_name = 'Store Setting'
        verbose_name_plural = 'Store Settings'
