def evaluar_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso de una sesión."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_tabla_sesiones(titulo, lista_sesiones):
    """Muestra una tabla formateada con los datos de las sesiones."""
    print(f"\n=== {titulo} ===")
    if not lista_sesiones:
        print("No hay sesiones registradas en esta sección.")
        return

    print(f"{'ID Cliente':<12} | {'Duración (s)':<14} | {'Clics':<7} | {'Clasificación'}")
    print("-" * 55)

    for id_cliente, duracion, clics in lista_sesiones:
        clasificacion = evaluar_compromiso(duracion, clics)
        print(f"{str(id_cliente):<12} | {duracion:<14} | {clics:<7} | {clasificacion}")


# Datos iniciales (al menos 5 sesiones: [ID, Duración (s), Clics])
sesiones = [
    [1, 240, 12],
    [2, 45, 5],
    [3, 150, 6],
    [4, 300, 2],
    [5, 195, 9],
]

# Lista para guardar únicamente las sesiones nuevas ingresadas
nuevas_sesiones = []

# Mostrar la información actual antes de agregar nuevas sesiones
mostrar_tabla_sesiones("SESIONES Y CLIENTES ACTUALES (INICIALES)", sesiones)

# Permitir agregar nuevas sesiones por teclado si el usuario lo desea
while True:
    agregar = input("\n¿Deseas ingresar una nueva sesión? (s/n): ").strip().lower()
    if agregar != "s":
        break

    id_cliente = input("ID del cliente: ").strip()
    if not id_cliente:
        print("El ID del cliente no puede estar vacío.")
        continue

    try:
        duracion = int(input("Duración de la sesión (en segundos): "))
        clics = int(input("Número de clics: "))
        if duracion < 0 or clics < 0:
            print("La duración y el número de clics deben ser valores positivos.")
            continue
    except ValueError:
        print("Error: ingresa números enteros válidos para la duración y los clics.")
        continue

    nueva_sesion = [id_cliente, duracion, clics]
    sesiones.append(nueva_sesion)
    nuevas_sesiones.append(nueva_sesion)
    print(f"Sesión del cliente '{id_cliente}' agregada correctamente.")

# Mostrar informe final con todo consolidado y el detalle de los nuevos registros
mostrar_tabla_sesiones("INFORME GENERAL DE COMPROMISO (TODAS LAS SESIONES)", sesiones)
mostrar_tabla_sesiones("NUEVOS CLIENTES Y SESIONES INSERTADOS", nuevas_sesiones)
