from rich.console import Console
from rich.table import Table

console = Console() #para instanciar un obejto se utilizan los parentesis

console.input("[red]hola mundo")

console.clear()

console.rule("sistema de gestion", align= "left")

table = Table(
    title = "tabla_1",
    caption = "Datos extraidos de la tabla envio",
    row_styles = ["none", "dim"],
    show_lines = True,
    expand = True
)

table.add_column("Numero de envio")
table.add_column("Direccion de envio")
table.add_column("costo del envio")
table.add_row("123456", "calle 13", "1500")

console.print(table)


# Api KEY = 9b80bf6a29c14f36ad4a04b50c5f35bf


{
"documentation": "https://opencagedata.com/api",
"licenses": [],
"rate": {},
"results": [
{},
{},
{},
{},
{},
{},
{
"annotations": {},
"bounds": {},
"components": {},
"confidence": 7,
"formatted": "Dallas, Georgia, Estados Unidos de América",
"geometry": {}
},
{},
{},
{}
],
"status": {},
"stay_informed": {},
"thanks": "For using an OpenCage API",
"timestamp": {},
"total_results": 10
}
