from django.contrib import admin

from .models import MasterProfile, PortfolioImage, ServiceType


@admin.register(ServiceType)
class ServiceTypeAdmin(admin.ModelAdmin):
    search_fields = ("name",)


class PortfolioInline(admin.TabularInline):
    model = PortfolioImage
    extra = 0


@admin.register(MasterProfile)
class MasterProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "location")
    search_fields = ("user__username", "phone", "location")
    list_filter = ("services",)
    inlines = [PortfolioInline]


@admin.register(PortfolioImage)
class PortfolioImageAdmin(admin.ModelAdmin):
    list_display = ("master", "uploaded_at")
