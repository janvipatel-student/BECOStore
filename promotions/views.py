
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from decimal import Decimal
from .models import Promotion


def promotion_list(request):
    today = timezone.now()

    promotions = Promotion.objects.filter(
        is_active=True,
        start_date__lte=today,
        end_date__gte=today
    )

    return render(
        request,
        'promotions/promotion_list.html',
        {'promotions': promotions}
    )


def apply_coupon(request):
    if request.method == 'POST':
        code = request.POST.get('coupon_code', '').strip().upper()

        today = timezone.now()

        try:
            promotion = Promotion.objects.get(
                coupon_code__iexact=code,
                is_active=True,
                start_date__lte=today,
                end_date__gte=today
            )

            request.session['coupon_code'] = promotion.coupon_code

            messages.success(
                request,
                'Coupon applied successfully!'
            )

        except Promotion.DoesNotExist:
            request.session.pop('coupon_code', None)

            messages.error(
                request,
                'Invalid or expired coupon code.'
            )

    return redirect('orders:checkout')
