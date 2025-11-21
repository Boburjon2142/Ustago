from django.contrib import admin

from .models import Order, OrderApplication


class OrderApplicationInline(admin.TabularInline):
    model = OrderApplication
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("service_type", "client", "location", "selected_master", "created_at")
    list_filter = ("service_type",)
    search_fields = ("location", "note")
    inlines = [OrderApplicationInline]


@admin.register(OrderApplication)
class OrderApplicationAdmin(admin.ModelAdmin):
    list_display = ("order", "master", "created_at")
    list_filter = ("created_at",)
