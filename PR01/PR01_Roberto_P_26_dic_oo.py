# Roberto Ponce Paniagua - 26 Dic - VERSIÓN B - POO

# --- Imports
from datetime import date
from pathlib import Path
import pandas as pd
from abc import ABC, abstractmethod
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
        """Devuelve el nombre y los apellidos."""
        return f"{self.nombre} {self.apellidos}"

    @property
    def es_activo(self) -> bool:
        """Comprueba si la persona sigue activa en el centro."""
        return self.fecha_salida is None

    def dar_de_baja(self) -> None:
        """Establece la fecha de salida al día actual."""
        self.fecha_salida = date.today()

    @abstractmethod
    def to_dict(self) -> dict:
        """Convierte los atributos de la persona en un diccionario."""
        pass


# -- CLASE ALUMNO --

class Alumno(Persona):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date,grupo_actual: str,curso_academico: str ,fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)

def to_dict(self) -> dict:
    """Convierte el objeto alumno en un diccionario."""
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
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, curso_academico: date, asignaturas_impartidas: list[str], fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)

        self.curso_academico = curso_academico
        self.asignaturas_impartidas = asignaturas_impartidas


    @abstractmethod
    def to_dict(self) -> dict:
        """Convierte el objeto alumno en un diccionario."""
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

        self.turno = turno

    @abstractmethod
    def to_dict(self) -> dict:
        """Convierte el objeto alumno en un diccionario."""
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

    def cambiar_turno(self, turno) -> None:
        if turno not in TURNOS:
            raise ValueError("Turno no valido")
        
        self.turno = turno

# -- CLASE CONSERJE  --

class conserje(PersonalCentro):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, turno: str, fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, turno, fecha_salida)

    @abstractmethod
    def to_dict(self) -> dict:
        return super().to_dict()

# -- CLASE PERSONALLIMPIEZA --
class personalLimpieza(PersonalCentro):
    def __init__(self, id_persona: str, nombre: str, apellidos: str, telefono: str, email_corporativo: str, email_personal: str, fecha_ingreso: date, turno: str,zona_asignada: str, fecha_salida: date | None = None) -> None:
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, turno, fecha_salida)

        self.zona_asignada = zona_asignada

    def cambiar_zona(self, zona) -> None:
        if zona not in ZONAS:
            raise ValueError("Zona no valida")
        self.zona_asignada = zona


    @abstractmethod
    def to_dict(self) -> dict:
        """Convierte el objeto alumno en un diccionario."""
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