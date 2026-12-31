from .models import Publicacion
from django.http import JsonResponse
from .serializer import PublicacionSerializer
from rest_framework import viewsets

class PublicacionSerializerViewSet(viewsets.ModelViewSet):
    queryset= Publicacion.objects.all()
    serializer_class = PublicacionSerializer



