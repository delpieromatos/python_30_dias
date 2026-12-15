"""
Enunciado:
Elige una entidad o temática de tu preferencia (por ejemplo: un videojuego, una mascota, 
un libro, un vehículo, un personaje o un producto). Declara al menos 4 variables que 
representen sus propiedades usando los 4 tipos primitivos (int, float, str, bool). 
Imprime un reporte o ficha limpia donde cada campo muestre su valor junto al tipo de dato obtenido mediante type().
"""

# Registro de datos de un gato
nombre = "Pelusa"
edad = 3
estatura = 23.5
es_naranja = True

# Generación de reporte impreso
print("========================================")
print("            FICHA DESCRIPTIVA            ")
print("========================================")
print(f"Nombre: {nombre}    | Tipo: {type(nombre)}")
print(f"Edad: {edad} años      | Tipo: {type(edad)}")
print(f"Estatura: {estatura} cm | Tipo: {type(estatura)}")
print(f"Es naranja: {es_naranja}  | Tipo: {type(es_naranja)}")
print("========================================")
