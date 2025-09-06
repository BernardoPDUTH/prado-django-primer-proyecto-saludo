from django.shortcuts import render
from .models import Saludo

def saludo(request):
    saludos = Saludo.objects.all()
    return render(request, 'mensaje/saludo.html', {'saludos': saludos})

