# Roberto Ponce Paniagua - 4 Dic - VERSIÓN A

from pathlib import Path

import pandas as pd
from datetime import date


CARPETA = Path(__file__).resolve().parent
# el excel original
ARCHIVO_ENTRADA = CARPETA / "PR01 Datos.xlsx"
# la copia del original
ARCHIVO_SALIDA = CARPETA / "PR01_Datos_actualizado.xlsx"
# tupla con los grupos válidos
GRUPOS_VALIDOS = ("DAW1", "DAW2")
TURNOS = ("Mañana", "Tarde")
ZONAS = ("Planta Baja", "Planta 1", "Planta 2")

# --------------------- CARGA Y GUARDADO DE DATOS EN XLSX


def cargar_datos(ruta):
    # leemos todas las hojas del excel
    hojas = pd.read_excel(ruta, sheet_name=None, dtype=object, keep_default_na=False)
    datos = {}
    for nombre, tabla in hojas.items():
        tabla = tabla.replace("", None)
        # cada fila queda como un diccionario
        datos[nombre] = tabla.to_dict(orient="records")
    return datos


def guardar_datos(datos, ruta):
    # guardamos cada lista en su hoja
    with pd.ExcelWriter(ruta) as escritor:
        for nombre, filas in datos.items():
            pd.DataFrame(filas).to_excel(escritor, sheet_name=nombre, index=False)


# ---------------------


def mostrar_alumnos(alumnos):
    for alumno in alumnos:
        print(f"{alumno['nombre']} {alumno['apellidos']} - {alumno['grupo_actual']}")
    print(f"Total de alumnos: {len(alumnos)}")

    grupo = pedir_grupo()
    if grupo is None:
        return

    print(f"Alumnos de {grupo}:")
    for alumno in alumnos:
        if alumno["grupo_actual"] == grupo:
            print(f"{alumno['nombre']} {alumno['apellidos']}")


def personal_activo(personas):
    return [persona for persona in personas if not persona["fecha_salida"]]


def turnos_cubiertos(personas, cantidad):
    turnos = [persona["turno"] for persona in personas]
    return all(turnos.count(turno) == cantidad for turno in TURNOS)


def mostrar_estado_centro(datos):
    print("\nESTADO DEL CENTRO")
    conserjes = personal_activo(datos["Conserjeria"])
    limpieza = personal_activo(datos["Limpieza"])

    puestos = [(persona["zona_asignada"], persona["turno"]) for persona in limpieza]

    alertas = []
    # hacen falta 2 conserjes por la mañana y 2 por la tarde
    if len(conserjes) < 4:
        alertas.append("Falta personal de conserjería.")
    if not turnos_cubiertos(conserjes, 2):
        alertas.append("Conserjería necesita 2 personas en cada turno")

    # en limpieza hacen falta 6 personas, 3 por turno
    if len(limpieza) < 6:
        alertas.append("Falta personal de limpieza.")
    elif len(limpieza) == 6 and not turnos_cubiertos(limpieza, 3):
        alertas.append("Limpieza necesita 3 personas en cada turno")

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
        print("Conserjería y limpieza tienen todos los turnos cubiertos.")


def guardar_y_salir(datos):
    # si falla el guardado volvemos al menú para poder reintentarlo
    try:
        guardar_datos(datos, ARCHIVO_SALIDA)
    except OSError as error:
        print(f"No se ha podido guardar el archivo: {error}")
        return False

    print(f"Cambios guardados en {ARCHIVO_SALIDA.name}")
    return True


#  ---- Funciones auxiliares


def generar_id(personas: list, prefijo: str) -> str:
    """ Genera un id superior al más alto de la lista """
    id_alto = 0
    for persona in personas:
        numero = int(persona["id_persona"].removeprefix(prefijo))
        id_alto = max(id_alto, numero)

    return f"{prefijo}{id_alto + 1:03}"


def generar_correo(identificador: str, nombre: str | None = None, appellidos: str | None = None):
    """Genera un correo de forma generalizada"""

    if identificador.startswith("ALU"):
        # Genera gmail para Alumnos
        num_id = identificador.removeprefix("ALU")
        return f"al{num_id}@g.educaand.es"
    elif identificador.startswith("PROF"):
        # Genera gmail para Profesores
        if nombre and appellidos:
            letra_inicial = nombre[0].lower()
            primer_apellido = appellidos.split()[0].lower()
            return f"{letra_inicial}{primer_apellido}@g.educaand.es"

        raise ValueError("El profesor necesita nombre y apellido")

    # para la conserjería y limpieza
    return "N/A"


