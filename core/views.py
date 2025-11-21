from django.shortcuts import render

from masters.models import MasterProfile
from orders.models import Order


def home(request):
    masters = MasterProfile.objects.select_related("user").prefetch_related("services")[
        :6
    ]
    latest_orders = Order.objects.select_related("client", "service_type").order_by(
        "-created_at"
    )[:5]
    return render(
        request,
        "core/home.html",
        {"masters": masters, "orders": latest_orders},
    )
