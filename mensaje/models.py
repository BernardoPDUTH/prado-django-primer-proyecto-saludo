from django.db import models

class Saludo(models.Model):
    texto = models.CharField(max_length=255)
   # creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.texto




#from django.http import HttpResponse
# from .models import Saludo

#def saludo(request):
    #mensaje = Saludo.objects.first()
    #return HttpResponse(mensaje.texto if mensaje else "No hay saludos aún.")

