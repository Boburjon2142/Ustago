from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from orders.models import Order
from reviews.models import Review

from .forms import MasterProfileForm, PortfolioImageForm
from .models import MasterProfile, PortfolioImage, ServiceType


def master_list(request):
    masters = MasterProfile.objects.select_related("user").prefetch_related("services")
    return render(request, "masters/master_list.html", {"masters": masters})


def master_detail(request, pk):
    master = get_object_or_404(
        MasterProfile.objects.select_related("user").prefetch_related("services"),
        pk=pk,
    )
    reviews = Review.objects.filter(master_id=pk).select_related("author")
    return render(
        request,
        "masters/master_detail.html",
        {"master": master, "reviews": reviews},
    )


def _require_master(user):
    return user.is_authenticated and user.is_master()


@login_required
def dashboard(request):
    if not _require_master(request.user):
        messages.error(request, "Usta sifatida tizimga kiring.")
        return redirect("core:home")
    profile, _ = MasterProfile.objects.get_or_create(user=request.user)
    orders = Order.objects.filter(selected_master__isnull=True).order_by("-created_at")
    portfolio = profile.portfolio_images.all()
    return render(
        request,
        "masters/dashboard.html",
        {"profile": profile, "orders": orders, "portfolio": portfolio},
    )


@login_required
def edit_profile(request):
    if not _require_master(request.user):
        messages.error(request, "Usta profili uchun ruxsat yo'q.")
        return redirect("core:home")
    profile, _ = MasterProfile.objects.get_or_create(user=request.user)
    if not ServiceType.objects.exists():
        ServiceType.objects.bulk_create(
            [
                ServiceType(name="Santexnika"),
                ServiceType(name="Elektrik"),
                ServiceType(name="Quruvchi"),
                ServiceType(name="Mebelshik"),
            ]
        )
    if request.method == "POST":
        form = MasterProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil yangilandi.")
            return redirect("masters:dashboard")
    else:
        form = MasterProfileForm(instance=profile)
    return render(request, "masters/profile_form.html", {"form": form})


@login_required
def upload_portfolio(request):
    if not _require_master(request.user):
        messages.error(request, "Ruxsat yo'q.")
        return redirect("core:home")
    profile, _ = MasterProfile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        # qo'llab-quvvatlaydi: input name="images" (multiple) yoki name="image" (bir dona)
        files = request.FILES.getlist("images") or request.FILES.getlist("image")
        if not files:
            messages.error(request, "Rasm tanlanmadi.")
        else:
            for img in files:
                PortfolioImage.objects.create(master=profile, image=img)
            messages.success(request, "Portfolioga rasmlar qo'shildi.")
            return redirect("masters:dashboard")
    form = PortfolioImageForm()
    return render(request, "masters/portfolio_form.html", {"form": form})


@login_required
@require_POST
def delete_portfolio_image(request, image_id):
    if not _require_master(request.user):
        messages.error(request, "Ruxsat yo'q.")
        return redirect("core:home")
    image = get_object_or_404(PortfolioImage, id=image_id, master__user=request.user)
    image.delete()
    messages.success(request, "Rasm o'chirildi.")
    return redirect("masters:dashboard")
