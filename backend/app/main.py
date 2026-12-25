from fastapi import FastAPI
from app.personas.router import router as personas_router
from fastapi.middleware.cors import CORSMiddleware


# Se crea la app y monta el router.

app = FastAPI(
    title="API personas ejemplo",
    description="API básica para consultar y agregar personas en SQLite",
)

app.include_router(personas_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],  # Origen de Streamlit
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)





# def get_cursor(con: sqlite3.Connection = Depends(get_db)):
#     return con.cursor()    


# @app.get("/personas/{documento}", response_model=Persona)
# def get_persona(documento: str, cursor = Depends(get_cursor)):
#     cursor.execute(
#         "SELECT documento, nombre, apellido, edad FROM personas WHERE documento = ?", (documento,),
#     )
#     fila = cursor.fetchone()
        
#     if fila is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Persona con documento '{documento}' no encontrada",
#         )
        
#     return dict(fila)

# @app.get("/personas", response_model=list)
# def get_all_personas(cursor = Depends(get_cursor)):
#     cursor.execute(
#         "SELECT * FROM personas ORDER BY documento DESC"
#     )
#     filas = cursor.fetchall()
#     personas=[]
#     for fila in filas:
#         personas.append(dict(fila))
#     return personas
#     #return [dict(f) for f in cursor.fetchall()]


# @app.post("/personas", response_model=Persona, status_code=status.HTTP_201_CREATED)
# def create_persona(persona: Persona, con: sqlite3.Connection = Depends(get_db)):
#     cursor=con.cursor()
#     try:
#         cursor.execute(
#             """
#             INSERT INTO personas (documento, nombre, apellido, edad)
#             VALUES (?, ?, ?, ?)
#             """, (persona.documento, persona.nombre, persona.apellido, persona.edad),
#         )
#         con.commit()    
#     except sqlite3.IntegrityError:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail=f"Ya existe la persona con el documento '{persona.documento}'",
#         )
#     return persona


# @app.delete("/personas/{documento}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_persona(documento: str, con: sqlite3.Connection = Depends(get_db)):
#     cursor=con.cursor()
#     cursor.execute(
#             "DELETE FROM personas WHERE documento = ?", (documento,),
#         )
#     con.commit()
#     if cursor.rowcount == 0:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Persona con documento '{documento}' no encontrada",
#         )