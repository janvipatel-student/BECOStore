
from django.shortcuts import render, get_object_or_404
from .models import Bundle


def bundle_list(request):
    bundles = Bundle.objects.filter(
        is_active=True
    ).prefetch_related('products')

    return render(
        request,
        'bundles/bundle_list.html',
        {'bundles': bundles}
    )


def bundle_detail(request, pk):
    bundle = get_object_or_404(
        Bundle.objects.prefetch_related('products'),
        pk=pk,
        is_active=True
    )

    return render(
        request,
        'bundles/bundle_detail.html',
        {'bundle': bundle}
    )
