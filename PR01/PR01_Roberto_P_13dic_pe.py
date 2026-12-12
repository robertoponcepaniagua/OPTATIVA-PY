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

# --------------------- CARGA Y GUARDADO DE DATOS EN XLSX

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



# ---------------------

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



#  ---- Funciones auxiliares

def generar_id(personas: list, prefijo: str) -> str:
    """ Genera un id superior al más alto de la lista """
    id_alto = 0
    
    for persona in personas:
        id_persona = persona["id_persona"].removeprefix(prefijo)
        id_persona = int(id_persona)
        if id_alto < id_persona:
            id_alto = id_persona

    id_alto += 1

    return f"{prefijo}{id_alto:003}"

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

        raise ValueError("El profesor necesita nombre y appellido")

    # para la consergería y limpieza 
    return "N/A"
        
def pedir_grupo() -> str | None:
    """Solicita y valida el grupo académico."""

    while True:
        for indice, grupo in enumerate(GRUPOS_VALIDOS, start=1):
            print(f"{indice} - {grupo}")

        grupo_solicitado = input("\nDime qué grupo quieres (DAW1, DAW2 o salir): ").strip().upper()

        if grupo_solicitado == "SALIR":
            return None

        if grupo_solicitado in GRUPOS_VALIDOS:
            return grupo_solicitado

        print("Grupo incorrecto. Inténtalo de nuevo.")

def matricular_alumno(datos, alumno):
    """Alta de alumno: Añade datos personales y asigna a un curso academico"""
    

# ---------------------------

# ----- FUNCIONES CASE -----

# Case 1
def alta_alumno(datos: dict) -> None:
    """Registra un alumno y lo matricula en sus asignaturas."""
    alumnos = datos["Alumnos"]
    asignaturas = datos["Asignaturas"]
    notas = datos["Notas"]

    pass


# Case 2
def alta_profesor(datos: dict) -> None:
    """Registra un nuevo profesor."""
    profesores = datos["Profesores"]

    pass


# Case 3
def alta_conserje(datos: dict) -> None:
    """Registra un conserje y asigna su turno."""
    conserjes = datos["Conserjeria"]

    pass


# Case 4
def alta_limpieza(datos: dict) -> None:
    """Registra personal de limpieza y asigna turno y zona."""
    limpieza = datos["Limpieza"]

    pass


# Case 5
def baja_alumno(datos: dict) -> None:
    """Registra la baja de un alumno conservando sus notas."""
    alumnos = datos["Alumnos"]

    pass


# Case 6
def baja_profesor(datos: dict) -> None:
    """Registra la baja de un profesor."""
    profesores = datos["Profesores"]

    pass


# Case 7
def baja_conserje(datos: dict) -> None:
    """Registra la baja de un conserje."""
    conserjes = datos["Conserjeria"]

    pass


# Case 8
def baja_limpieza(datos: dict) -> None:
    """Registra la baja del personal de limpieza."""
    limpieza = datos["Limpieza"]

    pass


# Case 9
def cambiar_turno(datos: dict) -> None:
    """Modifica el turno de un conserje o personal de limpieza."""
    conserjes = datos["Conserjeria"]
    limpieza = datos["Limpieza"]

    pass


# Case 10
def cambiar_zona(datos: dict) -> None:
    """Modifica la zona asignada al personal de limpieza."""
    limpieza = datos["Limpieza"]

    pass


# Case 11
def asignar_profesor(datos: dict) -> None:
    """Asigna un profesor a una asignatura."""
    profesores = datos["Profesores"]
    asignaturas = datos["Asignaturas"]

    pass


# Case 12
def introducir_nota_individual(datos: dict) -> None:
    """Introduce o modifica la nota de un alumno."""
    alumnos = datos["Alumnos"]
    profesores = datos["Profesores"]
    asignaturas = datos["Asignaturas"]
    notas = datos["Notas"]

    pass


# Case 13
def carga_masiva_notas(datos: dict) -> None:
    """Introduce las notas de una asignatura para todo un grupo."""
    alumnos = datos["Alumnos"]
    profesores = datos["Profesores"]
    asignaturas = datos["Asignaturas"]
    notas = datos["Notas"]

    pass


# Case 14
def imprimir_expediente(datos: dict) -> None:
    """Muestra los datos personales y las notas de un alumno."""
    alumnos = datos["Alumnos"]
    asignaturas = datos["Asignaturas"]
    notas = datos["Notas"]

    pass

# ------------------


def menu_principal(datos):

    # separamos los datos 
    alumnos = datos["Alumnos"]
    profesores = datos["Profesores"]
    conserjes = datos["Conserjeria"]
    limpieza = datos["Limpieza"]
    asignaturas = datos["Asignaturas"]
    notas = datos["Notas"]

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
                baja_alumno(datos)
            case 6:
                # 6. Baja de profesor
                baja_profesor(datos)
            case 7:
                # 7. Baja de conserje
                baja_conserje(datos)
            case 8:
                # 8. Baja de personal de limpieza
                baja_limpieza(datos)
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
