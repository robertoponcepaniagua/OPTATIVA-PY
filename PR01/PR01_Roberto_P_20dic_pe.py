# Roberto Ponce Paniagua - 20 Dic - VERSIÓN A

from pathlib import Path

import pandas as pd
from datetime import date


CARPETA = Path(__file__).resolve().parent
# el excel original
ARCHIVO_ENTRADA = CARPETA / "PR01 Datos.xlsx"
# la copia con los cambios de esta versión
ARCHIVO_SALIDA = CARPETA / "instituto_daw_2025_2026_final.xlsx"
CURSO = "2025-2026"
GRUPOS_VALIDOS = ("DAW1", "DAW2")
TURNOS = ("Mañana", "Tarde")
ZONAS = ("Planta Baja", "Planta 1", "Planta 2")
CONVOCATORIAS = {
    "trimestre_1": "Trimestre 1",
    "trimestre_2": "Trimestre 2",
    "evaluacion_final_1": "Evaluación Final 1",
    "evaluacion_final_2": "Evaluación Final 2"
}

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


def personal_activo(personas):
    return [persona for persona in personas if not persona["fecha_salida"]]


def alumnos_grupo(datos, grupo):
    alumnos = []
    for alumno in personal_activo(datos["Alumnos"]):
        if alumno["grupo_actual"] == grupo and alumno["curso_academico"] == CURSO:
            alumnos.append(alumno)
    return alumnos


def asignaturas_grupo(datos, grupo):
    return [asig for asig in datos["Asignaturas"] if asig["grupo"] == grupo]


def turnos_cubiertos(personas, cantidad):
    turnos = [persona["turno"] for persona in personas]
    return all(turnos.count(turno) == cantidad for turno in TURNOS)


def mostrar_estado_centro(datos):
    print("\n" + "=" * 68)
    print("SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW".center(68))
    print("=" * 68)
    print("[!] ALERTAS Y ESTADO DEL CENTRO:")
    conserjes = personal_activo(datos["Conserjeria"])
    limpieza = personal_activo(datos["Limpieza"])

    puestos = [(persona["zona_asignada"], persona["turno"]) for persona in limpieza]

    alertas = []
    for grupo in GRUPOS_VALIDOS:
        total = len(alumnos_grupo(datos, grupo))
        if total < 10:
            alertas.append(f"Faltan alumnos en {grupo} (Actual: {total} / Mínimo: 10).")
        elif total > 20:
            alertas.append(f"Demasiados alumnos en {grupo} (Actual: {total} / Máximo: 20).")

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
        print(f"    [!] ALERTA: {alerta}")
    if not alertas:
        print("    No hay alertas.")
    print("=" * 68)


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
    for asignatura in asignaturas_grupo(datos, grupo):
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
    return persona


def baja_profesor(datos):
    profesor = dar_baja(datos["Profesores"])
    if profesor is None:
        return

    # Las asignaturas quedan libres, pero el profesor conserva su historial.
    for asignatura in datos["Asignaturas"]:
        if asignatura["id_profesor_asignado"] == profesor["id_persona"]:
            asignatura["id_profesor_asignado"] = None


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


def pedir_asignatura(datos, grupo):
    asignaturas = asignaturas_grupo(datos, grupo)
    for asignatura in asignaturas:
        print(f"{asignatura['id_asignatura']} - {asignatura['nombre']}")

    codigo = input("ID de la asignatura: ").strip().upper()
    for asignatura in asignaturas:
        if asignatura["id_asignatura"] == codigo:
            return asignatura

    print("Esa asignatura no pertenece al grupo.")
    return None


# Case 11
def asignar_profesor(datos: dict) -> None:
    for profesor in personal_activo(datos["Profesores"]):
        materias = profesor["asignaturas_impartidas"] or "Sin asignaturas"
        print(f"{profesor['id_persona']} - {profesor['nombre']} {profesor['apellidos']} - {materias}")

    profesor = pedir_persona_activa(datos["Profesores"])
    if profesor is None:
        return

    # Contamos las que imparte entre los dos grupos.
    materias = []
    for asignatura in datos["Asignaturas"]:
        if asignatura["id_profesor_asignado"] == profesor["id_persona"]:
            materias.append(asignatura["id_asignatura"])

    if len(materias) >= 4:
        print("El profesor ya tiene el máximo de 4 asignaturas.")
        return

    grupo = pedir_opcion("Grupo", GRUPOS_VALIDOS)
    if grupo is None:
        return

    asignatura = pedir_asignatura(datos, grupo)
    if asignatura is None:
        return
    if asignatura["id_profesor_asignado"]:
        print("La asignatura ya tiene profesor.")
        return

    # Actualizamos las dos hojas con el mismo formato que tiene el Excel.
    asignatura["id_profesor_asignado"] = profesor["id_persona"]
    materias.append(asignatura["id_asignatura"])
    profesor["asignaturas_impartidas"] = ", ".join(materias)
    print("Profesor asignado correctamente.")


# Comprobaciones comunes para los casos 12 y 13
def pedir_grupo_notas(datos):
    grupo = pedir_opcion("Grupo", GRUPOS_VALIDOS)
    if grupo is None:
        return None

    total = len(alumnos_grupo(datos, grupo))
    if total < 10 or total > 20:
        print(f"{grupo} tiene {total} alumnos activos. Debe tener entre 10 y 20.")
        return None

    asignaturas = asignaturas_grupo(datos, grupo)
    if len(asignaturas) != 8:
        print("El grupo debe tener 8 asignaturas.")
        return None

    for asignatura in asignaturas:
        profesor = buscar_persona(datos["Profesores"], asignatura["id_profesor_asignado"])
        if profesor is None or profesor["fecha_salida"]:
            print(f"Falta un profesor activo para {asignatura['nombre']}.")
            return None

    return grupo


