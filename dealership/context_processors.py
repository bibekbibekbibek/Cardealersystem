from django.db.models import Sum
from .models import Car, Customer, Staff, Sale


def sidebar_stats(request):
    """Context processor for sidebar navigation stats."""
    if not request.user.is_authenticated:
        return {}
    return {
        'nav_total_cars': Car.objects.count(),
        'nav_available_cars': Car.objects.filter(status='Available').count(),
        'nav_total_customers': Customer.objects.count(),
    }
