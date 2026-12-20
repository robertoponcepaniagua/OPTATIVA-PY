# Roberto Ponce Paniagua - 26 Dic - VERSIÓN B - POO
# --- Imports
from abc import ABC, abstractmethod
from datetime import date, datetime
from pathlib import Path

import pandas as pd

# --- EXCEL
CARPETA = Path(__file__).resolve().parent
# el excel original
ARCHIVO_ENTRADA = CARPETA / "PR01 Datos.xlsx"
# la copia del original
ARCHIVO_SALIDA = CARPETA / "PR01_Datos_actualizado.xlsx"
CURSO = "2025-2026"
GRUPOS_VALIDOS = ("DAW1", "DAW2")
TURNOS = ("Mañana", "Tarde")
ZONAS = ("Planta Baja", "Planta 1", "Planta 2")
# --- CLASES


# -- CLASE PERSONA (CLASE PADRE) --
class Persona(ABC):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, fecha_salida: date | None = None) -> None:
        self.id_persona = id_persona
        self.nombre = nombre
        self.apellidos = apellidos
        self.telefono = telefono
        self.email_corporativo = email_corporativo
        self.email_personal = email_personal
        self.fecha_ingreso = fecha_ingreso
        self.fecha_salida = fecha_salida

    @property
    def nombre_completo(self) -> str:
        """Devuelve el nombre y los apellidos"""
        return f"{self.nombre} {self.apellidos}"

    @property
    def es_activo(self) -> bool:
        """Comprueba si la persona sigue activa en el centro"""
        return self.fecha_salida is None

    def dar_de_baja(self) -> None:
        """Establece la fecha de salida al día actual."""
        self.fecha_salida = date.today()

    @abstractmethod
    def to_dict(self) -> dict:
        """Convierte los atributos de la persona en un diccionario"""


# -- CLASE ALUMNO --
class Alumno(Persona):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, grupo_actual: str, curso_academico: str, fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)
        self.grupo_actual = grupo_actual
        self.curso_academico = curso_academico

    def to_dict(self) -> dict:
        """Convierte el objeto en un diccionario"""
        return {
            "id_persona": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_salida": self.fecha_salida,
            "grupo_actual": self.grupo_actual,
            "curso_academico": self.curso_academico
        }


# -- CLASE PROFESOR --
class Profesor(Persona):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, curso_academico: str, asignaturas_impartidas: list[str], fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)
        self.curso_academico = curso_academico
        self.asignaturas_impartidas = asignaturas_impartidas

    def to_dict(self) -> dict:
        """Convierte el objeto en un diccionario"""
        return {
            "id_persona": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_salida": self.fecha_salida,
            "curso_academico": self.curso_academico,
            "asignaturas_impartidas": ", ".join(self.asignaturas_impartidas)
        }


# -- CLASE PERSONALCENTRO --
class PersonalCentro(Persona):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date,turno: str, fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)
        self.cambiar_turno(turno)

    @abstractmethod
    def to_dict(self) -> dict:
        """Convierte el objeto en un diccionario"""
        return {
            "id_persona": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_salida": self.fecha_salida,
            "turno": self.turno
        }

    def cambiar_turno(self, turno: str) -> None:
        if turno not in TURNOS:
            raise ValueError("Turno no válido")
        self.turno = turno


# -- CLASE CONSERJE  --
class Conserje(PersonalCentro):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, turno: str, fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, turno, fecha_salida)

    def to_dict(self) -> dict:
        return super().to_dict()


# -- CLASE PERSONALLIMPIEZA --
class PersonalLimpieza(PersonalCentro):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, turno: str, zona_asignada: str, fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, turno, fecha_salida)
        self.cambiar_zona(zona_asignada)

    def cambiar_zona(self, zona: str) -> None:
        if zona not in ZONAS:
            raise ValueError("Zona no válida")
        self.zona_asignada = zona

    def to_dict(self) -> dict:
        """Convierte el objeto en un diccionario"""
        return {
            "id_persona": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_salida": self.fecha_salida,
            "turno": self.turno,
            "zona_asignada": self.zona_asignada
        }