def pedir_convocatoria():
    campos = list(CONVOCATORIAS)
    for numero, campo in enumerate(campos, start=1):
        print(f"{numero}. {CONVOCATORIAS[campo]}")

    opcion = pedir_opcion("Convocatoria", ("1", "2", "3", "4"))
    if opcion is None:
        return None
    return campos[int(opcion) - 1]


def buscar_nota(datos, alumno, asignatura):
    for nota in datos["Notas"]:
        if (nota["id_alumno"] == alumno["id_persona"]
                and nota["curso_academico"] == alumno["curso_academico"]
                and nota["grupo"] == alumno["grupo_actual"]
                and nota["id_asignatura"] == asignatura["id_asignatura"]):
            return nota
    return None


def poner_nota(datos, alumno, asignatura, convocatoria):
    nota = buscar_nota(datos, alumno, asignatura)
    if nota is None:
        print("No se ha encontrado la matrícula de esta asignatura.")
        return

    # Un 0 también es una nota, solo está vacía si vale None.
    if nota[convocatoria] is not None:
        print("Nota actual:", nota[convocatoria])
        respuesta = input("¿Desea modificarla? (S/N): ").strip().upper()
        while respuesta not in ("S", "N"):
            respuesta = input("Escribe S o N: ").strip().upper()
        if respuesta == "N":
            return

    while True:
        try:
            valor = float(input("Nota de 0 a 10: ").replace(",", "."))
        except ValueError:
            print("Introduce un número.")
            continue

        if 0 <= valor <= 10:
            nota[convocatoria] = valor
            print("Nota registrada.")
            return
        print("La nota debe estar entre 0 y 10.")


# Case 12
def introducir_nota_individual(datos: dict) -> None:
    grupo = pedir_grupo_notas(datos)
    if grupo is None:
        return

    alumnos = alumnos_grupo(datos, grupo)
    for alumno in alumnos:
        print(f"{alumno['id_persona']} - {alumno['nombre']} {alumno['apellidos']}")

    alumno = pedir_persona_activa(alumnos)
    if alumno is None:
        return

    asignatura = pedir_asignatura(datos, grupo)
    if asignatura is None:
        return

    convocatoria = pedir_convocatoria()
    if convocatoria is not None:
        poner_nota(datos, alumno, asignatura, convocatoria)


# Case 13
def carga_masiva_notas(datos: dict) -> None:
    grupo = pedir_grupo_notas(datos)
    if grupo is None:
        return

    asignatura = pedir_asignatura(datos, grupo)
    if asignatura is None:
        return

    convocatoria = pedir_convocatoria()
    if convocatoria is None:
        return

    for alumno in alumnos_grupo(datos, grupo):
        print(f"{alumno['id_persona']} - {alumno['nombre']} {alumno['apellidos']}")
        poner_nota(datos, alumno, asignatura, convocatoria)


# Case 14
def imprimir_expediente(datos: dict) -> None:
    # se puede consulttar el expediente aunque el alumno esté de baja
    identificador = input("ID del alumno: ").strip().upper()
    alumno = buscar_persona(datos["Alumnos"], identificador)
    if alumno is None:
        print("Alumno no encontrado.")
        return
    
    # imprimir el exapediente al completp
    print("\n--- EXPEDIENTE DEL ALUMNO ---")
    print(f"{identificador} - {alumno['nombre']} {alumno['apellidos']}")
    print("Teléfono:", alumno["telefono"] or "-")
    print("Correo corporativo:", alumno["email_corporativo"])
    print("Correo personal:", alumno["email_personal"] or "-")
    print("Fecha de ingreso:", alumno["fecha_ingreso"])
    print("Fecha de salida:", alumno["fecha_salida"] or "En activo")
    print("Grupo:", alumno["grupo_actual"])
    print("Curso:", alumno["curso_academico"])

    for asignatura in asignaturas_grupo(datos, alumno["grupo_actual"]):
        print(f"\n{asignatura['id_asignatura']} - {asignatura['nombre']}")
        nota = buscar_nota(datos, alumno, asignatura)
        for campo, nombre in CONVOCATORIAS.items():
            if nota is None or nota[campo] is None:
                print(f" {nombre}: -")
            else:
                print(f" {nombre}: {nota[campo]}")


def menu_principal(datos):
    while True:
        mostrar_estado_centro(datos)

        print("1. Alta de Alumno")
        print("2. Alta de Profesor")
        print("3. Alta de Conserje")
        print("4. Alta de Personal de Limpieza")
        print("5. Baja de Alumno")
        print("6. Baja de Profesor")
        print("7. Baja de Conserje")
        print("8. Baja de Personal de Limpieza")
        print("9. Cambiar Turno (Conserjería / Limpieza)")
        print("10. Cambiar Zona Asignada (Personal de Limpieza)")
        print("11. Asignar Profesor a Asignatura")
        print("12. Introducir / Modificar Nota Individual")
        print("13. Introducción Masiva de Notas por Grupo")
        print("14. Imprimir Expediente de Alumno")
        print("15. Guardar Cambios y Salir")
        print("0. Salir sin guardar")
        print("=" * 68)

        try:
            opcion = int(input("Seleccione una opción: "))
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
                baja_profesor(datos)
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
    # La primera vez usamos el original y después continuamos con la copia.
    if ARCHIVO_SALIDA.exists():
        menu_principal(cargar_datos(ARCHIVO_SALIDA))
    else:
        menu_principal(cargar_datos(ARCHIVO_ENTRADA))
