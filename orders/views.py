
from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction

from cart.models import Cart
from promotions.models import Promotion
from .models import Order, OrderItem


@login_required
def checkout(request):

    cart = Cart.objects.filter(user=request.user).first()

    if not cart or not cart.items.exists():
        messages.error(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')

    items = cart.items.select_related(
        'product',
        'bundle',
        'variant'
    ).all()

    def get_item_price(item):

        if item.bundle:
            return item.bundle.price

        if item.product:
            return (
                item.product.price +
                (
                    item.variant.additional_price
                    if item.variant else Decimal('0.00')
                )
            )

        return Decimal('0.00')

    total = sum(
        get_item_price(item) * item.quantity
        for item in items
    )

    discount = Decimal('0.00')
    coupon = None

    # Apply coupon
    coupon_code = request.session.get('coupon_code')

    if coupon_code:

        try:
            coupon = Promotion.objects.get(
                coupon_code__iexact=coupon_code,
                is_active=True
            )

            from django.utils import timezone
            today = timezone.now()

            if not (
                coupon.start_date <= today <= coupon.end_date
            ):
                coupon = None

            elif total < coupon.minimum_order_amount:
                coupon = None

            elif coupon.product:
                eligible_total = sum(
                    get_item_price(item) * item.quantity
                    for item in items
                    if item.product_id == coupon.product_id
                )

                if coupon.discount_type == 'PERCENTAGE':
                    discount = (
                        eligible_total * coupon.discount_value
                        / Decimal('100')
                    )
                else:
                    discount = min(
                        coupon.discount_value,
                        eligible_total
                    )

            elif coupon.discount_type == 'PERCENTAGE':
                discount = (
                    total * coupon.discount_value
                    / Decimal('100')
                )

            else:
                discount = min(coupon.discount_value, total)

            discount = min(discount, total).quantize(
                Decimal('0.01')
            )

        except Promotion.DoesNotExist:
            coupon = None

        if not coupon:
            request.session.pop('coupon_code', None)
            messages.warning(
                request,
                'Coupon is invalid, expired or minimum order amount is not met.'
            )

    final_total = total - discount

    if request.method == 'POST':

        customer_name = request.POST.get(
            'customer_name', ''
        ).strip()

        email = request.POST.get(
            'email', ''
        ).strip()

        phone = request.POST.get(
            'phone', ''
        ).strip()

        address = request.POST.get(
            'address', ''
        ).strip()

        if not all([customer_name, email, phone, address]):
            messages.error(
                request,
                'Please fill all checkout fields.'
            )
            return redirect('orders:checkout')

        with transaction.atomic():

            order = Order.objects.create(
                customer_name=customer_name,
                email=email,
                phone=phone,
                address=address,
                total_amount=final_total
            )

            for item in items:

                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    bundle=item.bundle,
                    variant=item.variant,
                    quantity=item.quantity,
                    price=get_item_price(item)
                )

            cart.items.all().delete()

        request.session.pop('coupon_code', None)

        messages.success(
            request,
            f'Your order #{order.id} has been placed successfully!'
        )

        return redirect(
            'orders:order_success',
            order_id=order.id
        )

    return render(
        request,
        'orders/checkout.html',
        {
            'cart': cart,
            'items': items,
            'total': total,
            'discount': discount,
            'final_total': final_total,
            'coupon': coupon
        }
    )


@login_required
def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        email=request.user.email
    )

    return render(
        request,
        'orders/order_success.html',
        {'order': order}
    )


@login_required
def my_orders(request):

    orders = Order.objects.filter(
        email=request.user.email
    ).order_by('-created_at')

    return render(
        request,
        'orders/my_orders.html',
        {'orders': orders}
    )


@login_required
def order_detail(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        email=request.user.email
    )

    return render(
        request,
        'orders/order_detail.html',
        {'order': order}
    )
