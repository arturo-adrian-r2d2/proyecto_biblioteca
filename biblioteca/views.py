from django.http import JsonResponse

from rest_framework import viewsets
from rest_framework.decorators import api_view

from .models import Autor, Libro, Prestamo, CategoriaLibro, EstadoPrestamo
from .serializers import AutorSerializer, LibroSerializer, PrestamoSerializer, CategoriaLibroSerializer, ReportePrestamoSerializer


class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer


class PrestamoViewSet(viewsets.ModelViewSet):
    queryset = Prestamo.objects.all()
    serializer_class = PrestamoSerializer


class CategoriaLibroViewSet(viewsets.ModelViewSet):
    queryset = CategoriaLibro.objects.all()
    serializer_class = CategoriaLibroSerializer


@api_view(['GET'])
def prestamos_activos(request):
    try:
        prestamos = Prestamo.objects.filter(estado=EstadoPrestamo.ACTIVO)
        return JsonResponse(ReportePrestamoSerializer({
            "cantidad": prestamos.count(),
            "prestamos": prestamos
        }).data, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"message": str(e)}, status=400)
