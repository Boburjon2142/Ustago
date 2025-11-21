from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from orders.models import Order

from .forms import ReviewForm
from .models import Review


@login_required
def create_review(request, order_id):
    order = get_object_or_404(Order, pk=order_id, client=request.user)
    if not order.selected_master:
        messages.error(request, "Avval usta tanlang.")
        return redirect("orders:detail", pk=order.pk)
    if hasattr(order, "review"):
        messages.info(request, "Bu buyurtma uchun baho berilgan.")
        return redirect("orders:detail", pk=order.pk)
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.order = order
            review.master = order.selected_master
            review.author = request.user
            review.save()
            messages.success(request, "Sharh qo'shildi.")
            return redirect("masters:detail", pk=order.selected_master.pk)
    else:
        form = ReviewForm()
    return render(request, "reviews/review_form.html", {"form": form, "order": order})
