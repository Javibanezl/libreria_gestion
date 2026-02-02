"""
Módulo de gestión de datos
Funciones para manejar productos de la librería
"""

from modulos.datos_basicos import pedir_texto, pedir_entero
from modulos.validaciones import (
    validar_precio,
    validar_stock,
    validar_categoria,
    validar_codigo_unico
)

# Tupla de categorías (inmutable)
CATEGORIAS = (
    "Papelería",
    "Lápices",
    "Manualidades",
    "Oficina",
    "Escolar"
)


def agregar_producto(productos, codigos_registrados):
    """
    Agrega un nuevo producto a la lista
    """
    print("\n--- Agregar producto ---")

    codigo = pedir_texto("Código del producto: ")

    if not validar_codigo_unico(codigo, codigos_registrados):
        return

    nombre = pedir_texto("Nombre del producto: ")
    categoria = pedir_texto("Categoría: ")

    if not validar_categoria(categoria, CATEGORIAS):
        return

    precio = pedir_entero("Precio: ")
    if not validar_precio(precio):
        return

    stock = pedir_entero("Stock: ")
    if not validar_stock(stock):
        return

    producto = {
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "stock": stock
    }

    productos.append(producto)
    codigos_registrados.add(codigo)

    print("✅ Producto agregado correctamente.")


def listar_productos(productos):
    """
    Muestra todos los productos registrados
    """
    print("\n--- Lista de productos ---")

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print(
            f"Código: {producto['codigo']} | "
            f"Nombre: {producto['nombre']} | "
            f"Categoría: {producto['categoria']} | "
            f"Precio: ${producto['precio']} | "
            f"Stock: {producto['stock']}"
        )


def buscar_producto(productos, codigo):
    """
    Busca un producto por su código
    """
    for producto in productos:
        if producto["codigo"] == codigo:
            return producto
    return None


def eliminar_producto(productos, codigos_registrados):
    """
    Elimina un producto por código
    """
    print("\n--- Eliminar producto ---")
    codigo = pedir_texto("Ingrese el código del producto a eliminar: ")

    producto = buscar_producto(productos, codigo)

    if producto:
        productos.remove(producto)
        codigos_registrados.remove(codigo)
        print("✅ Producto eliminado correctamente.")
    else:
        print("❌ Producto no encontrado.")
