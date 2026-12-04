# Roberto Ponce Paniagua - 4 Dic - VERSIÓN A

from pathlib import Path

import pandas as pd


CARPETA = Path(__file__).resolve().parent
# el excel original
ARCHIVO_ENTRADA = CARPETA / "PR01 Datos.xlsx"
# la copia del original
ARCHIVO_SALIDA = CARPETA / "PR01_Datos_actualizado.xlsx"
# tupla con lso grupos validos
GRUPOS_VALIDOS = ("DAW1", "DAW2")
TURNOS = ("Mañana", "Tarde")
ZONAS = ("Planta Baja", "Planta 1", "Planta 2")


def cargar_datos(ruta):
    # leemos todas las hojas del excel
    hojas = pd.read_excel(ruta, sheet_name=None, dtype=object, keep_default_na=False)
    datos = {}
    for nombre, tabla in hojas.items():
        tabla = tabla.replace("", None)
        # cada fila queda como un dicionario
        datos[nombre] = tabla.to_dict(orient="records")
    return datos


def guardar_datos(datos, ruta):
    # guardamos cada lista en su hoja
    with pd.ExcelWriter(ruta) as escritor:
        for nombre, filas in datos.items():
            pd.DataFrame(filas).to_excel(escritor, sheet_name=nombre, index=False)


def mostrar_alumnos(alumnos):
    for alumno in alumnos:
        print(f"{alumno['nombre']} {alumno['apellidos']} - {alumno['grupo_actual']}")
    print(f"Total de alumnos: {len(alumnos)}")

    # pedimos el grupo otra vez si no es valido
    grupo = input("Elige un grupo (DAW1 o DAW2): ").strip().upper()
    while grupo not in GRUPOS_VALIDOS:
        grupo = input("Grupo incorrecto. Escribe DAW1 o DAW2: ").strip().upper()

    print(f"Alumnos de {grupo}:")
    for alumno in alumnos:
        if alumno["grupo_actual"] == grupo:
            print(f"{alumno['nombre']} {alumno['apellidos']}")


def mostrar_estado_centro(datos):
    print("\nESTADO DEL CENTRO")
    # contamos solo al personal que sigue en el centro
    turnos_conserjes = []
    for conserje in datos["Conserjeria"]:
        if not conserje["fecha_salida"]:
            turnos_conserjes.append(conserje["turno"])

    turnos_limpieza = []
    puestos = []
    for persona in datos["Limpieza"]:
        if not persona["fecha_salida"]:
            turno = persona["turno"]
            zona = persona["zona_asignada"]
            turnos_limpieza.append(turno)
            puestos.append((zona, turno))

    alertas = []
    # hacen falta 2 conserjes por la mañana y 2 por la tarde
    if len(turnos_conserjes) < 4:
        alertas.append("Falta personal de conserjería.")
    for turno in TURNOS:
        if turnos_conserjes.count(turno) != 2:
            alertas.append("Conserjería necesita 2 peersonas en cada turno")
            break

    # en limpieza hacen falta 6 personas, 3 por turno
    if len(turnos_limpieza) < 6:
        alertas.append("Falta personal de limpieza.")
    elif len(turnos_limpieza) == 6:
        for turno in TURNOS:
            if turnos_limpieza.count(turno) != 3:
                alertas.append("Limpieza necesita 3 personas en cada turno")
                break

    # miramos si hay una persona de limpieza en cada planta y turno
    for zona in ZONAS:
        for turno in TURNOS:
            cantidad = puestos.count((zona, turno))
            if cantidad == 0:
                alertas.append(f"Limpieza sin cubrir en {zona} ({turno}).")
            elif cantidad > 1:
                alertas.append(f"Hay {cantidad} personas de limpieza en {zona} ({turno}).")

    for alerta in alertas:
        print(f"- {alerta}")
    if not alertas:
        print("Conserjería y limpieza tisenen todos los turnos cubiertos.")


def guardar_y_salir(datos):
    # si falla el guardado volvemos al menú para poder reintentarlo
    try:
        guardar_datos(datos, ARCHIVO_SALIDA)
    except OSError as error:
        print(f"No se ha podido guardar el archivo: {error}")
        return False

    print(f"Cambios guardados en {ARCHIVO_SALIDA.name}")
    return True


def menu_principal(datos):
    while True:
        mostrar_estado_centro(datos)
        print("\nMenú principal EN DESARROLLO!")
        print("1. Mostrar alumnos")
        print("15. Guardar cambios y salir")
        print("0. Salir sin guardar")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mostrar_alumnos(datos["Alumnos"])
        elif opcion == "15":
            if guardar_y_salir(datos):
                return
        elif opcion == "0":
            return
        else:
            print("Escribe 1, 15 o 0")


if __name__ == "__main__":
    menu_principal(cargar_datos(ARCHIVO_ENTRADA))
