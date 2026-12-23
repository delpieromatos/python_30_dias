"""
Objetivo: 
Crear un script que administre una lista de productos de un inventario simple.

Requisitos:
1. Crea una lista inicial llamada `inventario` con al menos 3 productos (ej. `["Laptop", "Mouse", "Teclado"]`).
2. Agrega un nuevo producto usando `.append()`.
3. Modifica un elemento existente usando su posición/índice (ej. cambiar el producto en la posición `1`).
4. Elimina un producto por su nombre usando `.remove()`.
5. Muestra en pantalla la lista final y la cantidad total de elementos usando `len()`.
"""

# Crear lista inicial
inventario = ["Laptop", "Mouse", "Teclado"]

# Agregar un elemento (.append)
inventario.append("Auriculares")

# Modificiar un elemento mediante índice
inventario[1] = "Tablet"

# Eliminar un elemento (.remove)
inventario.remove("Laptop")

print(f"Lista final de productos: {inventario}")
print(f"Cantidad total de productos: {len(inventario)}")