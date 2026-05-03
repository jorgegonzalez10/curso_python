from rich import print
from rich.console import Console
import random

opciones = ["piedra", "papel", "tijera"]

while True:

    respuesta = input("Piedra, Papel o Tijera?: ")
    respuesta_bot = random.choice(opciones)
    print(f"{respuesta_bot}")
    if respuesta == respuesta_bot:
        print("empate, juega de nuevo")
    elif respuesta == opciones[0]:
        if respuesta_bot == opciones[2]:
            print("Piedra aplasta a tijera, ganaste.")
        else:
            print("Papel cubre a piedra, perdiste.")
    elif respuesta == opciones[1]:
        if respuesta_bot == opciones[0]:
            print("Papel cubre a piedra, ganaste.")
        else:
            print("Tijera corta a papel, perdiste.")
    elif respuesta == opciones[2]:
        if respuesta_bot == opciones[1]:
            print("Tijera corta a papel, ganaste.")
        else:
            print("Piedra aplasta a tijera. perdiste")

    play_again = input("Play again? (y/n)")
    if play_again.lower() != "y":
        break