# -- CLASE ASIGNATURA --
class Asignatura:
    def __init__(self, id_asignatura: str, nombre: str, grupo: str, id_profesor_asignado: str | None = None) -> None:
        self.id_asignatura = id_asignatura
        self.nombre = nombre
        self.grupo = grupo
        self.id_profesor_asignado = id_profesor_asignado

    def to_dict(self) -> dict:
        return {
            "id_asignatura": self.id_asignatura,
            "nombre": self.nombre,
            "grupo": self.grupo,
            "id_profesor_asignado": self.id_profesor_asignado
        }


class Nota:
    def __init__(self, curso_academico: str, id_alumno: str, grupo: str, id_asignatura: str, trimestre_1: float | None = None, trimestre_2: float | None = None, evaluacion_final_1: float | None = None, evaluacion_final_2: float | None = None) -> None:
        self.curso_academico = curso_academico
        self.id_alumno = id_alumno
        self.grupo = grupo
        self.id_asignatura = id_asignatura
        self.trimestre_1 = trimestre_1
        self.trimestre_2 = trimestre_2
        self.evaluacion_final_1 = evaluacion_final_1
        self.evaluacion_final_2 = evaluacion_final_2

    def to_dict(self) -> dict:
        return {
            "curso_academico": self.curso_academico,
            "id_alumno": self.id_alumno,
            "grupo": self.grupo,
            "id_asignatura": self.id_asignatura,
            "trimestre_1": self.trimestre_1,
            "trimestre_2": self.trimestre_2,
            "evaluacion_final_1": self.evaluacion_final_1,
            "evaluacion_final_2": self.evaluacion_final_2
        }


