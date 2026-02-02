"""
Módulo de datos básicos
Funciones para capturar información del usuario
"""

def pedir_texto(mensaje):
    """
    Solicita un texto al usuario y lo retorna limpio
    """
    texto = input(mensaje).strip()
    return texto


def pedir_entero(mensaje):
    """
    Solicita un número entero al usuario
    """
    while True:
        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("❌ Error: debe ingresar un número entero.")

