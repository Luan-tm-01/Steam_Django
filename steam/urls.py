from django.contrib import admin
from django.urls import path, include
from .views.perfil import PerfilView
from app_steam.views import dev
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', include('app_steam.urls')),
    path('admin/', admin.site.urls),
    path("contas/login/", auth_views.LoginView.as_view(template_name="contas/login.html", authentication_form="" )),
    path("contas/", include('django.contrib.auth.urls')),
    path("contas/perfil", PerfilView.as_view(), name="perfil"),
    path('dev/dashboard/', dev.dashboard_dev, name='dashboard_dev'),
]
