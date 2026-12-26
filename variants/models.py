
from django.db import models
from products.models import Product


class ProductVariant(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='variants'
    )

    name = models.CharField(max_length=100)

    value = models.CharField(max_length=100)

    additional_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    stock = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['product', 'name']

    def __str__(self):
        return f"{self.product.name} - {self.name}: {self.value}"
