import streamlit as st
from dataclasses import dataclass

# 1. Definición de la Estructura (Registro principal)
@dataclass
class Camiseta:
    id_camiseta: str
    club: str
    anio: int
    precio: float
    edicion: str

# 2. Base de Datos simulada (Catálogo ampliado)
def cargar_catalogo():
    return [
        Camiseta("RG-86-RIV", "River Plate", 1986, 95000.0, "Titular"),
        Camiseta("RG-06-ARG", "Selección Argentina", 2006, 110000.0, "Suplente"),
        Camiseta("RG-07-MIL", "AC Milan", 2007, 105000.0, "Titular"),
        Camiseta("RG-10-BAR", "FC Barcelona", 2010, 115000.0, "Titular"),
        Camiseta("RG-94-ARG", "Selección Argentina", 1994, 120000.0, "Suplente"),
        Camiseta("RG-00-BOC", "Boca Juniors", 2000, 90000.0, "Titular"),
        Camiseta("RG-86-ARG", "Selección Argentina", 1986, 150000.0, "Titular"),
        Camiseta("RG-02-RMA", "Real Madrid", 2002, 100000.0, "Titular"),
        Camiseta("RG-87-NAP", "Napoli", 1987, 130000.0, "Titular"),
        Camiseta("RG-98-FRA", "Selección Francia", 1998, 95000.0, "Titular")
    ]

# 3. Configuración de la página
st.set_page_config(page_title="RetroGoles", page_icon="⚽", layout="wide")

st.title("⚽ RetroGoles - E-commerce de Colección")
st.markdown("Encontrá las camisetas más icónicas de la historia del fútbol.")

# 4. Inicializar el carrito en la sesión
if 'carrito' not in st.session_state:
    st.session_state.carrito = []

catalogo = cargar_catalogo()

# 5. Interfaz dividida en dos columnas: Catálogo y Carrito
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Catálogo Histórico")
    
    # Buscador simple
    busqueda = st.text_input("Buscar por club o país...", "")
    
    for cami in catalogo:
        # Filtro de búsqueda
        if busqueda.lower() in cami.club.lower() or busqueda == "":
            with st.container():
                st.write(f"**{cami.club} ({cami.anio}) - Edición {cami.edicion}**")
                st.write(f"ID: {cami.id_camiseta} | Precio: ${cami.precio:,.2f}")
                
                # Botón para agregar al carrito
                if st.button(f"Agregar al carrito", key=f"add_{cami.id_camiseta}"):
                    st.session_state.carrito.append(cami)
                    st.success(f"¡{cami.club} {cami.anio} agregada!")
                st.divider()

with col2:
    st.subheader("🛒 Tu Carrito")
    
    if len(st.session_state.carrito) == 0:
        st.info("El carrito está vacío.")
    else:
        total = 0.0
        # Usamos enumerate para tener el índice exacto a eliminar
        for i, item in enumerate(st.session_state.carrito):
            cols = st.columns([4, 1])
            with cols[0]:
                st.write(f"- {item.club} '{str(item.anio)[-2:]} : ${item.precio:,.2f}")
                total += item.precio
            with cols[1]:
                # Botón para eliminar (ícono de tacho/cruz)
                if st.button("❌", key=f"del_{i}"):
                    st.session_state.carrito.pop(i) # Elimina el registro de la lista
                    st.rerun() # Recarga la app para actualizar la vista

        st.markdown("---")
        st.markdown(f"### Total: ${total:,.2f}")
        
        if st.button("Finalizar Compra", type="primary"):
            st.balloons()
            st.success("¡Compra simulada con éxito! Gracias por elegir RetroGoles.")
            # Vaciar carrito después de comprar
            st.session_state.carrito.clear()
            # st.rerun() # Opcional: descomentar si querés que se recargue solo tras comprar
            