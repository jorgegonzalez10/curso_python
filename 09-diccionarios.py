# A diferencia de ruby los diciionarios deben ser: string, integer, float y tupla, Aqui no existen los symbols, por ejemplo nombre:
diccionario = {
    "nombre": "andres",
    "age": 25,
}

print(diccionario["nombre"])
# print(diccionario["apellido"]) # si la key no existe, recibire un error. para evitar este error podemos decir diccionario.get("apellido")
print(diccionario.get("apellido", "no existe"))
diccionario["ciudad"] = "madrid" # Agregar una nueva key
print(diccionario["ciudad"])

# Para eliminar usamos el metodo del

# del diccionario["ciudad"]
# print(diccionario)

# diccionario.pop("age")
# print(diccionario)

diccionario.pop("apellido", None) #cuando la jey no existe

#diccionario.clear() #para borrar todo el hash
#print(diccionario)

#Recorrer diccionario

for clave in diccionario:
    print(clave)

for valor in diccionario.values():
    print(valor)

for clave, valor in diccionario.items():
    print(clave, valor)

print(diccionario.keys(), diccionario.values(), diccionario.items())


#Validaciones

print("nombre" in diccionario) # Devuelve True
print("apellido" not in diccionario)

students = [
    {
        "name": "jorge",
        "hobbies": ["musica", "deportes", "programar"],
        "qualifications": {"math": 10,
                           "historia": 10}
    }
]

print(students[0]["qualifications"].items())

# Para copiar se utiliza el nombre del diccionario con el metodo copy()

students.copy()

persona = {

}

persona["nombre"] = "andres"
print(persona)

persona["ciudad"] = {"direccion1": "calle 10", "direccion2": "Av.5"}
print(persona)

# Comparar diccionarios

{"name": "pedro"} == {"name": "pedro"}
print(students == persona)
