"""
Enunciado:
Crea una sola variable con un nombre genérico (ej. `mi_variable`, `dato`, `contenedor`). 
Asígnale sucesivamente valores correspondientes a los 4 tipos primitivos (int, float, str, bool). 
En cada paso de la reasignación, imprime su valor actual y demuestra con type() cómo Python 
adapta dinámicamente el tipo de la variable en tiempo de ejecución.
"""

# Creación de una variable mutable
contenedor = 200
print(f"Estado 1 (int)   | Valor: '{contenedor}'  | Tipo: {type(contenedor)}")

# Reasignación a float
contenedor = 85.5
print(f"Estado 2 (float) | Valor: '{contenedor}' | Tipo: {type(contenedor)}")

# Reasignación a texto
contenedor = "Reasignando a texto..."
print(f"Estado 3 (str)   | Valor: '{contenedor}' | Tipo: {type(contenedor)}")

# Reasignación a booleano
contenedor = True
print(f"Estado 4 (bool)  | Valor: '{contenedor}' | Tipo: {type(contenedor)}")