class GestorInstituto:
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path
        self.columnas = {}
        self.alumnos: list[Alumno] = []
        self.profesores: list[Profesor] = []
        self.conserjes: list[Conserje] = []
        self.limpieza: list[PersonalLimpieza] = []
        self.asignaturas: list[Asignatura] = []
        self.notas: list[Nota] = []

    def cargar_datos(self) -> None:
        """Lee el Excel y convierte cada fila en un objeto."""

        # Creamos listas temporales para evitar duplicados al volver a cargar.
        alumnos, profesores, conserjes = [], [], []
        limpieza, asignaturas_centro, notas = [], [], []
        columnas = {}

        # Abrimos el archivo Excel
        with pd.ExcelFile(self.file_path, engine="openpyxl") as excel:

            # Obtenemos los nombres de las hojas
            hojas = excel.sheet_names

            # Recorremos todas las hojas
            for hoja in hojas:

                # Convertimos la hoja en un DataFrame
                df = pd.read_excel(excel, sheet_name=hoja, dtype=object, keep_default_na=False)
                columnas[hoja] = list(df.columns)

                # Convertimos los valores vacíos en None
                df = df.replace("", None)

                # Convertimos el DataFrame en una lista de diccionarios
                datos = df.to_dict(orient="records")

                # Recorremos cada fila de la hoja
                for registro in datos:
                    fila = {str(clave): valor for clave, valor in registro.items()}

                    # Convertimos las fechas de Excel o de texto a date
                    for campo in ("fecha_ingreso", "fecha_salida"):
                        valor = fila.get(campo)
                        if isinstance(valor, datetime):
                            fila[campo] = valor.date()
                        elif isinstance(valor, str):
                            fila[campo] = date.fromisoformat(valor.strip())

                    # Creamos los objetos según la hoja
                    match hoja:
                        case "Alumnos":
                            alumno = Alumno(**fila)
                            alumnos.append(alumno)

                        case "Profesores":
                            # Convertimos las asignaturas de str a list
                            asignaturas = fila["asignaturas_impartidas"]

                            if asignaturas:
                                lista = []

                                for asignatura in asignaturas.split(","):
                                    lista.append(asignatura.strip())

                                fila["asignaturas_impartidas"] = lista
                            else:
                                fila["asignaturas_impartidas"] = []

                            profesor = Profesor(**fila)
                            profesores.append(profesor)

                        case "Conserjeria":
                            fila["email_corporativo"] = fila.get("email_corporativo") or "N/A"
                            conserje = Conserje(**fila)
                            conserjes.append(conserje)

                        case "Limpieza":
                            fila["email_corporativo"] = fila.get("email_corporativo") or "N/A"
                            persona = PersonalLimpieza(**fila)
                            limpieza.append(persona)

                        case "Asignaturas":
                            asignatura = Asignatura(**fila)
                            asignaturas_centro.append(asignatura)

                        case "Notas":
                            nota = Nota(**fila)
                            notas.append(nota)

        # Actualizamos los datos solo si la lectura completa ha ido bien.
        self.columnas = columnas
        self.alumnos = alumnos
        self.profesores = profesores
        self.conserjes = conserjes
        self.limpieza = limpieza
        self.asignaturas = asignaturas_centro
        self.notas = notas

    def guardar_datos(self) -> None:
        """Convierte los objetos en diccionarios y guarda las hojas del Excel."""

        hojas = {
            "Alumnos": self.alumnos,
            "Profesores": self.profesores,
            "Conserjeria": self.conserjes,
            "Limpieza": self.limpieza,
            "Asignaturas": self.asignaturas,
            "Notas": self.notas
        }

        # Abrimos el archivo de salida para escribir
        with pd.ExcelWriter(ARCHIVO_SALIDA, engine="openpyxl") as escritor:

            # Recorremos el nombre de cada hoja y su lista de objetos
            for nombre_hoja, objetos in hojas.items():

                # Reiniciamos la lista para cada hoja
                filas = []

                # Convertimos cada objeto en un diccionario
                for objeto in objetos:
                    filas.append(objeto.to_dict())

                # Convertimos la lista de diccionarios en un DataFrame
                df = pd.DataFrame(filas, columns=self.columnas.get(nombre_hoja))

                # Guardamos cada DataFrame en su correspondiente hoja
                df.to_excel(escritor, sheet_name=nombre_hoja, index=False)

    def contar_alumnos_activos(self, grupo: str) -> int:
        """Cuenta los alumnos activos de un grupo."""
        cantidad = 0
        for alumno in self.alumnos:
            if alumno.es_activo and alumno.grupo_actual == grupo:
                cantidad += 1
        return cantidad

    def obtener_alertas_sistema(self) -> list[str]:
        """Comprueba el alumnado y la cobertura del personal activo."""
        alertas = []

        # Alumnos
        for grupo in GRUPOS_VALIDOS:
            cantidad = self.contar_alumnos_activos(grupo)
            if cantidad < 10:
                alertas.append(f"Faltan alumnos en {grupo} (actual: {cantidad}, mínimo: 10).")
            elif cantidad > 20:
                alertas.append(f"Sobran alumnos en {grupo} (actual: {cantidad}, máximo: 20).")

        # Preparamos los contadores de ambos servicios.
        turnos_conserjeria = {}
        turnos_limpieza = {}
        zonas_asignadas = {}
        for turno in TURNOS:
            turnos_conserjeria[turno] = 0
            turnos_limpieza[turno] = 0
            for zona in ZONAS:
                zonas_asignadas[(zona, turno)] = 0

        # Conserjería
        for conserje in self.conserjes:
            if conserje.es_activo:
                turnos_conserjeria[conserje.turno] += 1

        total = sum(turnos_conserjeria.values())
        if total < 4:
            alertas.append(f"Falta personal de conserjería (actual: {total} de 4).")

        for turno, cantidad in turnos_conserjeria.items():
            if cantidad != 2:
                alertas.append(f"Conserjería ({turno}): hay {cantidad}, se necesitan 2.")

        # Limpieza: contamos el turno y la zona en el mismo recorrido.
        for persona in self.limpieza:
            if persona.es_activo:
                turnos_limpieza[persona.turno] += 1
                zonas_asignadas[(persona.zona_asignada, persona.turno)] += 1

        total = sum(turnos_limpieza.values())
        if total < 6:
            alertas.append(f"Falta personal de limpieza (actual: {total} de 6).")
        elif total > 6:
            alertas.append(f"Hay {total} personas de limpieza y se necesitan 6.")
        else:
            for turno, cantidad in turnos_limpieza.items():
                if cantidad != 3:
                    alertas.append("Reparto de turnos de limpieza incorrecto.")
                    break

        for (zona, turno), cantidad in zonas_asignadas.items():
            if cantidad == 0:
                alertas.append(f"Falta personal de limpieza en {zona} ({turno}).")
            elif cantidad > 1:
                alertas.append(f"Hay {cantidad} personas de limpieza en {zona} ({turno}).")

        return alertas

    def validar_requisitos_notas(self, grupo: str) -> bool:
        """Exige de 10 a 20 alumnos activos y profesor en las 8 asignaturas."""
        if grupo not in GRUPOS_VALIDOS:
            return False

        cantidad = self.contar_alumnos_activos(grupo)
        if not 10 <= cantidad <= 20:
            return False

        materias = set()
        for asignatura in self.asignaturas:
            if asignatura.grupo == grupo:
                if not asignatura.id_profesor_asignado:
                    return False
                materias.add(asignatura.id_asignatura)

        return len(materias) == 8

