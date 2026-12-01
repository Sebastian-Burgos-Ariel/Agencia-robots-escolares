import os
import pandas as pd
import plotly.express as px
import psycopg2
import streamlit as st

st.set_page_config(page_title="Agencia Jujuy - Analytics", layout="wide")

# ==============================================================================
# CREDENCIALES DE ACCESO (DICCIONARIO DE EMPLEADOS)
# ==============================================================================
USERS = {
    "empleado": "1234",
    "sebastian": "12345",
}
# ==============================================================================


def trigger_rerun():
    """Fuerza la recarga de la aplicación Streamlit de forma compatible."""
    if hasattr(st, "rerun"):
        st.rerun()
    elif hasattr(st, "experimental_rerun"):
        st.experimental_rerun()


# --- ESTADO DE SESIÓN (AUTENTICACIÓN) ---
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if "username" not in st.session_state:
    st.session_state["username"] = ""

if "show_password" not in st.session_state:
    st.session_state["show_password"] = False


# --- PANTALLA DE INICIO DE SESIÓN ---
if not st.session_state["authenticated"]:
    # Ventana central de login previa a cualquier gráfico o dato
    col_left, col_center, col_right = st.columns([1, 2, 1])

    with col_center:
        with st.container(border=True):
            # Logotipo vectorial (SVG) minimalista de un robot
            st.markdown(
                """
                <div style="display: flex; justify-content: center; align-items: center; margin-bottom: 0.5rem;">
                    <svg width="72" height="72" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg">
                        <line x1="12" y1="2" x2="12" y2="6"></line>
                        <circle cx="12" cy="2" r="1.2" fill="#2563EB"></circle>
                        <rect x="3" y="6" width="18" height="14" rx="3"></rect>
                        <circle cx="8.5" cy="12" r="1.5" fill="#2563EB"></circle>
                        <circle cx="15.5" cy="12" r="1.5" fill="#2563EB"></circle>
                        <line x1="9" y1="16" x2="15" y2="16"></line>
                        <line x1="1" y1="13" x2="3" y2="13"></line>
                        <line x1="21" y1="13" x2="23" y2="13"></line>
                    </svg>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.title("Agencia de Kits de Robótica")
            st.subheader("Acceso exclusivo para empleados - Agencia y Kits")

            username_input = st.text_input("Nombre de usuario", key="login_username")

            password_type = "default" if st.session_state["show_password"] else "password"
            password_input = st.text_input("Contraseña", type=password_type, key="login_password")

            # Botón explícito para alternar mostrar u ocultar la contraseña
            toggle_label = "🙈 Ocultar contraseña" if st.session_state["show_password"] else "👁️ Mostrar contraseña"
            if st.button(toggle_label, key="toggle_password_btn"):
                st.session_state["show_password"] = not st.session_state["show_password"]
                trigger_rerun()

            st.write("")  # Separador visual
            if st.button("Iniciar sesión", type="primary", use_container_width=True, key="btn_login"):
                cleaned_user = username_input.strip()
                if cleaned_user.lower() in USERS and USERS[cleaned_user.lower()] == password_input:
                    st.session_state["authenticated"] = True
                    st.session_state["username"] = cleaned_user.capitalize()
                    st.session_state["show_password"] = False
                    trigger_rerun()
                else:
                    st.error("❌ Nombre de usuario o contraseña incorrectos. Por favor, verifique sus datos.")

    # Detiene la ejecución aquí para no mostrar tableros ni registros si no hay autenticación
    st.stop()


# --- BARRA LATERAL (CERRAR SESIÓN) ---
active_user = st.session_state.get("username", "Empleado")
with st.sidebar:
    st.caption(f"👤 Sesión activa: **{active_user}**")
    st.write(f"Bienvenido, **{active_user}**")
    if st.button("🚪 Cerrar sesión", key="logout_btn"):
        st.session_state["authenticated"] = False
        st.session_state["show_password"] = False
        st.session_state.pop("username", None)
        st.session_state.pop("login_password", None)
        trigger_rerun()
    st.markdown("---")


# --- CONEXIÓN Y CARGA DE DATOS (SOLO ACCESIBLE CON SESIÓN INICIADA) ---
@st.cache_resource
def init_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        database=os.environ.get("POSTGRES_DB"),
        user=os.environ.get("POSTGRES_USER"),
        password=os.environ.get("POSTGRES_PASSWORD"),
        port=os.environ.get("DB_PORT", "5432"),
    )


conn = init_connection()


@st.cache_data
def load_query(query):
    return pd.read_sql(query, conn)


df_colegios = load_query(
    'SELECT "id_colegio", "nombre" FROM "Colegio" ORDER BY "nombre";'
)
df_kits = load_query('SELECT "id_kit", "nombre" FROM "kit" ORDER BY "nombre";')
df_ejes = load_query(
    'SELECT "id_eje", "nombre" FROM "Eje_nombre" ORDER BY "nombre";'
)

st.title("🤖 Centro de Control y Gestión de Kits - Jujuy")
st.success(f"Bienvenido, {active_user}")

tab_registro, tab_dashboard = st.tabs(
    ["📝 Registrar Nueva Entrega", "📊 Dashboard Analítico Avanzado"]
)

# --- PESTAÑA 1: REGISTRO ---
with tab_registro:
    st.header("Registrar Nueva Entrega")
    with st.form("form_nueva_entrega"):
        colegio_sel = st.selectbox("Colegio Target", df_colegios["nombre"])
        kit_sel = st.selectbox("Kit de Robótica", df_kits["nombre"])
        eje_sel = st.selectbox("Eje Técnico", df_ejes["nombre"])
        estado_sel = st.selectbox(
            "Estado Inicial", ["ACTIVO", "PENDIENTE", "BAJA"]
        )

        if st.form_submit_button("Registrar Entrega"):
            id_c = df_colegios.loc[
                df_colegios["nombre"] == colegio_sel, "id_colegio"
            ].values[0]
            id_k = df_kits.loc[df_kits["nombre"] == kit_sel, "id_kit"].values[0]
            id_e = df_ejes.loc[df_ejes["nombre"] == eje_sel, "id_eje"].values[0]

            cursor = conn.cursor()
            try:
                cursor.execute(
                    'INSERT INTO "entrega" ("id_colegio", "id_kit", "id_eje", "estado")'
                    " VALUES (%s, %s, %s, %s)",
                    (int(id_c), int(id_k), int(id_e), estado_sel),
                )
                conn.commit()
                st.success(f"✅ Entrega registrada para: {colegio_sel}")
                st.cache_data.clear()
            except Exception as err:
                conn.rollback()
                st.error(f"❌ Error al guardar: {err}")
            finally:
                cursor.close()

# --- PESTAÑA 2: DASHBOARD AVANZADO ---
with tab_dashboard:
    st.header("Análisis de Impacto y Cobertura Territorial")

    # Consulta Maestra
    query_master = """
        SELECT 
            e.id_entrega,
            e.estado,
            k.nombre AS kit_nombre,
            c.nombre AS colegio_nombre,
            c.nivel_educativo,
            c.ambito,
            d.nombre AS departamento
        FROM "entrega" e
        JOIN "Colegio" c ON e.id_colegio = c.id_colegio
        JOIN "kit" k ON e.id_kit = k.id_kit
        JOIN "Localidad" l ON c.id_localidad = l.id_localidad
        JOIN "Departamento" d ON l.id_departamento = d.id_departamento;
    """
    df_data = load_query(query_master)

    if not df_data.empty:
        # 1. FILTROS DINÁMICOS
        st.subheader("🔍 Filtros de Exploración")
        col_f1, col_f2 = st.columns(2)

        with col_f1:
            niveles = st.multiselect(
                "Nivel Educativo",
                options=df_data["nivel_educativo"].dropna().unique(),
            )
        with col_f2:
            ambitos = st.multiselect(
                "Ámbito Escolar", options=df_data["ambito"].dropna().unique()
            )

        # Aplicar filtros
        df_filtered = df_data.copy()
        if niveles:
            df_filtered = df_filtered[df_filtered["nivel_educativo"].isin(niveles)]
        if ambitos:
            df_filtered = df_filtered[df_filtered["ambito"].isin(ambitos)]

        # 2. MÉTRICAS KPI
        st.markdown("---")
        kpi1, kpi2, kpi3 = st.columns(3)

        total_entregas = len(df_filtered)
        activos_pct = (
            (len(df_filtered[df_filtered["estado"] == "ACTIVO"]) / total_entregas)
            * 100
            if total_entregas > 0
            else 0
        )
        escolas_unicas = df_filtered["colegio_nombre"].nunique()

        kpi1.metric("Total Kits Entregados", total_entregas)
        kpi2.metric("Tasa de Operatividad", f"{activos_pct:.1f}%")
        kpi3.metric("Escuelas Impactadas", escolas_unicas)

        # 3. VISUALIZACIONES PARALELAS
        st.markdown("---")
        col_chart1, col_chart2 = st.columns(2)

        with col_chart1:
            df_dep = (
                df_filtered.groupby(["departamento", "estado"])
                .size()
                .reset_dropna()
                if hasattr(df_filtered, "reset_dropna")
                else df_filtered.groupby(["departamento", "estado"])
                .size()
                .reset_index(name="cantidad")
            )
            fig_bar = px.bar(
                df_dep,
                x="departamento",
                y="cantidad",
                color="estado",
                title="Entregas por Departamento y Estado",
                color_discrete_map={
                    "ACTIVO": "#28a745",
                    "PENDIENTE": "#ffc107",
                    "BAJA": "#dc3545",
                },
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        with col_chart2:
            df_kit_count = (
                df_filtered.groupby("kit_nombre")
                .size()
                .reset_index(name="cantidad")
            )
            fig_donut = px.pie(
                df_kit_count,
                names="kit_nombre",
                values="cantidad",
                title="Distribución por Tipo de Kit",
                hole=0.4,
            )
            st.plotly_chart(fig_donut, use_container_width=True)

    else:
        st.info("No hay registros en la base de datos para analizar.")
