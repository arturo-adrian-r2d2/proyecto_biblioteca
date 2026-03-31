from rest_framework import serializers

from .models import Autor, CategoriaLibro, Libro, Prestamo, EstadoPrestamo


class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'


class CategoriaLibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaLibro
        fields = '__all__'


class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = '__all__'


class PrestamoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prestamo
        fields = '__all__'

    def validate(self, attrs):
        libro = attrs['libro']
        if libro.stock <= 0:
            raise serializers.ValidationError("No hay stock disponible para este libro")
        return attrs

    def create(self, validated_data):
        prestamo = Prestamo.objects.create(**validated_data)
        if prestamo.estado == EstadoPrestamo.ACTIVO:
            libro = prestamo.libro
            libro.stock = libro.stock - 1
            if libro.stock == 0:
                libro.disponible = False
            libro.save()
        return prestamo


class ReportePrestamoSerializer(serializers.Serializer):
    cantidad = serializers.IntegerField()
    prestamos = PrestamoSerializer(many=True)
