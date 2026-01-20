import streamlit as st

# Configuración de la página
st.set_page_config(page_title="makro PRO - Carnicería", layout="centered")

# Estilo visual
st.markdown("""
    <style>
    .main { background-color: #f5f5f5; }
    .stMetric { background-color: #ffffff; padding: 10px; border-radius: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #b30000;'>🥩 makro PRO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-weight: bold;'>Control de Desposte y Rendimiento</p>", unsafe_allow_html=True)

# --- SECCIÓN 1: ENTRADAS PRINCIPALES ---
with st.expander("📥 DATOS DE LA MEDIA RES", expanded=True):
    col1, col2 = st.columns(2)
    peso_res = col1.number_input("Peso Media Res (kg)", value=115.630, format="%.3f")
    costo_act = col2.number_input("Costo $/kg Hoy", value=6500)
    nuevo_c = st.number_input("SIMULAR COSTO NUEVO ($/kg)", value=7200)

st.divider()

# --- SECCIÓN 2: LOS 27 CORTES ---
# Lista: (Nombre, Kg Estimados, Precio Actual)
cortes_data = [
    ("NALGA", 4.52, 18200), ("VACIO", 3.65, 18800), ("ASADO", 8.71, 15999),
    ("MATAMBRE", 1.32, 14999), ("PECETO", 1.60, 19500), ("BOLA DE LOMO", 3.20, 16500),
    ("CUADRADA", 3.40, 16500), ("COLITA CUADRIL", 1.20, 18500), ("CUADRIL", 2.80, 18000),
    ("ENTRAÑA", 0.60, 19000), ("LOMO", 1.10, 21000), ("PALOMITA", 0.90, 14500), 
    ("PALETA", 3.50, 14500), ("ROAST BEEF", 4.20, 14000), ("TORTUGUITA", 1.10, 14000), 
    ("GARRÓN", 1.20, 9500), ("BRAZUELO", 1.10, 9500), ("FALDA", 3.80, 8500), 
    ("AGUJA", 2.50, 11000), ("PECHO", 2.30, 10500), ("MARUCHA", 1.40, 13500), 
    ("ARAÑITA", 0.25, 17000), ("TAPA DE ASADO", 1.80, 15000), ("TAPA DE NALGA", 1.40, 14500), 
    ("PECHO CON MANTA", 2.10, 9800), ("GRASA", 8.50, 500), ("HUESO", 15.20, 300)
]

st.write("### 🔪 Ajuste de Cortes")
total_kg = 0
total_venta_simulada = 0

for nombre, kg_d, p_d in cortes_data:
    with st.container():
        c_a, c_b, c_c = st.columns([2, 2, 2])
        # Nombre y KG
        k = c_a.number_input(f"{nombre} (kg)", value=kg_d, key=f"k_{nombre}", format="%.3f")
        # Precio actual
        p = c_b.number_input(f"Precio $", value=p_d, key=f"p_{nombre}")
        
        # Cálculo de sugerido automático
        indice = p / costo_act if costo_act > 0 else 0
        sugerido = nuevo_c * indice
        
        c_c.markdown(f"<div style='margin-top:25px;'><b>Sugerido:</b><br><span style='color:red;'>${sugerido:,.0f}</span></div>", unsafe_allow_html=True)
        
        total_kg += k
        total_venta_simulada += (k * sugerido)

st.divider()

# --- SECCIÓN 3: RESULTADOS ---
merma = peso_res - total_kg
rinde_porc = (total_kg / peso_res) * 100 if peso_res > 0 else 0

st.write("### 📊 Balance Final")
res1, res2 = st.columns(2)

res1.metric("TOTAL CARNE", f"{total_kg:.2f} kg")
res2.metric("MERMA/DESPERDICIO", f"{merma:.2f} kg", delta=f"{100-rinde_porc:.1f}%", delta_color="inverse")

st.success(f"📈 RENDIMIENTO: {rinde_porc:.1f}%")

# Botón de ayuda
if st.button("❓ ¿Cómo usar?"):
    st.info("Cambiá los kilos según lo que pesaste en el desposte. El 'Sugerido' te dice a cuánto tendrías que vender ese corte si el costo de la media res sube al valor que pusiste en 'Simular Costo Nuevo'.")
