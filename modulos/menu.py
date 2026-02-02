"""
Módulo de menú
Controla el flujo principal del sistema
"""

from modulos.gestion_datos import (
    agregar_producto,
    listar_productos,
    eliminar_producto
)
from modulos.datos_basicos import pedir_texto
from modulos.funciones_utiles import imprimir_titulo, pausar


def mostrar_menu():
    imprimir_titulo("Menú principal")
    print("1. Agregar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")


def ejecutar_menu(productos, codigos_registrados):
    while True:
        mostrar_menu()
        opcion = pedir_texto("Seleccione una opción: ")

        if opcion == "1":
            imprimir_titulo("Agregar producto")
            agregar_producto(productos, codigos_registrados)
            pausar()

        elif opcion == "2":
            imprimir_titulo("Lista de productos")
            listar_productos(productos)
            pausar()

        elif opcion == "3":
            imprimir_titulo("Buscar producto")
            codigo = pedir_texto("Ingrese el código del producto: ")
            producto_encontrado = None

            for producto in productos:
                if producto["codigo"] == codigo:
                    producto_encontrado = producto
                    break

            if producto_encontrado:
                print(
                    f"\nCódigo: {producto_encontrado['codigo']}\n"
                    f"Nombre: {producto_encontrado['nombre']}\n"
                    f"Categoría: {producto_encontrado['categoria']}\n"
                    f"Precio: ${producto_encontrado['precio']}\n"
                    f"Stock: {producto_encontrado['stock']}"
                )
            else:
                print("❌ Producto no encontrado.")

            pausar()

        elif opcion == "4":
            imprimir_titulo("Eliminar producto")
            eliminar_producto(productos, codigos_registrados)
            pausar()

        elif opcion == "5":
            imprimir_titulo("Salida del sistema")
            print("👋 Gracias por usar el sistema de gestión de librería.")
            break

        else:
            print("❌ Opción no válida.")
            pausar()
