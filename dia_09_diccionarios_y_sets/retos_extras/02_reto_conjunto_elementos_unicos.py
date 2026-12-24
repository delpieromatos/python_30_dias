"""
Objetivo: 
Filtrar elementos duplicados de una lista convirtiéndola 
a un `set` y realizar operaciones de consulta y modificación.

Requisitos:
1. Crea una lista llamada `lenguajes_lista` con elementos repetidos 
(ej. `["Python", "Java", "Python", "C++", "Java", "JavaScript"]`).
2. Convierte la lista a conjunto usando `set()` 
(ej. `lenguajes_set = set(lenguajes_lista)`).
3. Agrega un nuevo lenguaje al conjunto con `.add()`.
4. Elimina un lenguaje existente con `.remove()`.
5. Comprueba si un lenguaje específico (ej. `"Python"`) está en el 
conjunto usando `in` e imprime el resultado booleano.
6. Imprime en consola la lista original, el conjunto final y la cantidad 
de elementos únicos usando `len()`.
"""

# Crear lista
lenguajes_lista = ["Python", "Java", "Python", "C++", "Java", "JavaScript"]

# Convertir a conjunto usando set()
lenguajes_set = set(lenguajes_lista)

# Agregar nuevo lenguaje
lenguajes_set.add("C#")

# Eliminar elemento
lenguajes_set.remove("Python")

# Comprobar lenguaje con 'in'
print(f"¿'Python' está en el set?: {'Python' in lenguajes_set}")

# Imprimir resultados
print(f"Lista original: {lenguajes_lista}")
print(f"Set actualizado: {lenguajes_set}")
print(f"Cantidad de elementos únicos: {len(lenguajes_set)}")