lista_vacia = []
numeros = [1, 2, 3]
nombres = ["jorge", "rodrigo", "andres"]
mixta = ["nombre", True, 3, 3]

print(numeros[1])
for nombre in nombres:
    print(nombre)
for index, nombre in enumerate(nombres):
    print(f"el indice es: {index + 1}, y el nombre es: {nombre}")

nombres[1] = "maria"
print(nombres)

# Eliminar por valor

numeros.remove(2)
print(numeros)

# Eliminar por indice

del nombres[1]
print(nombres)

#eliminar por indice pero usando metodos

mixta.pop() # cuando no tiene numero borra el ultimo
print(mixta)

#agregar elementos a una lista

nombres.append("luis")
nombres.append("luisa")
nombres.append("johny")
print(nombres)

#agregar elementos en una posicion especifica

nombres.insert(1, "john")
print(nombres)

# Juntar dos listas, se le conoce como extender lista

mixta.extend(nombres)
print(mixta)

print(1 in numeros)

#contar elementos

print(mixta.count(3))

#ordenar una lista

print(numeros.sort()) #el sort destruye la lista original y la deja ordenada

sorted(numeros) # no modifica la lista original

nombres.reverse()
print(nombres) #el reverse destruye la lista original y la deja alreves


print(nombres[0:2])

print(nombres[::1])

lista_1 = [1,2,3]
# lista_2 = lista_1
lista_2 = lista_1.copy()

lista_2.append(4)
print(lista_1)


#list comprehension

dobles = []
for numero in numeros:
    dobles.append(numero * 2)

print(dobles)


dobles = [numero * 2 for numero in numeros if numero > 0] # las list comprehensioon siempre llevan corchetes de apertura y cierre
print(dobles)
