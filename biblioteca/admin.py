from django.contrib import admin

from .models import Autor, CategoriaLibro, Libro, Prestamo

admin.site.register(Autor)
admin.site.register(CategoriaLibro)


class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'isbn', 'stock', 'disponible', 'autor', 'categoria')
    ordering = ('titulo',)
    search_fields = ('titulo', 'isbn')
    list_filter = ('disponible', 'categoria')


class PrestamoAdmin(admin.ModelAdmin):
    list_display = ('nombre_estudiante', 'libro', 'estado', 'fecha_prestamo')
    list_filter = ('estado', 'fecha_prestamo')


admin.site.register(Libro, LibroAdmin)
admin.site.register(Prestamo, PrestamoAdmin)
