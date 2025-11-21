from django.urls import path

from . import views

app_name = "masters"

urlpatterns = [
    path("", views.master_list, name="list"),
    path("<int:pk>/", views.master_detail, name="detail"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("portfolio/upload/", views.upload_portfolio, name="upload_portfolio"),
    path("portfolio/<int:image_id>/delete/", views.delete_portfolio_image, name="delete_portfolio_image"),
]
