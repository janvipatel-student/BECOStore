
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Cart, CartItem
from products.models import Product
from bundles.models import Bundle


@login_required
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        is_active=True
    )

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, 'Product added to cart!')
    return redirect('cart:cart_detail')


@login_required
@require_POST
def add_bundle_to_cart(request, bundle_id):
    bundle = get_object_or_404(
        Bundle,
        id=bundle_id,
        is_active=True
    )

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        bundle=bundle
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, 'Bundle added to cart!')
    return redirect('cart:cart_detail')


@login_required
def cart_detail(request):
    cart = Cart.objects.filter(
        user=request.user
    ).first()

    items = (
        cart.items.select_related(
            'product',
            'bundle',
            'variant'
        ).all()
        if cart else []
    )

    total = sum(item.subtotal for item in items)

    return render(
        request,
        'cart/cart_detail.html',
        {
            'cart': cart,
            'items': items,
            'total': total
        }
    )


@login_required
@require_POST
def update_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    quantity = request.POST.get('quantity', '1')

    try:
        quantity = int(quantity)
        if quantity < 1:
            raise ValueError
    except ValueError:
        messages.error(request, 'Enter a valid quantity.')
        return redirect('cart:cart_detail')

    item.quantity = quantity
    item.save()

    messages.success(request, 'Cart updated successfully!')
    return redirect('cart:cart_detail')


@login_required
@require_POST
def remove_from_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    item.delete()

    messages.success(request, 'Item removed from cart!')
    return redirect('cart:cart_detail')
