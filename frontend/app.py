import requests
import streamlit as st

# URL base de tu backend FastAPI
API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Gestión de Personas", layout="wide")
st.title("📋 Gestión de Personas")

# --- Formulario para crear una nueva persona (POST) ---
with st.expander("➕ Agregar nueva persona", expanded=False):
    with st.form("crear_persona"):
        documento = st.text_input("Documento")
        nombre = st.text_input("Nombre")
        apellido = st.text_input("Apellido")
        edad = st.number_input("Edad", min_value=0, step=1)
        submitted = st.form_submit_button("Crear")

        if submitted:
            if not documento or not nombre or not apellido:
                st.warning("Documento, nombre y apellido son obligatorios.")
            else:
                payload = {
                    "documento": documento,
                    "nombre": nombre,
                    "apellido": apellido,
                    "edad": int(edad) if edad > 0 else None,
                }
                try:
                    resp = requests.post(
                        f"{API_URL}/personas", json=payload, timeout=5
                    )
                    if resp.status_code == 201:
                        st.success("Persona creada exitosamente.")
                        st.rerun()  # Refresca la lista
                    elif resp.status_code == 400:
                        st.error(
                            "Error: Ya existe una persona con ese documento."
                        )
                    else:
                        st.error(f"Error inesperado: {resp.status_code}")
                except requests.exceptions.RequestException as e:
                    st.error(f"No se pudo conectar al backend: {e}")

# --- Listado de personas (GET) ---
st.subheader("Personas registradas")
try:
    response = requests.get(f"{API_URL}/personas", timeout=5)
    response.raise_for_status()
    personas = response.json()

    if not personas:
        st.info("No hay personas registradas todavía.")
    else:
        for p in personas:
            with st.container(border=True):
                col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
                col1.write(f"**Documento:** {p['documento']}")
                col2.write(f"**Nombre:** {p['nombre']}")
                col3.write(f"**Apellido:** {p['apellido']}")
                col4.write(f"**Edad:** {p.get('edad', 'N/A')}")

                # Botón para eliminar (DELETE)
                if st.button(
                    "Eliminar", key=f"del_{p['documento']}", type="secondary"
                ):
                    try:
                        del_resp = requests.delete(
                            f"{API_URL}/personas/{p['documento']}", timeout=5
                        )
                        if del_resp.status_code == 204:
                            st.success(
                                f"Persona {p['documento']} eliminada."
                            )
                            st.rerun()
                        elif del_resp.status_code == 404:
                            st.error("La persona ya no existe.")
                        else:
                            st.error(
                                f"Error al eliminar: {del_resp.status_code}"
                            )
                    except requests.exceptions.RequestException as e:
                        st.error(f"Error de conexión: {e}")

except requests.exceptions.RequestException as e:
    st.error(f"No se pudo obtener la lista de personas: {e}")

# --- Búsqueda por documento (GET) ---
st.subheader("🔍 Buscar por documento")
doc_buscar = st.text_input("Ingresa el documento a buscar")
if doc_buscar:
    try:
        resp = requests.get(
            f"{API_URL}/personas/{doc_buscar}", timeout=5
        )
        if resp.status_code == 200:
            data = resp.json()
            st.json(data)
        elif resp.status_code == 404:
            st.warning(
                f"No se encontró una persona con documento '{doc_buscar}'."
            )
        else:
            st.error(f"Error en la búsqueda: {resp.status_code}")
    except requests.exceptions.RequestException as e:
        st.error(f"Error de conexión: {e}")