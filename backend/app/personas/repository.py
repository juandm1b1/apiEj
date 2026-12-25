import sqlite3
from app.personas.schemas import Persona

# La única capa que conoce SQL. 
# Recibe la conexión y devuelve datos puros (diccionarios o enteros), sin saber nada de HTTP ni de FastAPI.

def get_by_documento(con: sqlite3.Connection, documento: str) -> dict | None:
    cursor = con.cursor()
    cursor.execute(
        "SELECT documento, nombre, apellido, edad FROM personas WHERE documento = ?",
        (documento,),
    )
    fila = cursor.fetchone()
    return dict(fila) if fila is not None else None


def get_all(con: sqlite3.Connection) -> list[dict]:
    cursor = con.cursor()
    cursor.execute(
        "SELECT documento, nombre, apellido, edad FROM personas ORDER BY documento DESC"
    )
    return [dict(fila) for fila in cursor.fetchall()]


def create(con: sqlite3.Connection, persona: Persona) -> None:
    cursor = con.cursor()
    cursor.execute(
        """
        INSERT INTO personas (documento, nombre, apellido, edad)
        VALUES (?, ?, ?, ?)
        """,
        (persona.documento, persona.nombre, persona.apellido, persona.edad),
    )
    con.commit()


def delete(con: sqlite3.Connection, documento: str) -> int:
    cursor = con.cursor()
    cursor.execute(
        "DELETE FROM personas WHERE documento = ?",
        (documento,),
    )
    con.commit()
    return cursor.rowcount