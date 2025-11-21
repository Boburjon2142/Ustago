from django.urls import path

from .views import UserLoginView, UserLogoutView, profile_redirect, register

app_name = "accounts"

urlpatterns = [
    path("register/", register, name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("profile/", profile_redirect, name="profile"),
]
