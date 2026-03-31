from django.urls import path

from . import views


urlpatterns = [
    path('autores', views.AutorViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('autores/<int:pk>', views.AutorViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('categorias', views.CategoriaLibroViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('categorias/<int:pk>', views.CategoriaLibroViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('libros', views.LibroViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('libros/<int:pk>', views.LibroViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('prestamos', views.PrestamoViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('prestamos/<int:pk>', views.PrestamoViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('prestamos/activos', views.prestamos_activos),
]
