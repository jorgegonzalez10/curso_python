from rich.console import Console

console = Console()
envios = []
menu = ["Registrar nuevo envío ", "Ver todos los envíos","Buscar envío por código", "Actualizar estado de envío",  "Ver envíos urgentes", "Ver resumen general", "Eliminar envío", "[red]Salir"  ]
estados = ["Pendiente", "Transito", "Entregado"]

def urgente():
   envio["costo"] = envio["peso"] * 1500
   if envio["urgente"].strip().lower() == "si" and envio["valor"] >= 50000:
        envio["costo"] *= 1.5
        envio["costo"] *= 1.05
   if envio["urgente"].strip().lower() == "si":
        envio["costo"] *= 1.5
   elif envio["valor"] >= 50000:
        envio["costo"] *= 1.05
   return envio["costo"]

def envios_all():
    console.rule("LISTA DE ENVÍOS")
    for envio in envios:
        console.print(f"Codigo: {envio['codigo']}")
        console.print(f"Cliente: {envio['nombre']}")
        console.print(f"Peso: {envio['peso']}")
        console.print(f"Valor: ${envio['valor']}")
        console.print(f"Urgente: {envio['urgente']}")
        console.print(f"Costo: ${envio['costo']}")
        console.print(f"Estado Actual: {envio['historial'][-1]}")
        console.print(f"Historial: {envio['historial']}")
        console.print("-" * 30)

def buscar_envio_por_codigo(codigo):
    for envio in envios:
        if envio['codigo'] == codigo:
            estado = envio['historial'][-1] if envio['historial'] else "Sin estado"
            console.print("[green]✔ Envío encontrado:")
            console.print(f"Cliente: {envio['nombre']}")
            console.print(f"Peso: {envio['peso']} kg")
            console.print(f"Valor: ${envio['valor']}")
            console.print(f"Urgente: {envio['urgente']}")
            console.print(f"Costo: ${envio['costo']}")
            console.print(f"Estado: {estado}")
            console.print(f"Historial: {envio['historial']}")
            return  # importante: salir cuando lo encuentra
    console.print("[red]❌ Envío no encontrado")

def actualizar_estado():
    codigo = input("Ingrese código de envío: ").upper()

    for envio in envios:
        if envio['codigo'].upper() == codigo:
            estado_actual = envio['historial'][-1] if envio['historial'] else "Sin estado"

            console.print(f"Estado actual: {estado_actual}")

            console.print("Seleccione nuevo estado:")
            console.print("1. Pendiente")
            console.print("2. En tránsito")
            console.print("3. Entregado")

            opcion = input("Opción: ").strip()

            estados = {
                "1": "Pendiente",
                "2": "En tránsito",
                "3": "Entregado"
            }

            if opcion in estados:
                nuevo_estado = estados[opcion]

                # ✅ agregar al historial
                envio['historial'].append(nuevo_estado)

                console.print("✔ Estado actualizado correctamente")
                console.print(f"Nuevo estado: {nuevo_estado}")
            else:
                console.print("❌ Opción inválida")

            return

    console.print("❌ Envío no encontrado")

while True:

    console.rule("SISTEMA DE ENVIOS")
    for index, m in enumerate(menu):
        console.print(f"[blue]{index + 1}. {m}")

    respuesta = int(input("Seleccione una opcion: "))
    console.clear()

    if respuesta == 1:
        envio = {}
        console.rule("[bold blue]REGISTRO DE ENVÍO")
        envio["codigo"] = (input("Ingrese código de envío: "))
        envio["nombre"] = input("Ingrese nombre del cliente: ")
        envio["peso"] = int(input("Ingrese peso del paquete (kg): "))
        envio["valor"] = int(input("Ingrese valor declarado($): "))
        envio["urgente"] = (input("¿Es envío urgente? (si/no):" ))
        console.print("[green]:heavy_check_mark: Envío registrado correctamente")
        envio["historial"] = []
        envio["historial"].append(estados[0])
        console.print(f"[green]Costo calculado: ${urgente()}")
        console.print(f"[green]Estado inicial: {estados[0]}")
        envios.append(envio)
    elif respuesta == 2:
        envios_all()
    elif respuesta == 3:
        codigo = input("Ingrese código de envío: ")
        buscar_envio_por_codigo(codigo)
    elif respuesta == 4:
        actualizar_estado()
    # elif respuesta ==5:
