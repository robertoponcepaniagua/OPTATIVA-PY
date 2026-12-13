# Roberto Ponce Paniagua - 13 Dic - VERSIÓN A

from pathlib import Path

import pandas as pd
from datetime import date


CARPETA = Path(__file__).resolve().parent
# el excel original
ARCHIVO_ENTRADA = CARPETA / "PR01 Datos.xlsx"
# la copia del original
ARCHIVO_SALIDA = CARPETA / "PR01_Datos_actualizado.xlsx"
CURSO = "2025-2026"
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

    grupo = pedir_opcion("Grupo", GRUPOS_VALIDOS)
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


def generar_id(personas, prefijo):
    # Ejemplo: si el mayor ID es CNS002, el siguiente será CNS003.
    mayor = 0
    for persona in personas:
        numero = int(persona["id_persona"].removeprefix(prefijo))
        mayor = max(mayor, numero)
    return f"{prefijo}{mayor + 1:03d}"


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


def pedir_texto(mensaje):
    texto = input(mensaje).strip()
    while not texto:
        print("Este campo es obligatorio.")
        texto = input(mensaje).strip()
    return texto


def pedir_datos_personales(personas, prefijo):
    return {
        "id_persona": generar_id(personas, prefijo),
        "nombre": pedir_texto("Nombre: ").title(),
        "apellidos": pedir_texto("Apellidos: ").title(),
        "telefono": input("Teléfono: ").strip(),
        "email_corporativo": "N/A",
        "email_personal": input("Correo personal: ").strip().lower(),
        "fecha_ingreso": date.today().isoformat(),
        "fecha_salida": None
    }


# Case 1
def alta_alumno(datos):
    alumno = pedir_datos_personales(datos["Alumnos"], "ALU")
    grupo = pedir_opcion("Grupo", GRUPOS_VALIDOS)
    if grupo is None:
        return

    numero = alumno["id_persona"].removeprefix("ALU")
    alumno["email_corporativo"] = f"al{numero}@g.educaand.es"
    alumno["grupo_actual"] = grupo
    alumno["curso_academico"] = CURSO
    datos["Alumnos"].append(alumno)

    # La matrícula crea una fila de notas por cada asignatura del grupo.
    for asignatura in datos["Asignaturas"]:
        if asignatura["grupo"] == grupo:
            datos["Notas"].append({
                "curso_academico": CURSO,
                "id_alumno": alumno["id_persona"],
                "grupo": grupo,
                "id_asignatura": asignatura["id_asignatura"],
                "trimestre_1": None,
                "trimestre_2": None,
                "evaluacion_final_1": None,
                "evaluacion_final_2": None
            })
    print("Alumno matriculado:", alumno["id_persona"])


# Case 2
def alta_profesor(datos):
    profesor = pedir_datos_personales(datos["Profesores"], "PROF")
    inicial = profesor["nombre"][0].lower()
    apellido = profesor["apellidos"].split()[0].lower()
    profesor["email_corporativo"] = f"{inicial}{apellido}@g.educaand.es"
    profesor["curso_academico"] = CURSO
    profesor["asignaturas_impartidas"] = None
    datos["Profesores"].append(profesor)
    print("Profesor registrado:", profesor["id_persona"])


# Case 3
def alta_conserje(datos):
    conserje = pedir_datos_personales(datos["Conserjeria"], "CNS")
    turno = pedir_opcion("Turno", TURNOS)
    if turno is None:
        return

    conserje["turno"] = turno
    datos["Conserjeria"].append(conserje)
    print("Conserje registrado:", conserje["id_persona"])


# Case 4
def alta_limpieza(datos):
    persona = pedir_datos_personales(datos["Limpieza"], "LMP")
    turno = pedir_opcion("Turno", TURNOS)
    if turno is None:
        return
    zona = pedir_opcion("Zona", ZONAS)
    if zona is None:
        return

    persona["turno"] = turno
    persona["zona_asignada"] = zona
    datos["Limpieza"].append(persona)
    print("Personal de limpieza registrado:", persona["id_persona"])


def buscar_persona(personas, identificador):
    for persona in personas:
        if persona["id_persona"] == identificador:
            return persona

    return None


def pedir_persona_activa(personas):
    identificador = input("Introduce el ID: ").strip().upper()
    persona = buscar_persona(personas, identificador)

    if persona is None:
        print("Persona no encontrada.")
        return

    if persona["fecha_salida"]:
        print("Esta persona ya está de baja.")
        return

    return persona


# Casos 5 a 8: solo cambiamos la fecha para conservar el historial.
def dar_baja(personas):
    persona = pedir_persona_activa(personas)
    if persona is None:
        return

    persona["fecha_salida"] = date.today().isoformat()
    print("Baja realizada correctamente.")


# Case 9
def cambiar_turno(datos):
    personal = datos["Conserjeria"] + datos["Limpieza"]
    persona = pedir_persona_activa(personal)
    if persona is None:
        return

    print("Turno actual:", persona["turno"])
    turno = pedir_opcion("Nuevo turno", TURNOS)
    if turno is not None:
        persona["turno"] = turno
        print("Turno actualizado correctamente.")


# Case 10
def cambiar_zona(datos):
    persona = pedir_persona_activa(datos["Limpieza"])
    if persona is None:
        return

    print("Zona actual:", persona["zona_asignada"])
    zona = pedir_opcion("Nueva zona", ZONAS)
    if zona is not None:
        persona["zona_asignada"] = zona
        print("Zona actualizada correctamente.")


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
                alta_alumno(datos)
            case 2:
                alta_profesor(datos)
            case 3:
                alta_conserje(datos)
            case 4:
                alta_limpieza(datos)
            case 5:
                dar_baja(datos["Alumnos"])
            case 6:
                dar_baja(datos["Profesores"])
            case 7:
                dar_baja(datos["Conserjeria"])
            case 8:
                dar_baja(datos["Limpieza"])
            case 9:
                cambiar_turno(datos)
            case 10:
                cambiar_zona(datos)
            case 11:
                asignar_profesor(datos)
            case 12:
                introducir_nota_individual(datos)
            case 13:
                carga_masiva_notas(datos)
            case 14:
                imprimir_expediente(datos)
            case 15:
                if guardar_y_salir(datos):
                    return
            case 0:
                return
            case _:
                print("Opción incorrecta. Introduce un número del 0 al 15.")


if __name__ == "__main__":
    menu_principal(cargar_datos(ARCHIVO_ENTRADA))
