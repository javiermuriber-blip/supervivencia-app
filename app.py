import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="Guía de Supervivencia del Adulto Disfuncional", page_icon="🎮", layout="centered")

# Estilo visual tipo RPG / Videojuego
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stButton>button { width: 100%; border-radius: 8px; font-weight: bold; background-color: #ff4b4b; color: white; }
    .stButton>button:hover { background-color: #ff2b2b; color: white; }
    </style>
""", unsafe_allow_html=True)

st.title("🎮 Guía de Supervivencia del Adulto Disfuncional")
st.markdown("### *Una vida en juego, o el juego en la vida.*")
st.write("Registra tus tareas diarias, mantén tus rachas y haz evolucionar a tu personaje desde una simple célula hasta la maestría absoluta.")

# Inicializar memoria interna de la sesión (para que guarde tus puntos mientras usas la app)
if "exp_total" not in st.session_state:
    st.session_state.exp_total = 0
if "nivel" not in st.session_state:
    st.session_state.nivel = 1
if "racha" not in st.session_state:
    st.session_state.racha = 0
if "historial_retos" not in st.session_state:
    st.session_state.historial_retos = {}

# Definición de Niveles y Títulos
def obtener_titulo(nivel):
    titulos = {
        1: "Célula",
        2: "Slime",
        3: "Slime consciente",
        4: "Slime con patitas",
        5: "Mamífero",
        6: "Mamífero con pulgares opuestos",
        10: "Humano",
        11: "Novato ilustre"
    }
    return titulos.get(nivel, f"Nivel {nivel} - Aventurero Funcional")

# Barra lateral de estado del personaje
st.sidebar.header("📊 Estado del Héroe")
titulo_actual = obtener_titulo(st.session_state.nivel)
st.sidebar.metric(label="Nivel Actual", value=st.session_state.nivel)
st.sidebar.text(f"Título: {titulo_actual}")
st.sidebar.metric(label="Experiencia Total (EXP)", value=st.session_state.exp_total)
st.sidebar.metric(label="Racha Actual", value=f"{st.session_state.racha} días 🔥")

exp_para_siguiente = st.session_state.nivel * 144
progreso = min(st.session_state.exp_total / exp_para_siguiente, 1.0)
st.sidebar.progress(progreso, text=f"Progreso de nivel ({st.session_state.exp_total}/{exp_para_siguiente} EXP)")

st.divider()

# Panel Principal de Retos Diarios
st.subheader("⚔️ Tus Retos de Hoy")
st.write("Marca los retos que hayas completado hoy para ganar experiencia y puntos de evolución.")

# Lista de retos predeterminados basados en tu plantilla
retos_base = [
    {"id": "cama", "nombre": "Hacer la cama", "dificultad": 1, "exp_base": 20},
    {"id": "ejercicio", "nombre": "Ejercicio / Actividad física", "dificultad": 2, "exp_base": 30},
    {"id": "lectura", "nombre": "Leer (páginas o tiempo)", "dificultad": 2, "exp_base": 25},
    {"id": "casa_limpia", "nombre": "Dejar la casa limpia al terminar el día", "dificultad": 3, "exp_base": 40},
    {"id": "proyecto", "nombre": "Avanzar en proyectos personales", "dificultad": 3, "exp_base": 50}
]

exp_ganada_hoy = 0
completado_todo = True

for reto in retos_base:
    col1, col2 = st.columns([3, 1])
    with col1:
        completado = st.checkbox(f"**{reto['nombre']}** (Dif: {reto['dificultad']})", key=reto['id'])
    with col2:
        st.text(f"+{reto['exp_base']} EXP")
    
    if completado:
        exp_ganada_hoy += reto['exp_base']

st.divider()

# Botón para registrar el día
if st.button("🚀 Registrar Acciones del Día y Subir EXP"):
    if exp_ganada_hoy > 0:
        st.session_state.exp_total += exp_ganada_hoy
        st.session_state.racha += 1
        
        # Sistema básico de subida de nivel
        if st.session_state.exp_total >= exp_para_siguiente:
            st.session_state.nivel += 1
            st.balloons()
            st.success(f"🎉 ¡FELICIDADES! Has ascendido al nivel {st.session_state.nivel}: **{obtener_titulo(st.session_state.nivel)}**")
        
        st.success(f"¡Has ganado {exp_ganada_hoy} puntos de EXP hoy! Tu racha subió a {st.session_state.racha} días.")
    else:
        st.warning("Selecciona al menos un reto completado para registrar tu día.")

# Instrucciones de uso
with st.expander("📖 Instrucciones y Reglas del Juego"):
    st.write("""
    - Este juego convierte tus hábitos diarios en un sistema RPG de evolución personal.
    - Cada nivel te otorga un título nuevo y te acerca más a ser el dueño absoluto de tu tiempo.
    - Mantén tu racha diaria activa para obtener mayores bonificaciones.
    """)
