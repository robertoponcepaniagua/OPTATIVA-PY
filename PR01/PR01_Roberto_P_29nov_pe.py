# Roberto Ponce Paniagua - 29 Nov - VERSIÓN A

from pathlib import Path

import pandas as pd


CARPETA = Path(__file__).resolve().parent
# el excel original
ARCHIVO_ENTRADA = CARPETA / "PR01 Datos.xlsx"
# la copia del original
ARCHIVO_SALIDA = CARPETA / "PR01_Datos_actualizado.xlsx"
# tupla con lso grupos validos
GRUPOS_VALIDOS = ("DAW1", "DAW2")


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


def menu_principal(datos):
    while True:
        # seguir haciendo el menú principal
        print("\nMenú principal EN DESARROLLO!")
        print("1. Mostrar alumnos")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mostrar_alumnos(datos["Alumnos"])
        elif opcion == "0":
            return
        else:
            print("Escribe 1 o 0")


if __name__ == "__main__":
    menu_principal(cargar_datos(ARCHIVO_ENTRADA))
