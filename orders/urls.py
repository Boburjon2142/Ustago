from django.urls import path

from . import views

app_name = "orders"

urlpatterns = [
    path("create/", views.create_order, name="create"),
    path("client/", views.client_dashboard, name="client_dashboard"),
    path("<int:pk>/", views.order_detail, name="detail"),
    path("<int:pk>/apply/", views.apply_to_order, name="apply"),
    path("<int:pk>/select/<int:application_id>/", views.select_master, name="select_master"),
]
