print("hola".upper()) # en python los parentesis son obligatorios para los metodos, con DIR. vemos todos los metodos
print(dir("hola"))
print("hola".capitalize())
print("hola".casefold())
print("hola".center(10))
print("hola".count("o"))
print("hola".encode())
print("hola".endswith("a"))
print("hola".expandtabs())
print("hola".find("o"))
print("hola".format())
print("hola".format_map({}))
print("hola".index("o"))
print("hola".isalnum())
print("hola".isalpha())
print("hola".isascii())
print("hola".isdecimal())
print("hola".isdigit())
print("hola".isidentifier())
print("hola".islower())
print("hola".isnumeric())
print("hola".isprintable())
print("hola".isspace())
print("hola".istitle())
print("hola".isupper())
print("hola".join(["a", "b", "c"]))
print("hola".ljust(10))
print("hola".lower())
print("hola".lstrip())
print("hola".partition("o"))
print("hola".removeprefix("h"))
print("hola".removesuffix("a"))
print("hola".replace("o", "0"))
print("hola".rfind("o"))
print("hola".rindex("o"))
print("hola".rjust(10))
print("hola".rpartition("o"))
print("hola".rsplit("o"))
print("hola".rstrip())
print("hola".split("o"))
print("hola".splitlines())
print("hola".startswith("h"))
print("hola".strip())
print("hola".swapcase())
print("hola".title())
print("hola".upper())
print("hola".zfill(10))


texto = "hola"
"""
for letra in texto:
    print(letra)
"""
if "h" in texto:
    print("encontre la letra h")

for index, letra in enumerate(texto):
    print(index, letra)

# A esto se le llama indexacion

print(texto[0])
print(texto[-1])

# A esto se le llama slicing

print(texto[0:3]) # el ultimo numero no lo incluye
print(texto[1:3]) # si encuentra [1:] sin numero, incluye hasta el final todos los numeros, si no no incluye el ultimo
print(texto[:1])

#convertir un string en una lista

print(list(texto))

lista = ["h","o","l","a"]

# convertir lista en string
print("".join(lista))

texto2 = "hola mundo"
print(texto2.split())
