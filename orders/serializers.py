from rest_framework import serializers
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):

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

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'product',
            'product_name',
            'bundle',
            'bundle_name',
            'variant',
            'quantity',
            'price',
        ]


class OrderSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'customer_name',
            'email',
            'phone',
            'address',
            'total_amount',
            'status',
            'items',
            'created_at',
            'updated_at',
        ]