# ------------------FUNCIONES AUX---------------------
def generar_id(personas: list, prefijo: str) -> str:
    """Genera un id dependiendo del tipo de la clase"""
    id_max = 0

    for persona in personas:
        # tengo que quitar el prefijo de alu y convertir la parte númerica en un número y después compararlo con el max
        id_persona = int(persona.id_persona.removeprefix(prefijo))
        id_max = max(id_max, id_persona)

    id_max += 1
    id_generado = f"{prefijo}{id_max:03d}"
    return id_generado


def generar_correo(identificador: str, nombre: str = "", apellidos: str = "") -> str:
    """Genera el correo corporativo según el identificador."""

    identificador = identificador.strip().upper()

    if identificador.startswith("ALU"):
        return f"al{identificador.removeprefix('ALU')}@g.educaand.es"

    if identificador.startswith("PROF"):
        if not nombre.strip() or not apellidos.strip():
            raise ValueError("El profesor necesita nombre y apellidos")

        return f"{nombre.strip()[0].lower()}{apellidos.split()[0].lower()}@g.educaand.es"

    return "N/A"

def pedir_datos_personales() -> dict:
    """Solicita los datos personales"""

    nombre = input("Nombre: ").strip()
    apellidos = input("Apellidos: ").strip()
    telefono = input("Teléfono: ").strip()
    email_personal = input("Correo personal: ").strip()

    return {
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_personal": email_personal,
        "fecha_ingreso": date.today(),
        "fecha_salida": None
    }

def pedir_grupo() -> str:
    return elegir_opcion(GRUPOS_VALIDOS, "Elige un grupo: ")

def elegir_opcion(opciones: tuple[str, ...], mensaje: str) -> str:
    for indice, valor in enumerate(opciones):
        print(f"- {indice} | {valor}")

    while True:
        try:
            indice = int(input(mensaje))
        except ValueError:
            print("Debes introducir un número entero.")
            continue

        if 0 <= indice < len(opciones):
            return opciones[indice]
        print("Elige uno de los números de la lista.")

def pedir_turno() -> str:
    return elegir_opcion(TURNOS, "Elige un turno: ")

def pedir_zona() -> str:
    return elegir_opcion(ZONAS, "Elige una zona: ")

def matricular_alumno(gestor: GestorInstituto, alumno: Alumno) -> None:
    """Genera las ocho notas vacías del alumno según su grupo."""

    asignaturas_alumno: list[Asignatura] = []

    for asignatura in gestor.asignaturas:
        if asignatura.grupo == alumno.grupo_actual:
            asignaturas_alumno.append(asignatura)

    for asignatura in asignaturas_alumno:
        gestor.notas.append(Nota(CURSO, alumno.id_persona, alumno.grupo_actual, asignatura.id_asignatura))

# -----------------FUNCIONES DEL MENÚ----------------

