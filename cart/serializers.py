
from rest_framework import serializers
from .models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source='product.name',
        read_only=True,
        allow_null=True
    )

    bundle_name = serializers.CharField(
        source='bundle.name',
        read_only=True,
        allow_null=True
    )

    subtotal = serializers.ReadOnlyField()

    class Meta:
        model = CartItem
        fields = [
            'id',
            'product',
            'product_name',
            'bundle',
            'bundle_name',
            'variant',
            'quantity',
            'subtotal',
        ]


class CartSerializer(serializers.ModelSerializer):

    items = CartItemSerializer(many=True, read_only=True)
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = Cart
        fields = [
            'id',
            'user',
            'items',
            'total_price',
            'created_at',
        ]