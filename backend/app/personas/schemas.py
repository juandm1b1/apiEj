from typing import Optional
from pydantic import BaseModel

# Modelos Pydantic

class Persona(BaseModel):
    documento: str
    nombre: str
    apellido: str
    edad: Optional[int] = None