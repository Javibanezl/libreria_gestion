"""
Módulo de validaciones
Contiene funciones para validar datos del sistema
"""

def validar_precio(precio):
    """
    Valida que el precio sea mayor a 0
    """
    if precio > 0:
        return True
    else:
        print("❌ El precio debe ser mayor a 0.")
        return False


def validar_stock(stock):
    """
    Valida que el stock no sea negativo
    """
    if stock >= 0:
        return True
    else:
        print("❌ El stock no puede ser negativo.")
        return False


def validar_categoria(categoria, categorias_validas):
    """
    Valida que la categoría exista dentro de las categorías permitidas
    """
    if categoria in categorias_validas:
        return True
    else:
        print("❌ Categoría no válida.")
        return False


def validar_codigo_unico(codigo, codigos_registrados):
    """
    Valida que el código no esté repetido
    """
    if codigo not in codigos_registrados:
        return True
    else:
        print("❌ El código ya existe.")
        return False
