from django.db import models


class Etiqueta(models.Model):
    nombre = models.CharField(max_length=20)
    
    def __str__(self):
        return self.nombre



class Publicacion(models.Model):
    titulo = models.CharField(max_length=20)
    contenido = models.CharField(max_length=255)
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)
    etiquetas = models.ManyToManyField(Etiqueta, blank=True)

    def __str__(self):
        return self.titulo



