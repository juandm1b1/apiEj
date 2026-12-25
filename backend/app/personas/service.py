import sqlite3
from fastapi import Depends, HTTPException, status
from app.core.database import get_db
from app.personas import repository
from app.personas.schemas import Persona

# Aquí va la lógica de negocio y las reglas de error HTTP (404 si no existe, 400 si está duplicado). 
# El servicio recibe la conexión vía Depends(get_db) y llama al repositorio.

class PersonaService:
    def __init__(self, con: sqlite3.Connection):
        self.con = con

    def obtener(self, documento: str) -> dict:
        persona = repository.get_by_documento(self.con, documento)
        if persona is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Persona con documento '{documento}' no encontrada",
            )
        return persona

    def listar(self) -> list[dict]:
        return repository.get_all(self.con)

    def crear(self, persona: Persona) -> Persona:
        try:
            repository.create(self.con, persona)
        except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe la persona con el documento '{persona.documento}'",
            )
        return persona

    def eliminar(self, documento: str) -> None:
        filas_borradas = repository.delete(self.con, documento)
        if filas_borradas == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Persona con documento '{documento}' no encontrada",
            )


def get_persona_service(con: sqlite3.Connection = Depends(get_db)) -> PersonaService:
    return PersonaService(con)