def alta_alumno(gestor: GestorInstituto) -> Alumno:
    """solicita los datos del alumno, genera su correo corporativo, crea su objeto y genera automáticamente las ocho filas de notas vacías para sus asignaturas"""
    datos_personales = pedir_datos_personales()
    id = generar_id(gestor.alumnos, "ALU")
    correo = generar_correo(id, datos_personales["nombre"], datos_personales["apellidos"])
    grupo = pedir_grupo()

    return Alumno(id, datos_personales["nombre"], datos_personales["apellidos"], datos_personales["telefono"], correo,datos_personales["email_personal"], datos_personales["fecha_ingreso"],grupo,CURSO, datos_personales["fecha_salida"])

def alta_profesor(gestor: GestorInstituto) -> Profesor:
    """solicita los datos del docente, genera su correo corporativo y registra el objeto Profesor"""
    datos_personales = pedir_datos_personales()
    id = generar_id(gestor.profesores, "PROF")
    correo = generar_correo(id, datos_personales["nombre"], datos_personales["apellidos"])

    return Profesor(id, datos_personales["nombre"], datos_personales["apellidos"],datos_personales["telefono"], correo, datos_personales["email_personal"], datos_personales["fecha_ingreso"], CURSO, [], datos_personales["fecha_salida"])

def alta_conserje(gestor: GestorInstituto) -> Conserje:
    """registra el objeto Conserje asignándole turno inicial"""
    datos_personales = pedir_datos_personales()
    id = generar_id(gestor.conserjes, "CNS")
    correo = generar_correo(id, datos_personales["nombre"], datos_personales["apellidos"])
    turno = pedir_turno()
    return Conserje(id, datos_personales["nombre"], datos_personales["apellidos"], datos_personales["telefono"], correo, datos_personales["email_personal"], datos_personales["fecha_ingreso"], turno,datos_personales["fecha_salida"])

def alta_limpieza(gestor: GestorInstituto) -> PersonalLimpieza:
    """registra el objeto PersonalLimpieza asignándole turno y zona inicial"""
    datos_personales = pedir_datos_personales()
    id = generar_id(gestor.limpieza, "LMP")
    correo = generar_correo(id, datos_personales["nombre"], datos_personales["apellidos"])
    turno = pedir_turno()
    zona = pedir_zona()

    return PersonalLimpieza(id, datos_personales["nombre"], datos_personales["apellidos"], datos_personales["telefono"], correo, datos_personales["email_personal"], datos_personales["fecha_ingreso"], turno, zona, datos_personales["fecha_salida"])

def dar_de_baja(personas: list[Persona] | list[Alumno] | list[Profesor] | list[Conserje] | list[PersonalLimpieza]) -> None:
    """Busca una persona por su identificador y la da de baja."""
    for persona in personas:
        print(f" | {persona.id_persona} - {persona.nombre_completo}")

    persona_elegida = input("Escribe el id de la persona que quieras dar de baja: ").strip().upper()

    for persona in personas:
        if persona.id_persona == persona_elegida:
            if persona.es_activo:
                persona.dar_de_baja()
                print("Baja confirmada")
            else:
                print("Ya está de baja")
            break
    else:
        print("Id no encontrado")

def cambiar_turno(gestor: GestorInstituto) -> None:
    personal = [p for p in gestor.conserjes + gestor.limpieza if p.es_activo]
    if not personal:
        print("No hay personal activo de conserjería o limpieza.")
        return

    for persona in personal:
        servicio = "Conserjería" if isinstance(persona, Conserje) else "Limpieza"
        print(f"{persona.id_persona} | {persona.nombre_completo} | {servicio} | {persona.turno}")

    identificador = input("ID del trabajador: ").strip().upper()
    for persona in personal:
        if persona.id_persona == identificador:
            turno = pedir_turno()
            if turno == persona.turno:
                print("Ya tiene asignado ese turno.")
                return
            persona.cambiar_turno(turno)
            print(f"Nuevo turno de {persona.nombre_completo}: {persona.turno}")
            return
    print("No hay personal activo con ese ID en conserjería o limpieza.")

