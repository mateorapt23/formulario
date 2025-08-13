# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('crear/', views.crear_mascota, name='crear_mascota'),
    path('lista/', views.lista_mascotas, name='lista_mascotas'),  # opcional
]