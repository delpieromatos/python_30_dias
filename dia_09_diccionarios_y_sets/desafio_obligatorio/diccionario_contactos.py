"""
Objetivo: Crear un script que administre una agenda de 
contactos telefónicos utilizando un diccionario.

Requisitos:
1. Crea un diccionario inicial llamado `contactos` con al 
menos 2 contactos (ej. `"Ana": "987654321"`, `"Carlos": "912345678"`).
2. Agrega un nuevo contacto asignando una nueva pareja clave-valor 
(ej. `contactos["Elena"] = "955443322"`).
3. Modifica el número de un contacto existente asignándole un nuevo valor a su clave.
4. Elimina un contacto de la agenda utilizando `.pop()`.
5. Imprime en pantalla el diccionario final actualizado y la cantidad 
total de contactos registrados usando `len()`.
"""

# Crear diccionario 'contactos'
contactos = {
    "Ana": "954254", 
    "Juan": "913842"
    }

# Agregar un nuevo contacto (Clave - Valor)
contactos["Elena"] = "934155"

# Modifica el número de contacto (valor)
contactos["Ana"] = "932454"

# Eliminar contacto con .pop
contactos.pop("Juan")

# Imprimir resultados
print(f"Agenda actualizada: {contactos}")
print(f"Cantidad total de contactos: {len(contactos)}")