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

        print("\n========== MENÚ PRINCIPAL ==========")

        print("\n--- GESTIÓN DE ALTAS ---")
        print("1. Alta de alumno")
        print("2. Alta de profesor")
        print("3. Alta de conserje")
        print("4. Alta de personal de limpieza")

        print("\n--- GESTIÓN DE BAJAS ---")
        print("5. Baja de alumno")
        print("6. Baja de profesor")
        print("7. Baja de conserje")
        print("8. Baja de personal de limpieza")

        print("\n--- GESTIÓN DE INFRAESTRUCTURA Y TURNOS ---")
        print("9. Cambiar turno")
        print("10. Cambiar zona asignada")

        print("\n--- GESTIÓN ACADÉMICA Y CALIFICACIONES ---")
        print("11. Asignar profesor a asignatura")
        print("12. Introducir o modificar nota individual")
        print("13. Introducción masiva de notas por grupo")
        print("14. Imprimir expediente académico")

        print("\n--- GESTIÓN DEL SISTEMA ---")
        print("15. Guardar cambios y salir")
        print("0. Salir sin guardar")

        try:
            opcion = int(input("\nElige una opción: "))
        except ValueError:
            print("Debes introducir un número entero.")
            continue

        match opcion:
            case 1:
                pass
            case 2:
                pass
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 7:
                pass
            case 8:
                pass
            case 9:
                pass
            case 10:
                pass
            case 11:
                pass
            case 12:
                pass
            case 13:
                pass
            case 14:
                pass
            case 15:
                if guardar_y_salir(datos):
                    return
            case 0:
                return
            case _:
                print("Opción incorrecta. Introduce un número del 0 al 15.")


if __name__ == "__main__":
    menu_principal(cargar_datos(ARCHIVO_ENTRADA))