def pedir_opcion(mensaje, opciones):
    """Devuelve la opción tal como está escrita en la lista, o None al salir."""
    while True:
        respuesta = input(f"{mensaje} ({', '.join(opciones)} o salir): ").strip().lower()
        if respuesta == "salir":
            return None

        for opcion in opciones:
            if respuesta == opcion.lower():
                return opcion

        print("Opción incorrecta. Inténtalo de nuevo.")


def pedir_grupo() -> str | None:
    return pedir_opcion("Elige un grupo", GRUPOS_VALIDOS)


def pedir_datos_personales():
    return {
        "nombre": input("Nombre: ").strip().title(),
        "apellidos": input("Apellidos: ").strip().title(),
        "telefono": input("Teléfono: ").strip(),
        "email_personal": input("Correo personal: ").strip().lower(),
        "fecha_ingreso": date.today().isoformat(),
        "fecha_salida": None
    }


def buscar_persona(personas, identificador):
    for persona in personas:
        if persona["id_persona"] == identificador:
            return persona

    return None


def dar_baja(personas):
    identificador = input("Introduce el ID: ").strip().upper()
    persona = buscar_persona(personas, identificador)

    if persona is None:
        print("Persona no encontrada.")
        return

    if persona["fecha_salida"]:
        print("Esta persona ya está de baja.")
        return

    persona["fecha_salida"] = date.today().isoformat()
    print("Baja realizada correctamente.")


def matricular_alumno(datos, alumno):
    """Alta de alumno: Añade datos personales y asigna a un curso academico"""


# ---------------------------

# ----- FUNCIONES CASE -----

# Case 1
def alta_alumno(datos: dict) -> None:
    """Registra un alumno y lo matricula en sus asignaturas."""
    alumnos = datos["Alumnos"]

    nombre = input("Nombre del alumno: ").strip()
    apellidos = input("Apellidos del alumno: ").strip()
    telefono = input("Teléfono del alumno: ").strip()
    identificador = generar_id(alumnos, "ALU")
    email_corporativo = generar_correo(identificador)
    fecha_ingreso = date.today().isoformat()

# Case 2
def alta_profesor(datos: dict) -> None:
    """Registra un nuevo profesor."""

# Case 3
def alta_conserje(datos: dict) -> None:
    """Registra un conserje y asigna su turno."""

# Case 4
def alta_limpieza(datos: dict) -> None:
    """Registra personal de limpieza y asigna turno y zona."""

# Casos 5 a 8: el menú llama directamente a dar_baja().

# Case 9
def cambiar_turno(datos: dict) -> None:
    """Modifica el turno de un conserje o personal de limpieza."""

# Case 10
def cambiar_zona(datos: dict) -> None:
    """Modifica la zona asignada al personal de limpieza."""

# Case 11
def asignar_profesor(datos: dict) -> None:
    """Asigna un profesor a una asignatura."""

# Case 12
def introducir_nota_individual(datos: dict) -> None:
    """Introduce o modifica la nota de un alumno."""

# Case 13
def carga_masiva_notas(datos: dict) -> None:
    """Introduce las notas de una asignatura para todo un grupo."""

# Case 14
def imprimir_expediente(datos: dict) -> None:
    """Muestra los datos personales y las notas de un alumno."""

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
                # 1. Alta de alumno
                alta_alumno(datos)
            case 2:
                # 2. Alta de profesor
                alta_profesor(datos)
            case 3:
                # 3. Alta de conserje
                alta_conserje(datos)
            case 4:
                # 4. Alta de personal de limpieza
                alta_limpieza(datos)
            case 5:
                # 5. Baja de alumno
                dar_baja(datos["Alumnos"])
            case 6:
                # 6. Baja de profesor
                dar_baja(datos["Profesores"])
            case 7:
                # 7. Baja de conserje
                dar_baja(datos["Conserjeria"])
            case 8:
                # 8. Baja de personal de limpieza
                dar_baja(datos["Limpieza"])
            case 9:
                # 9. Cambiar turno
                cambiar_turno(datos)
            case 10:
                # 10. Cambiar zona asignada
                cambiar_zona(datos)
            case 11:
                # 11. Asignar profesor a asignatura
                asignar_profesor(datos)
            case 12:
                # 12. Introducir o modificar nota individual
                introducir_nota_individual(datos)
            case 13:
                # 13. Introducción masiva de notas por grupo
                carga_masiva_notas(datos)
            case 14:
                # 14. Imprimir expediente académico
                imprimir_expediente(datos)
            case 15:
                # 15. Guardar cambios y salir
                if guardar_y_salir(datos):
                    return
            case 0:
                # 0. Salir sin guardar
                return
            case _:
                # Opción incorrecta
                print("Opción incorrecta. Introduce un número del 0 al 15.")


if __name__ == "__main__":
    menu_principal(cargar_datos(ARCHIVO_ENTRADA))
