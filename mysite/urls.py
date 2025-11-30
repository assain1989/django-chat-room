from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from chat import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.index, name="index"),
    path("accounts/login/", LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("accounts/logout/", LogoutView.as_view(next_page="/"), name="logout"),
    path("accounts/register/", views.register, name="register"),
]