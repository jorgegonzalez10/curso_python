import requests
from rich.console import Console
console = Console()
URL = "https://api.openweathermap.org/data/2.5/weather"

ciudad = []

menu = ["Consultar clima", "Ver historial","Salir" ]

while True:
    console.rule("CONSULTA EL CLIMA")
    for index, m in enumerate(menu):
        console.print(f"[blue]{index + 1}. {m}")
    respuesta = int(input("Seleccione una opcion: "))
    console.clear()

    if respuesta == 1:
        busqueda = input("Ingrese ciudad: ")
        ciudad.append(busqueda)
        query_str = {
        "q" : ciudad[-1],
        "appid": "a3a5c71371faef6264dbbaecee8e770c",
        "units": "metric"
    }
        response = requests.get(URL, params=query_str)
        clima = response.json()
        console.print(f"[bold underline bright_magenta]{clima['name']}")
        console.print(f"[bold underline bright_magenta]Temperatura: {clima['main']['temp']}C")
        console.print(f"[bold underline bright_magenta]Sensacion Termica: {clima['main']['feels_like']}")
        console.print(f"[bold underline bright_magenta]Humedad: {clima['main']['humidity']}%")
        console.print(f"[bold underline bright_magenta]Viento: {clima['wind']['speed']}%")
        console.print(f"[bold underline bright_magenta]Clima: {clima['weather'][0]['main']}")
    elif respuesta == 2:
        for city in ciudad:
            query_str = {
                "q" : city,
                "appid": "a3a5c71371faef6264dbbaecee8e770c",
                "units": "metric"
            }
            response = requests.get(URL, params=query_str)
            clima = response.json()
            console.print(f"[bold underline bright_magenta]{clima['name']} - {clima['main']['temp']}C - {clima['weather'][0]['main']}")
    elif respuesta == 3:
        console.print("[yellow]Saliendo del sistema...")
        break
