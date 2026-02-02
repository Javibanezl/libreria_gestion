"""
Módulo de funciones útiles
Funciones generales del sistema
"""

def imprimir_titulo(texto):
    print("\n" + "=" * 40)
    print(texto.upper())
    print("=" * 40)


def pausar():
    input("\nPresione ENTER para continuar...")