def cambiar_zona(gestor: GestorInstituto) -> None:
    personal = [p for p in gestor.limpieza if p.es_activo]
    if not personal:
        print("No hay personal de limpieza activo.")
        return

    for persona in personal:
        print(f"{persona.id_persona} | {persona.nombre_completo} | {persona.turno} | {persona.zona_asignada}")

    identificador = input("ID del trabajador de limpieza: ").strip().upper()
    for persona in personal:
        if persona.id_persona == identificador:
            zona = pedir_zona()
            if zona == persona.zona_asignada:
                print("Ya tiene asignada esa zona.")
                return
            persona.cambiar_zona(zona)
            print(f"Nueva zona de {persona.nombre_completo}: {persona.zona_asignada}")
            return
    print("No hay personal de limpieza activo con ese ID.")

# ---------------- MENÚ PRINCIPAL ----------------

def menu_principal() -> None:
    """Inicializa el gestor y muestra el menú principal."""

    # Creamos el objeto gestor
    gestor = GestorInstituto(ARCHIVO_ENTRADA)

    # Cargamos los datos del Excel una sola vez
    gestor.cargar_datos()

    separador = "===================================================================================================" 
    titulo = "SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW"

    while True:
        print(separador)
        print(titulo.center(68))
        print(separador)
        print("[!] ALERTAS Y ESTADO DEL CENTRO:")

        alertas = gestor.obtener_alertas_sistema()
        # Si falta personal, resumimos los avisos de cobertura de ese servicio.
        falta_conserjeria = any(a.startswith("Falta personal de conserjería (") for a in alertas)
        falta_limpieza = any(a.startswith("Falta personal de limpieza (") for a in alertas)

        for alerta in alertas:
            if falta_conserjeria and alerta.startswith("Conserjería ("):
                continue
            if falta_limpieza and alerta.startswith("Falta personal de limpieza en "):
                continue

            if alerta.startswith("Falta personal de "):
                alerta = alerta.split(" (actual:")[0]
            else:
                alerta = alerta.replace("(actual:", "(Actual:")
                alerta = alerta.replace(", mínimo:", " / Mínimo:").replace(", máximo:", " / Máximo:")
            print(f"    [!] ALERTA: {alerta}")

        if not alertas:
            print("    Todo está correcto.")

        print(separador)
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
        print(separador)

        # Validamos que la opción sea un número entero
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Debes introducir un número entero.")
            continue

        # Ejecutamos la opción seleccionada
        match opcion:
            case 1:
                # Alta de alumno
                alumno = alta_alumno(gestor)
                gestor.alumnos.append(alumno)
                matricular_alumno(gestor, alumno)
            case 2:
                # Alta de profesor
                profesor = alta_profesor(gestor)
                gestor.profesores.append(profesor)

            case 3:
                # Alta de conserje
                conserje = alta_conserje(gestor)
                gestor.conserjes.append(conserje)

            case 4:
                # Alta de personal de limpieza
                personal_limpieza = alta_limpieza(gestor)
                gestor.limpieza.append(personal_limpieza)

            case 5:
                # Baja de alumno
                dar_de_baja(gestor.alumnos)
            case 6:
                # Baja de profesor
                dar_de_baja(gestor.profesores)
            case 7:
                # Baja de conserje
                dar_de_baja(gestor.conserjes)

            case 8:
                # Baja de personal de limpieza
                dar_de_baja(gestor.limpieza)

            case 9:
                # Cambiar Turno
                cambiar_turno(gestor)

            case 10:
                # Cambiar Zona
                cambiar_zona(gestor)

            case 11:
                # no me ha dado tiempo a más
                # Asignar profesor a una asignatura
                pass

            case 12:
                # Introducir o modificar nota individual
                pass

            case 13:
                # Introducción masiva de notas
                pass

            case 14:
                # Imprimir expediente de alumno
                pass

            case 15:
                # Guardar cambios y salir
                try:
                    gestor.guardar_datos()
                    print("Cambios guardados correctamente.")
                    return
                except OSError as error:
                    print(f"Error al guardar los datos: {error}")

            case _:
                print("Opción incorrecta. Introduce un número del 1 al 15.")


# ---------------- EJECUCIÓN DEL PROGRAMA ----------------

if __name__ == "__main__":
    menu_principal()
