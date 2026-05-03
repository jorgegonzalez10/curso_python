import requests

URL = "https://www.omdbapi.com"

busqueda = input("ingresa la pelicula que quieres buscar?")
query_str = {
    "apikey": "a8caeec1",
    "s": busqueda
    }

response = requests.get(URL, params=query_str)
movies = response.json()

for resp in movies["Search"]:
    print(resp["Title"])
