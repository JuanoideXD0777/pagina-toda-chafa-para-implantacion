from django.urls import path

from . import views



urlpatterns = [

    path('', views.home, name='home'),

    path('inicio/', views.inicio, name='inicio'),

    path("logout_rq/", views.logout_rq, name="logout_rq"),

    path('productos/editar/<int:pk>/', views.ediP, name='ediP'),

    path('productos/agregar/', views.agP, name='agP'),

    path('clientes/editar/<int:pk>/', views.ediC, name='ediC'),

    path('clientes/agregar/', views.agC, name='agC'),

    # path('productos/eliminar/<int:pk>/', views.eliminar_producto_view, name='eliminar_producto')

]