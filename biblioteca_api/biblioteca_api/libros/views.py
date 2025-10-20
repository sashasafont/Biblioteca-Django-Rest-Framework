from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Libros, Autor
from .serializers import LibrosSerializer, AutorSerializer

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()              # datos de bd
    serializer_class = AutorSerializer          # serializer autor

class LibrosViewSet(viewsets.ModelViewSet):
    queryset = Libros.objects.all()                # lista de todos los libros
    serializer_class = LibrosSerializer            # serializer libro