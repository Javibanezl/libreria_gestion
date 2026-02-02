# 📚 Sistema de Gestión de Productos – Librería

## 📝 Descripción del proyecto

Este proyecto corresponde a la evaluación del **Módulo 3** y consiste en el desarrollo de un **sistema de gestión de productos para una librería**, implementado en **Python** y ejecutado mediante consola.

El sistema permite administrar productos de una librería, facilitando el ingreso, visualización, búsqueda y eliminación de productos, aplicando los conceptos fundamentales vistos en el módulo.

---

## 🎯 Objetivo

Diseñar e implementar un sistema en Python que permita la gestión estructurada de productos, utilizando:

* estructuras de control
* funciones
* estructuras de datos
* modularización del código

Todo esto siguiendo buenas prácticas de programación y manteniendo un código claro y ordenado.

---

## ⚙️ Funcionalidades del sistema

El sistema permite:

* Agregar productos a la librería
* Listar todos los productos registrados
* Buscar un producto por su código
* Eliminar productos existentes
* Salir del sistema mediante un menú interactivo

Cada producto contiene la siguiente información:

* Código (único)
* Nombre
* Categoría
* Precio (entero, en pesos chilenos)
* Stock disponible

---

## 🧩 Estructuras de datos utilizadas

* **Listas (`list`)**: almacenamiento de todos los productos
* **Diccionarios (`dict`)**: representación individual de cada producto
* **Tuplas (`tuple`)**: definición de categorías fijas de productos
* **Conjuntos (`set`)**: control de códigos únicos para evitar duplicados

---

## 🗂️ Estructura del proyecto

```
libreria_gestion/
│
├── main.py
├── README.md
│
└── modulos/
    ├── __init__.py
    ├── datos_basicos.py
    ├── validaciones.py
    ├── gestion_datos.py
    ├── menu.py
    └── funciones_utiles.py
```

---

## 📦 Descripción de los módulos

* **main.py**: Punto de entrada del sistema.
* **datos_basicos.py**: Captura de datos ingresados por el usuario.
* **validaciones.py**: Validación de reglas del negocio.
* **gestion_datos.py**: Lógica de gestión de productos.
* **menu.py**: Control del flujo principal mediante un menú interactivo.
* **funciones_utiles.py**: Funciones reutilizables para mejorar la presentación y experiencia del usuario.

---

## ▶️ Ejecución del programa

1. Abrir el proyecto en Visual Studio Code.
2. Ejecutar el archivo `main.py`.
3. Interactuar con el menú mostrado en consola.

---

## 🛠️ Tecnologías utilizadas

* Python 3
* Visual Studio Code

---

## 👩‍💻 Autora

**Javiera**

Proyecto desarrollado como parte del proceso de aprendizaje en programación con Python.

---

## 🚀 Observaciones finales

Este proyecto demuestra la aplicación práctica de los contenidos del módulo, reforzando el uso de programación estructurada, modularización y buenas prácticas en Python.
