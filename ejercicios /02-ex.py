from rich import print
from rich.console import Console

console = Console()
productos = []

while True:


    print( "[bold underline blue]---INVENTORY---[/bold underline blue]")

    print("1. Agregar Productos")
    print("2. Ver Productos")
    print("3. Actualizar Stock")
    print("4. Eliminar Producto")
    print("5. Resgitrar Venta")
    print("6. Reporte General")
    print("7. Salir")

    respuesta = int(input("Seleccione una opcion: "))
    console.clear()
    if respuesta == 1:
        print("[bold underline bright_cyan]---AGREGAR PRODUCTO---[/bold underline bright_cyan]")
        nombre = input("Nombre: ")
        precio = int(input("Precio: "))
        stock = int(input("Stock: "))
        productos.append([nombre, precio, stock])
        print("[green]✔ Producto agregado correctamente[/green]")
    elif respuesta == 2:
        print("[bold underline bright_green]---LISTA DE PRODUCTOS---[/bold underline bright_green]")
        for index, producto in enumerate(productos):
            print(f"[bold bright_green]{index + 1} - {producto[0]} - ${producto[1]} - Stock: {producto[2]}[/bold bright_green]")
    elif respuesta == 3:
        print("[bold underline bright_magenta]---ACTUALIZAR STOCK---[/bold underline bright_magenta]")
        producto_seleccionado = (int(input("Ingrese índice del producto: ")))
        indice = producto_seleccionado - 1
        if not (0 <= indice < len(productos)):
            print("[red]✖ Error: índice no válido[/red]")
        else:
            nuevo_stock = (int(input("Nuevo stock: ")))
            productos[indice][2] = nuevo_stock
            print("[green]✔Stock actualizado correctamente[/green]")
    elif respuesta == 5:
        print("[bold underline bright_yellow]---REGISTRAR VENTA---[/bold underline bright_yellow]")
        producto_seleccionado = (int(input("Ingrese índice del producto: ")))
        indice = producto_seleccionado - 1
        cantidad = (int(input("Cantidad a vender: ")))
        if not (0 <= indice < len(productos)):
            print("[red]✖ Error: índice no válido[/red]")
        elif productos[indice][2] < cantidad:
            print("[red]✖ Error: stock insuficiente[/red]")
            print(f"Stock disponible: {productos[indice][2]}")
        elif productos[indice][2] >= cantidad:
            total = productos[indice][1] * cantidad
            stock_restante = productos[indice][2] - cantidad
            productos[indice][2] = stock_restante
            print("[green] ✔ Venta realizada [/green]")
            print(f"[yellow]Total: ${total}[/yellow]")
            print(f"[yellow]Stock restante: {stock_restante}[/yellow]")
    elif respuesta == 4:
        print("[bold underline bright_green]---LISTA DE PRODUCTOS---[/bold underline bright_green]")
        for index, producto in enumerate(productos):
            print(f"[bold bright_green]{index + 1} - {producto[0]} - ${producto[1]} - Stock: {producto[2]}[/bold bright_green]")
        indice_removed = (int(input("Ingrese indice: ")))
        indice = indice_removed - 1
        indice2 = indice + 1
        if not (0 <= indice < len(productos)):
            print("[red]✖ Error: índice no válido[/red]")
        elif indice_removed == indice2:
            del productos[indice]
            print("[green]✔Producto eliminado correctamente[green]")
    elif respuesta == 6:
        print("[bold underline bright_white]---REPORTE GENERAL---[/bold underline bright_white]")
        for producto in productos:
            print(f"{producto[0]}: ")
            print(f"    Precio: ${producto[1]}")
            print(f"    Stock: {producto[2]}")
            valor_total = producto[1] * producto[2]
            print(f"    Valor Total: ${valor_total}")
            print("-" * 8)
        inventario_total = sum(producto[1] * producto[2] for producto in productos)
        print(f"[bold black on white]Valor total de inventario: {inventario_total}[/bold black on white]")
        print(f"[bold black on white]Cantidad de productos: {len(productos)}[/bold black on white]")
    elif respuesta == 7:
        print("Saliendo del sistema...")
        break
