from fastapi import APIRouter, Depends, status
from app.personas.schemas import Persona
from app.personas.service import PersonaService, get_persona_service

# app/personas/router.py -> Solo define las rutas HTTP y delega en el servicio.

router = APIRouter(prefix="/personas", tags=["personas"])


@router.get("/{documento}", response_model=Persona)
def get_persona(
    documento: str,
    service: PersonaService = Depends(get_persona_service),
):
    return service.obtener(documento)


@router.get("", response_model=list[Persona])
def get_all_personas(
    service: PersonaService = Depends(get_persona_service),
):
    return service.listar()


@router.post("", response_model=Persona, status_code=status.HTTP_201_CREATED)
def create_persona(
    persona: Persona,
    service: PersonaService = Depends(get_persona_service),
):
    return service.crear(persona)


@router.delete("/{documento}", status_code=status.HTTP_204_NO_CONTENT)
def delete_persona(
    documento: str,
    service: PersonaService = Depends(get_persona_service),
):
    service.eliminar(documento)