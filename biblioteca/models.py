from django.db import models

from .validators import validar_isbn, validar_stock


class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class CategoriaLibro(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class EstadoPrestamo(models.TextChoices):
    ACTIVO = 'ACTIVO', 'Activo'
    DEVUELTO = 'DEVUELTO', 'Devuelto'


class Libro(models.Model):
    titulo = models.CharField(max_length=150, unique=True)
    isbn = models.CharField(max_length=20, unique=True, validators=[validar_isbn])
    anio_publicacion = models.IntegerField()
    stock = models.IntegerField(validators=[validar_stock])
    disponible = models.BooleanField(blank=True, default=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    categoria = models.ForeignKey(CategoriaLibro, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo


class Prestamo(models.Model):
    nombre_estudiante = models.CharField(max_length=120)
    email_estudiante = models.EmailField()
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)
    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_devolucion = models.DateField(blank=True, null=True)
    estado = models.CharField(max_length=20, choices=EstadoPrestamo.choices,
                              default=EstadoPrestamo.ACTIVO)

    def __str__(self):
        return f"{self.nombre_estudiante} - {self.libro}"
