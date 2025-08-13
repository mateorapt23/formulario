from django.shortcuts import render, redirect
from .models import Mascota

def crear_mascota(request):
    if request.method == "POST":
        nombre = request.POST['nombre']
        raza = request.POST['raza']
        edad = request.POST['edad']
        vacunado = 'vacunado' in request.POST  # True si se marcó el checkbox

        mascota = Mascota(nombre=nombre, raza=raza, edad=edad, vacunado=vacunado)
        mascota.save()  # guarda en la base de datos

        return redirect('lista_mascotas')  # o cualquier página
    return render(request, 'mascotas/crear.html')