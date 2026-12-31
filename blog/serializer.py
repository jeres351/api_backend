from rest_framework import serializers
from .models import Publicacion, Etiqueta

class PublicacionSerializer(serializers.ModelSerializer):
    etiquetas = serializers.SlugRelatedField(
        many=True,
        required=False,
        slug_field="nombre",
        queryset=Etiqueta.objects.all(),
    )

    class Meta:
        model = Publicacion
        fields = "__all__"
