# Calculo de envio de carga(fedex)

"""
    Recibir el nombre de un cliente(string)
    Peso del paquete kg (float)
    Distancia en km (float)
    tipo de envio normal o express (string)
    Valor del paquete (float)
    Cliente empresa (boolean)

    La tarifa base normal es 500$ por kg, en express 800$ por kg
    El costo por distancia es de 50$ por km
    Luego va a tener un seguro, si el valor declarado es mayor a 100_000$ se le agrega un 2% al valor declarado
    Si el cliente es empresa tendra un descuento del 15%, pero para cualquiera si el peso sobre pasa los 20kg tendra un descuento de 10%
    Si el peso es mayor a 50kg el envio sera rechazado
    Si la distancia es mayor a 2000km y el envio es express debe enviar un mensaje que no esta permitido

"""
nombre = input("Nombre ")
tipo = input("Tipo (normal/express): ")
distancia = int(input("Distancia a transportar en km: "))
peso = int(input("Peso del paquete en kg: "))
valor = int(input("Valor del paquete: "))
cliente_empresa = input("Cliente empresa? (y/n)")

if cliente_empresa == "n":
    cliente_empresa = False

if valor >= 100000 and cliente_empresa == "y" and tipo == "normal" :
    seguro = valor * 0.02
    valor = valor + seguro
    subtotal_normal = 500 * peso + 50 * distancia + seguro
    descuento_normal = subtotal_normal * 0.15
    total_normal = subtotal_normal - descuento_normal
elif valor >= 100000 and cliente_empresa == "y" and peso >= 20 and tipo == "normal":
    seguro = valor * 0.02
    valor = valor + seguro
    subtotal_normal = 500 * peso + 50 * distancia + seguro
    descuento_normal = subtotal_normal * 0.35
    total_normal = subtotal_normal - descuento_normal
elif valor >=  100000 and cliente_empresa == "n" and tipo == "normal" and peso >= 20:
    seguro = valor * 0.02
    valor = valor + seguro
    subtotal_normal = 500 * peso + 50 * distancia + seguro
    descuento_normal = subtotal_normal * 0.10
    total_normal = subtotal_normal - descuento_normal
elif cliente_empresa == "y" and tipo == "normal":
    subtotal_normal = 500 * peso + 50 * distancia
    descuento_normal = subtotal_normal * 0.15
    total_normal = subtotal_normal - descuento_normal
elif cliente_empresa == "y" and tipo == "normal" and peso >= 20:
    subtotal_normal = 500 * peso + 50 * distancia
    descuento_normal = subtotal_normal * 0.10
    total_normal = subtotal_normal - descuento_normal
elif cliente_empresa == "n" and tipo == "normal":
    subtotal_normal = 500 * peso + 50 * distancia
    descuento_normal = 0
    total_normal = subtotal_normal - descuento_normal
elif valor >= 100000 and cliente_empresa == "y" and tipo == "express" :
    seguro = valor * 0.02
    valor = valor + seguro
    subtotal_express = 800 * peso + 50 * distancia + seguro
    descuento_express = subtotal_express * 0.15
    total_express = subtotal_express - descuento_express
elif valor >= 100000 and cliente_empresa == "y" and peso >= 20 and tipo == "express":
    seguro = valor * 0.02
    valor = valor + seguro
    subtotal_express = 800 * peso + 50 * distancia + seguro
    descuento_express = subtotal_express * 0.35
    total_express = subtotal_express - descuento_express
elif valor >= 100000 and cliente_empresa == "n" and tipo == "express" and peso >= 20:
    seguro = valor * 0.02
    valor = valor + seguro
    subtotal_express = 800 * peso + 50 * distancia + seguro
    descuento_express = subtotal_express * 0.10
    total_express = subtotal_express - descuento_express
elif cliente_empresa == "y" and tipo == "express":
    subtotal_express = 800 * peso + 50 * distancia
    descuento_express = subtotal_express * 0.15
    total_express = subtotal_express - descuento_express
elif cliente_empresa == "y" and tipo == "express" and peso >= 20:
    subtotal_express = 800 * peso + 50 * distancia
    descuento_express = subtotal_express * 0.10
    total_express = subtotal_express - descuento_express
elif cliente_empresa == "n" and tipo == "express":
    subtotal_express = 800 * peso + 50 * distancia
    descuento_express = 0
    total_express = subtotal_express - descuento_express


if distancia > 2000 and tipo == "express":
    print("No esta permitido")
elif peso > 50:
    print("Envio rechazado")
else:
    print("Nombre: " + nombre)
    print("Tipo " + tipo)

if tipo == "normal":
    print(f"Subtotal:  {subtotal_normal}" )
    print(f"Descuento: {descuento_normal}")
    print(f"Total: {total_normal}")
elif tipo == "express":
    print(f"Subtotal: {subtotal_express}" )
    print(f"Descuento: {descuento_express}")
    print(f"Total: {total_express}")
