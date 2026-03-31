from django.core.exceptions import ValidationError
import re


def validar_isbn(value):
    if not re.match(r'^[0-9-]+$', value):
        raise ValidationError("El ISBN solo debe contener numeros y guiones")
    if len(value) < 10 or len(value) > 17:
        raise ValidationError("El ISBN debe tener entre 10 y 17 caracteres")


def validar_stock(value):
    if value < 0:
        raise ValidationError("El stock no debe ser negativo")
