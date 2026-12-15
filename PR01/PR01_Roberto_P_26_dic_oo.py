# Roberto Ponce Paniagua - 26 Dic - VERSIÓN B - POO
# --- Imports
from abc import ABC, abstractmethod
from datetime import date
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
        pass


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
            "asignaturas_impartidas": self.asignaturas_impartidas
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
        self.alumnos: list[Alumno] = []
        self.profesores: list[Profesor] = []
        self.conserjes: list[Conserje] = []
        self.limpieza: list[PersonalLimpieza] = []
        self.asignaturas: list[Asignatura] = []
        self.notas: list[Nota] = []

    def cargar_datos(self) -> None:
        """Lee el Excel y convierte cada fila en un objeto."""

        # Abrimos el archivo Excel
        with pd.ExcelFile(self.file_path, engine="openpyxl") as excel:

            # Obtenemos los nombres de las hojas
            hojas = excel.sheet_names

            # Recorremos todas las hojas
            for hoja in hojas:

                # Convertimos la hoja en un DataFrame
                df = pd.read_excel(excel, sheet_name=hoja, dtype=object)

                # Convertimos los valores vacíos en None
                df = df.astype(object).where(pd.notna(df), None)

                # Convertimos el DataFrame en una lista de diccionarios
                datos = df.to_dict(orient="records")

                # Recorremos cada fila de la hoja
                for fila in datos:

                    # Convertimos las fechas de str a date
                    for campo in ("fecha_ingreso", "fecha_salida"):
                        if isinstance(fila.get(campo), str):
                            fila[campo] = date.fromisoformat(fila[campo])

                    # Creamos los objetos según la hoja
                    match hoja:
                        case "Alumnos":
                            alumno = Alumno(**fila)
                            self.alumnos.append(alumno)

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
                            self.profesores.append(profesor)

                        case "Conserjeria":
                            fila["email_corporativo"] = "N/A"
                            conserje = Conserje(**fila)
                            self.conserjes.append(conserje)

                        case "Limpieza":
                            fila["email_corporativo"] = "N/A"
                            persona = PersonalLimpieza(**fila)
                            self.limpieza.append(persona)

                        case "Asignaturas":
                            asignatura = Asignatura(**fila)
                            self.asignaturas.append(asignatura)

                        case "Notas":
                            nota = Nota(**fila)
                            self.notas.append(nota)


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
                df = pd.DataFrame(filas)

                # Guardamos cada DataFrame en su correspondiente hoja
                df.to_excel(escritor, sheet_name=nombre_hoja, index=False)

    def obtener_alertas_sistema(self):
        """Comprueba el alumnado por grupo y la cobertura del personal"""

        # Posibles Alertas Dinámicas del Sistema:ç
        # ---

        # 1. Falta personal de conserjería (Si hay menos de 4 conserjes activos).

        # 2. Reparto de turnos de conserjería incorrecto (Si no hay exactamente 2 en Mañana y 
        # 2 en Tarde).

        # 3. Falta personal de limpieza (Si hay menos de 6 personas de limpieza activas).

        # 4. Reparto de turnos del personal de limpieza incorrecto (Si hay 6 personas pero el 
        # total en Mañana es != 3 o Tarde != 3).

        # 5. Zonas asignadas al personal limpieza mal repartidos (Si alguna combinación de 
        # Planta + Turno queda descubierta

        alertas = []

        # -- ALUMNOS --
        
        contador_alumnos = {}

        for grupo in GRUPOS_VALIDOS:
            contador_alumnos[grupo] = 0
            for alumno in self.alumnos:
                if alumno.es_activo and alumno.grupo_actual == grupo:
                        contador_alumnos[grupo] += 1

        for grupo, cantidad in contador_alumnos.items():
            if cantidad < 10:
                alertas.append(f"Faltan alumnos en {grupo} (Actual: {cantidad} / Mínimo: 10)")
            elif cantidad > 20:
                alertas.append(f"Sobran alumnos en {grupo} (Actual: {cantidad} / Máximo: 20)")
        
        # -- CONSERJERIA --

        turnos_conserjeria = {}
        contador_consejero = 0

        for turnos in TURNOS:
            turnos_conserjeria[turnos] = 0

        for consejero in self.conserjes:
            turnos_conserjeria[consejero.turno] += 1

        if turnos_conserjeria["Mañana"] != 2 or turnos_conserjeria["Tarde"] != 2:
            alertas.append(f"Reparto de turnos de conserjería incorrecto (Mañana: {turnos_conserjeria["Mañana"]} de 2 | Tarde: {turnos_conserjeria["Tarde"]} de 2)")

        for consejero in self.conserjes:
            if consejero.es_activo:
                contador_consejero += 1

        if contador_consejero < 4:
            alertas.append(f"Falta personal de conserjería: {contador_consejero} min: 4")

        # -- LIMPIEZA --
        contador_limpieza = 0
        turnos_limpieza = {}

        for persona in self.limpieza:
            if persona.es_activo:
                contador_limpieza += 1

        if contador_limpieza < 6:
            alertas.append(f"Falta personal de limpieza (Actual {contador_limpieza} Min: 6)")

        for turnos in TURNOS:
            turnos_limpieza[turnos] = 0        
        
        for persona in self.limpieza:
            if persona.turno == "Mañana":
                turnos_limpieza["Mañana"] += 1
            elif persona.turno == "Tarde":
                turnos_limpieza["Tarde"] += 1

        total_turnos_limpieza = turnos_limpieza["Mañana"] + turnos_limpieza["Tarde"]

        if total_turnos_limpieza == 6:
            if turnos_limpieza["Mañana"] != 3 or turnos_limpieza["Tarde"] != 3:
                alertas.append("Reparto de turnos de limpieza incorrecto.")

        # -- Zonas Asignadas --

        

    def validar_requisitos_notas(self, grupo: str):
        """Comprueba los alumnos activos y los profesores asignados al grupo"""
        pass

