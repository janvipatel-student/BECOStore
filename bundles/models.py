
from django.db import models
from products.models import Product


class Bundle(models.Model):

    name = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    products = models.ManyToManyField(
        Product,
        related_name='bundles'
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to='bundles/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def total_products(self):
        return self.products.count()

    class Meta:
        ordering = ['name']
