"""
Sistema de Gestión de Productos - Librería
Autor: Javiera
"""

from modulos.menu import ejecutar_menu


def main():
    productos = []
    codigos_registrados = set()

    print("===================================")
    print("  Sistema de Gestión de Librería  ")
    print("===================================")

    ejecutar_menu(productos, codigos_registrados)


if __name__ == "__main__":
    main()
