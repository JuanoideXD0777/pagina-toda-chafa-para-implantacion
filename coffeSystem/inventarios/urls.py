from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('inicio/', views.inicio, name='inicio'),
    path("logout_rq/", views.logout_rq, name="logout_rq"),
]


