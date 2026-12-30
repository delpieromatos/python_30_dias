"""
Objetivo:
Practicar los valores por defecto y los argumentos por palabra 
clave para cambiar el orden al llamar a una función.

Requisitos:
1. Define una función llamada `crear_perfil(nombre, rol, lenguaje="Python")` 
que retorne una cadena formateada con esos tres datos.
2. Llámala una vez omitiendo el tercer argumento para que 
use `"Python"` por defecto.
3. Llámala una segunda vez cambiando el orden de los argumentos mediante sus 
palabras clave (por ejemplo: `lenguaje="JavaScript", rol="Frontend", nombre="Lucía"`).
4. Imprime ambos resultados en consola.
"""

# Crear función 'def'
def crear_perfil(nombre, rol, lenguaje = "Python"):
    return (f"Nombre: {nombre} | Rol: {rol} | Lenguaje: {lenguaje}")

perfil_1 = crear_perfil("Luis", "Backend")

# Cambiar valores
perfil_2 = crear_perfil(lenguaje="JavaScript", rol="Frontend", nombre="Lucía")

# Imprimir ambos resultados
print(f"Primer perfil: {perfil_1}")
print(f"Segundo perfil: {perfil_2}")