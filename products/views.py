
from django.shortcuts import render, get_object_or_404
from django.db.models import Q

from .models import Product
from categories.models import Category


def product_list(request):
    products = Product.objects.filter(
        is_active=True,
        category__is_active=True
    ).select_related('category').order_by('-created_at')

    categories = Category.objects.filter(
        is_active=True
    ).order_by('name')

    # Product Search
    search_query = request.GET.get('q', '')

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Category Filter
    category_id = request.GET.get('category')

    if category_id:
        products = products.filter(category_id=category_id)

    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }

    return render(
        request,
        'products/product_list.html',
        context
    )


def product_detail(request, pk):
    product = get_object_or_404(
        Product,
        pk=pk,
        is_active=True,
        category__is_active=True
    )

    # Get product reviews
    reviews = product.reviews.select_related(
        'user'
    ).all()

    context = {
        'product': product,
        'reviews': reviews,
    }

    return render(
        request,
        'products/product_detail.html',
        context
    )
