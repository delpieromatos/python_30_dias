#==========================================
# DÍA 9: Diccionarios y Conjuntos (Sets)
# FECHA: 23/12/2026
#==========================================

"""
Objetivo:
Explorar parejas clave-valor en diccionarios y colecciones únicas en sets.
"""

# 1. DICCINARIOS (Pares Clave-Valor)
persona = {
    "nombre": "Carlos",
    "edad": 28,
    "ciudad": "Lima",
    "profesion": "desarrollador"
}
print(f"Diccionario inicial: {persona}")

# Acceso directo por clave y mediante .get()
print(f"Nombre: {persona['nombre']}")
print(f"Edad: {persona.get('edad')}")

# Agregar y modificar elementos
persona["edad"] = 30                    # Modifica clave existente
persona["email"] = "carlos@gmail.com"   # Agrega clave-valor

# Eliminar elementos con .pop()
profesion_removida = persona.pop("profesion")
print(f"Clave eliminada: 'profesion' ({profesion_removida})")
print(f"Diccionario final: {persona}")


# 2. CONJUNTOS / SETS (Elementos Únicos)
# Nota: "manzana" se repite en la definición, pero el set elimina duplicados
frutas = {"manzana", "banana", "naranja", "manzana"}
print(f"Set (sin duplicados): {frutas}")

# Agregar (.add) y eliminar (.remove)
frutas.add("uva")
frutas.remove("banana")
print(f"Set modificado: {frutas}")

# Comprobar si un eleemnto existe con 'in'
print(f"¿'manzana' está en el set?: {'manzana' in frutas}")