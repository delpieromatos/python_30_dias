"""
Objetivo:
Crear un módulo propio con varias funciones y reutilizarlo desde otro archivo usando tanto `import` completo como `from ... import ...`.

Requisitos:
1. Crea un módulo llamado operaciones.py (sin número al inicio) con tres funciones: `restar(a, b)`, `multiplicar(a, b)` y `saludar(nombre)`.
2. Crea el archivo principal modulo_propio.py en la misma carpeta.
3. Importa el módulo completo con `import operaciones` para usar `restar` y `multiplicar`.
4. Importa únicamente `saludar` usando `from operaciones import saludar` y llámala directamente.
"""

# Crear tres funciones
def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def saludar(nombre):
    print(f"Hola {nombre}. Ejecutando desde el módulo.")