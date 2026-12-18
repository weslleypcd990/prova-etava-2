from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views
# Tire o # da linha abaixo depois de criar a SignUpView:
# from .views import SignUpView

name_app = 'contas'

urlpatterns = [
    path("", views.index, name="index"),
]

