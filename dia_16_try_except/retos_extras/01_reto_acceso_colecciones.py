"""
Objetivo:
Controlar errores comunes al consultar listas y diccionarios (`IndexError` y `KeyError`) 
capturando el detalle del error en una variable con `as error`.

Requisitos:
1. Crea una lista `lenguajes = ["Python", "JavaScript", "SQL"]` y un 
diccionario `perfil = {"nombre": "Ana", "nivel": "Intermedio"}`.
2. En un primer bloque `try-except`, intenta acceder a un índice inexistente 
(por ejemplo, `lenguajes`) y captura `IndexError as error` imprimiendo 
un mensaje junto con `{error}`.
3. En un segundo bloque `try-except`, intenta acceder a una clave que no existe 
(por ejemplo, `perfil["edad"]`) y captura `KeyError as error` mostrando qué clave falló.
"""

# Crear lista 'lenguajes'
lenguajes = ["Python", "JavaScript", "SQL"]

# Crear diccionario
perfil = {
    "nombre": "Ana",
    "nivel": "Intermedio"
}

# Aplicar dos try - except
print("-" * 54)
try:
    lenguajes[5]
except IndexError as error:
    print(f"Error. Índice inexistente: {error}")
print("-" * 54)
try:
    perfil["edad"]
except KeyError as error:
    print(f"Error. Clave no encontrada: {error}")
print("-" * 54)