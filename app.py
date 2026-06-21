import streamlit as st
from dataclasses import dataclass

# 1. DISEÑO DEL REGISTRO PRINCIPAL
@dataclass
class CamisetaRetro:
    id_camiseta: str  # CLAVE PRIMARIA
    club: str
    anio: int
    precio: float
    edicion: str
    historia: str

# 2. CARGA DE DATOS (Simulación de Base de Datos)
@st.cache_data
def cargar_catalogo():
    return [
        CamisetaRetro("RG-1986-01", "Argentina", 1986, 150000.0, "Suplente", "Modelo azul utilizado contra Inglaterra (Mundial 86)."),
        CamisetaRetro("RG-2000-01", "Boca Juniors", 2000, 120000.0, "Titular", "Modelo final Copa Intercontinental vs Real Madrid."),
        CamisetaRetro("RG-1994-01", "Vélez Sarsfield", 1994, 95000.0, "Titular", "Campeón del Mundo en Japón vs Milan."),
        CamisetaRetro("RG-1996-01", "River Plate", 1996, 110000.0, "Titular", "Modelo campeón de la Copa Libertadores con Enzo Francescoli."),
        CamisetaRetro("RG-1998-01", "Chaco For Ever", 1998, 65000.0, "Titular", "Clásica a rayas negras y blancas, reliquia del fútbol chaqueño.")
    ]

catalogo = cargar_catalogo()

# 3. INTERFAZ GRÁFICA Y LÓGICA DE LA APP
st.set_page_config(page_title="RetroGoles", layout="wide")
st.title("⚽ RetroGoles - Marketplace de Reliquias")

# Inicializar sesión para el carrito
if 'carrito' not in st.session_state:
    st.session_state.carrito = []

# Layout en dos columnas
col_catalogo, col_carrito = st.columns([2, 1])

with col_catalogo:
    st.subheader("Buscador de Camisetas")
    
    # Filtros
    f_club = st.text_input("Filtrar por Club/Selección:")
    f_anio = st.number_input("Filtrar por Año (0 para todos):", min_value=0, max_value=2026, value=0)
    
    st.write("---")
    
    # Lógica de filtrado iterando sobre los registros
    for remera in catalogo:
        match_club = f_club.lower() in remera.club.lower() if f_club else True
        match_anio = (remera.anio == f_anio) if f_anio != 0 else True
        
        if match_club and match_anio:
            with st.container():
                st.markdown(f"### {remera.club} - {remera.anio} ({remera.edicion})")
                st.write(f"📖 **Historia:** {remera.historia}")
                st.write(f"🔑 **ID Único:** `{remera.id_camiseta}` | 💰 **Precio:** ${remera.precio:,.2f}")
                
                # El botón usa la CLAVE para identificar qué registro se seleccionó
                if st.button(f"Agregar al carrito", key=remera.id_camiseta):
                    st.session_state.carrito.append(remera)
                    st.success(f"¡Camiseta {remera.id_camiseta} agregada!")
                st.write("---")

with col_carrito:
    st.subheader("🛒 Tu Carrito")
    if not st.session_state.carrito:
        st.info("El carrito está vacío.")
    else:
        total = 0
        for item in st.session_state.carrito:
            st.write(f"- `{item.id_camiseta}`: {item.club} (${item.precio:,.2f})")