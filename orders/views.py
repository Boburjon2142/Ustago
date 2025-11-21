from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from masters.models import MasterProfile

from .forms import ApplicationForm, OrderForm
from .models import Order, OrderApplication


def _require_client(user):
    return user.is_authenticated and hasattr(user, "is_client") and user.is_client()


def _require_master(user):
    return user.is_authenticated and hasattr(user, "is_master") and user.is_master()


@login_required
def create_order(request):
    if not _require_client(request.user):
        messages.error(request, "Buyurtma yaratish uchun mijoz bo'lishingiz kerak.")
        return redirect("core:home")
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.client = request.user
            order.save()
            messages.success(request, "Buyurtma yaratildi.")
            return redirect("orders:detail", pk=order.pk)
    else:
        form = OrderForm()
    return render(request, "orders/order_form.html", {"form": form})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(
        Order.objects.select_related(
            "service_type", "client", "selected_master__user"
        ),
        pk=pk,
    )
    applications = order.applications.select_related("master__user")
    review = getattr(order, "review", None)
    profile = None
    already_applied = False
    if _require_master(request.user):
        profile, _ = MasterProfile.objects.get_or_create(user=request.user)
        already_applied = applications.filter(master=profile).exists()
    application_form = ApplicationForm()
    return render(
        request,
        "orders/order_detail.html",
        {
            "order": order,
            "applications": applications,
            "application_form": application_form,
            "already_applied": already_applied,
            "review": review,
        },
    )


@login_required
@require_POST
def apply_to_order(request, pk):
    if not _require_master(request.user):
        messages.error(request, "Faqat ustalar ariza yubora oladi.")
        return redirect("orders:detail", pk=pk)
    order = get_object_or_404(Order, pk=pk)
    profile, _ = MasterProfile.objects.get_or_create(user=request.user)
    if OrderApplication.objects.filter(order=order, master=profile).exists():
        messages.info(request, "Siz allaqachon ariza yuborgansiz.")
        return redirect("orders:detail", pk=pk)
    form = ApplicationForm(request.POST)
    if form.is_valid():
        application = form.save(commit=False)
        application.order = order
        application.master = profile
        application.save()
        messages.success(request, "Ariza yuborildi.")
    return redirect("orders:detail", pk=pk)


@login_required
@require_POST
def select_master(request, pk, application_id):
    order = get_object_or_404(Order, pk=pk, client=request.user)
    application = get_object_or_404(
        OrderApplication, pk=application_id, order=order
    )
    order.selected_master = application.master
    order.save()
    messages.success(request, "Eng mos usta tanlandi.")
    return redirect("orders:detail", pk=pk)


@login_required
def client_dashboard(request):
    if not _require_client(request.user):
        messages.error(request, "Mijoz paneli uchun ruxsat yo'q.")
        return redirect("core:home")
    orders = Order.objects.filter(client=request.user).select_related(
        "selected_master__user", "service_type"
    )
    return render(request, "orders/client_dashboard.html", {"orders": orders})
