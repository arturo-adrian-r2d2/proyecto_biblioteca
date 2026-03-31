# Proyecto Biblioteca

API REST desarrollada con Django y Django REST Framework para gestionar una biblioteca. El sistema permite administrar autores, categorias, libros y prestamos, incluyendo validaciones de negocio y documentacion con Swagger.

## Requisitos

- Python 3.12 o superior
- `pip`
- Entorno virtual recomendado

## Tecnologias

- Django 6
- Django REST Framework
- PostgreSQL

## Instalacion

1. Clonar el repositorio y entrar a la carpeta del proyecto.
2. Crear un entorno virtual.

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

4. Crear una base de datos PostgreSQL.

Ejemplo:

```sql
CREATE DATABASE biblioteca_db;
```

5. Configurar variables de entorno para la conexion:

### Windows PowerShell

```powershell
$env:DB_NAME="biblioteca_db"
$env:DB_USER="postgres"
$env:DB_PASSWORD="postgres"
$env:DB_HOST="localhost"
$env:DB_PORT="5432"
```

6. Aplicar migraciones:

```powershell
python manage.py migrate
```

7. Crear un superusuario para acceder al admin y obtener credenciales:

```powershell
python manage.py createsuperuser
```

## Como levantar el proyecto

Con el entorno virtual activo, ejecutar:

```powershell
python manage.py runserver
```

El proyecto quedara disponible en:

- `http://127.0.0.1:8000/`
- Panel de administracion: `http://127.0.0.1:8000/admin/`
- Schema OpenAPI: `http://127.0.0.1:8000/api/swagger.json`
- Swagger UI: `http://127.0.0.1:8000/api/swagger/`
- ReDoc: `http://127.0.0.1:8000/api/redoc/`

## Endpoints principales

Base URL: `http://127.0.0.1:8000/api/biblioteca/`

- `GET, POST /autores`
- `GET, PUT, DELETE /autores/<id>`
- `GET, POST /categorias`
- `GET, PUT, DELETE /categorias/<id>`
- `GET, POST /libros`
- `GET, PUT, DELETE /libros/<id>`
- `GET, POST /prestamos`
- `GET, PUT, DELETE /prestamos/<id>`
- `GET /prestamos/activos`

## Swagger y Postman

- El proyecto expone un schema OpenAPI en `http://127.0.0.1:8000/api/swagger.json`
- La documentacion interactiva queda en `http://127.0.0.1:8000/api/swagger/`
- La vista ReDoc queda en `http://127.0.0.1:8000/api/redoc/`
- Tambien incluye la coleccion `postman_collection.json` para importar directamente en Postman

## Base de datos

El proyecto esta configurado para PostgreSQL desde [`app/settings.py`](./app/settings.py).

## Notas

- El endpoint de prestamos descuenta stock automaticamente cuando se crea un prestamo activo.
