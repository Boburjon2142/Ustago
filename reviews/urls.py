from django.urls import path

from . import views

app_name = "reviews"

urlpatterns = [
    path("create/<int:order_id>/", views.create_review, name="create"),
]
