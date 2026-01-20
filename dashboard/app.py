import streamlit as st
import pandas as pd
import sys
import os
import altair as alt

# Add project root to sys.path to import scripts
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from scripts.utils import load_data
from scripts.kpi_calculations import (
    calculate_processing_time,
    calculate_center_utilization,
    calculate_penetration_rate,
    calculate_regional_distribution,
    calculate_rejection_rate,
    calculate_agent_productivity
)

# --- Configuration Page ---
st.set_page_config(
    page_title="Pilotage Services Publics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for "Pro" Design ---
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background-color: #f8f9fa;
    }
    
    /* Metrics Cards */
    [data-testid="stMetric"] {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        text-align: center;
    }
    [data-testid="stMetricLabel"] {
        font-size: 14px;
        color: #6c757d;
        font-weight: 500;
    }
    [data-testid="stMetricValue"] {
        font-size: 24px;
        color: #1a1a1a;
        font-weight: 700;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #2c3e50;
        font-family: 'Segoe UI', sans-serif;
    }
    h1 {
        font-weight: 800;
        margin-bottom: 20px;
        border-bottom: 2px solid #3498db;
        padding-bottom: 10px;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        border-radius: 4px;
        padding: 10px 20px;
        border: 1px solid #e0e0e0;
    }
    .stTabs [aria-selected="true"] {
        background-color: #3498db !important;
        color: #ffffff !important;
    }

    /* DataFrame */
    [data-testid="stDataFrame"] {
        border: 1px solid #e0e0e0;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# --- Helper Function for KPI Cards ---
def kpi_card(title, value, delta=None, color="normal"):
    st.metric(label=title, value=value, delta=delta)

# --- Data Loading ---
@st.cache_data
def load_all_data():
    processed_dir = os.path.join(parent_dir, "data", "processed")
    df_demandes = load_data(os.path.join(processed_dir, "demandes_service_public.csv"))
    df_logs = load_data(os.path.join(processed_dir, "logs_activite.csv"))
    df_centres = load_data(os.path.join(processed_dir, "centres_service.csv"))
    df_socio = load_data(os.path.join(processed_dir, "donnees_socioeconomiques.csv"))
    
    # Ensure dates are datetime
    if df_demandes is not None:
        df_demandes['date_demande'] = pd.to_datetime(df_demandes['date_demande'])
        # Fix column name mapped earlier if needed, already loaded as is
    if df_logs is not None:
        df_logs['date_operation'] = pd.to_datetime(df_logs['date_operation'])
        
    return df_demandes, df_logs, df_centres, df_socio

df_demandes, df_logs, df_centres, df_socio = load_all_data()

if df_demandes is None:
    st.error("❌ Données introuvables. Vérifiez le dossier data/processed.")
    st.stop()

# --- Sidebar Filters ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2206/2206368.png", width=80) 
st.sidebar.title("Pilotage SP")
st.sidebar.markdown("---")

# Date Filter
min_date = df_demandes['date_demande'].min()
max_date = df_demandes['date_demande'].max()
start_date, end_date = st.sidebar.date_input(
    "📅 Période d'analyse",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# Region Filter
regions_list = ["Toutes"] + sorted(list(df_demandes['region'].dropna().unique()))
selected_region = st.sidebar.selectbox("🌍 Région", regions_list)

# Commune Filter (dynamically updated based on region selection)
if selected_region != "Toutes":
    communes_in_region = df_demandes[df_demandes['region'] == selected_region]['commune'].dropna().unique()
    communes_list = ["Toutes"] + sorted(list(communes_in_region))
else:
    communes_list = ["Toutes"] + sorted(list(df_demandes['commune'].dropna().unique()))
selected_commune = st.sidebar.selectbox("🏘️ Commune", communes_list)

# Document Type Filter
st.sidebar.markdown("---")
st.sidebar.subheader("📄 Typologie")
doc_types_list = ["Tous"] + sorted(list(df_demandes['type_document'].dropna().unique()))
selected_doc_type = st.sidebar.selectbox("Type de Document", doc_types_list)

# Info Box
st.sidebar.markdown("---")
st.sidebar.info(
    """
    **Réalisé par :**
    \nBedel OLOUKPONA
    """
)

# Apply Filters
df_filtered_demandes = df_filtered_demandes_raw = df_demandes.copy()
if start_date and end_date:
    df_filtered_demandes = df_filtered_demandes[(df_filtered_demandes['date_demande'].dt.date >= start_date) & 
                                                (df_filtered_demandes['date_demande'].dt.date <= end_date)]

if selected_region != "Toutes":
    df_filtered_demandes = df_filtered_demandes[df_filtered_demandes['region'] == selected_region]

if selected_commune != "Toutes":
    df_filtered_demandes = df_filtered_demandes[df_filtered_demandes['commune'] == selected_commune]

if selected_doc_type != "Tous":
    df_filtered_demandes = df_filtered_demandes[df_filtered_demandes['type_document'] == selected_doc_type]

# --- Main Layout ---
st.title("🚀 Tableau de Bord Décisionnel")
st.markdown("Vue d'ensemble de la performance des services publics.")

# --- Tabs ---
tab1, tab2, tab3 = st.tabs(["📈 Synthèse Stratégique", "🏭 Vue Opérationnelle", "🗺️ Analyse Territoriale"])

with tab1:
    st.markdown("### Indicateurs Clés de Performance")
    
    # KPI Row
    col1, col2, col3, col4 = st.columns(4)
    
    # KPIs Calculation
    volume = len(df_filtered_demandes)
    
    kpi_delay = calculate_processing_time(df_filtered_demandes)
    mean_delay = kpi_delay['valeur_jours'].iloc[0] if kpi_delay is not None else 0
    
    kpi_rejection = calculate_rejection_rate(df_filtered_demandes)
    rejection_rate = kpi_rejection['valeur_pourcent'].iloc[0] if kpi_rejection is not None else 0
    
    # Delta calculations (vs global average example)
    global_delay = calculate_processing_time(df_demandes)['valeur_jours'].iloc[0]
    delay_delta = mean_delay - global_delay

    # Dynamic Satisfaction Estimation
    # Simple logic: Base 5 - penalty for high delay (>7 days) - penalty for high rejection (>10%)
    satisfaction_score = 5.0
    if mean_delay > 7:
        satisfaction_score -= (mean_delay - 7) * 0.1
    if rejection_rate > 10:
        satisfaction_score -= (rejection_rate - 10) * 0.05
    satisfaction_score = max(1.0, min(5.0, satisfaction_score))

    with col1:
        st.metric("Total Demandes", f"{volume:,}".replace(",", " "), delta="Volume")
    with col2:
        st.metric("Délai Moyen", f"{mean_delay:.1f} j", delta=f"{delay_delta:.1f} j vs global", delta_color="inverse")
    with col3:
        st.metric("Taux de Rejet", f"{rejection_rate:.1f}%", delta="-1.2%")
    with col4:
        st.metric("Satisfaction Estimée", f"{satisfaction_score:.1f}/5", delta=None)

    st.markdown("---")

    # High-level Charts
    col_chart1, col_chart2 = st.columns([2, 1])
    
    with col_chart1:
        st.subheader("Dynamique Temporelle")
        daily_counts = df_filtered_demandes.set_index('date_demande').resample('D').size().reset_index(name='Demandes')
        
        # Altair Chart
        chart_line = alt.Chart(daily_counts).mark_area(
            line={'color':'#3498db'},
            color=alt.Gradient(
                gradient='linear',
                stops=[alt.GradientStop(color='#3498db', offset=0),
                       alt.GradientStop(color='white', offset=1)],
                x1=1, x2=1, y1=1, y2=0
            )
        ).encode(
            x=alt.X('date_demande', title='Date'),
            y=alt.Y('Demandes', title='Nb Demandes'),
            tooltip=['date_demande', 'Demandes']
        ).properties(height=300)
        st.altair_chart(chart_line, use_container_width=True)

    with col_chart2:
        st.subheader("Typologie")
        type_counts = df_filtered_demandes['type_document'].value_counts().reset_index()
        type_counts.columns = ['Type', 'Volume']
        
        chart_donut = alt.Chart(type_counts).mark_arc(innerRadius=50).encode(
            theta=alt.Theta(field="Volume", type="quantitative"),
            color=alt.Color(field="Type", type="nominal", legend=None), # legend=None for cleaner look
            tooltip=['Type', 'Volume'],
            order=alt.Order("Volume", sort="descending")
        ).properties(height=300)
        st.altair_chart(chart_donut, use_container_width=True)
        # Add legend below manually or let Altair handle it if preferred, removing legend=None above

with tab2:
    st.markdown("### Performance des Centres")
    
    col_filter, col_metrics = st.columns([1, 3])
    
    with col_filter:
        centers_list = sorted(df_centres['nom_centre'].unique()) if df_centres is not None else []
        selected_center_name = st.selectbox("Seletionner un Centre", centers_list)
        
        center_info = df_centres[df_centres['nom_centre'] == selected_center_name].iloc[0]
        st.info(
            f"""
            **ID:** {center_info['centre_id']}
            \n**Capacité:** {center_info['personnel_capacite_jour']} /jour
            \n**Région:** {center_info['region']}
            """
        )

    with col_metrics:
        if selected_center_name and df_centres is not None:
            center_id = center_info['centre_id']
            center_logs = df_logs[df_logs['centre_id'] == center_id] if df_logs is not None else pd.DataFrame()
            
            if not center_logs.empty and start_date:
                center_logs = center_logs[(center_logs['date_operation'].dt.date >= start_date) & 
                                          (center_logs['date_operation'].dt.date <= end_date)]

            if not center_logs.empty:
                c1, c2, c3 = st.columns(3)
                
                kpi_prod = calculate_agent_productivity(center_logs)
                prod = kpi_prod['dossiers_par_agent_par_jour'].iloc[0]
                
                total_treated = center_logs['nombre_traite'].sum()
                utilization = (total_treated / (center_info['personnel_capacite_jour'] * center_logs['date_operation'].nunique())) * 100
                
                c1.metric("Productivité", f"{prod:.1f}", "Dossiers/pl")
                c2.metric("Utilisation", f"{utilization:.1f}%")
                c3.metric("Effectif Moyen", f"{center_logs['personnel_present'].mean():.1f}")
                
                st.markdown("#### Activité Mensuelle")
                # Group by Month
                center_logs['mois_annee'] = center_logs['date_operation'].dt.to_period('M').dt.to_timestamp()
                monthly_activity = center_logs.groupby('mois_annee')['nombre_traite'].sum().reset_index()
                
                # French Labels
                months_fr = {1: 'Janv', 2: 'Févr', 3: 'Mars', 4: 'Avril', 5: 'Mai', 6: 'Juin', 
                             7: 'Juil', 8: 'Août', 9: 'Sept', 10: 'Oct', 11: 'Nov', 12: 'Déc'}
                monthly_activity['Mois'] = monthly_activity['mois_annee'].apply(lambda x: f"{months_fr[x.month]} {x.year}")
                
                chart_bar = alt.Chart(monthly_activity).mark_bar(color='#2ecc71').encode(
                    x=alt.X('Mois', sort=alt.EncodingSortField('mois_annee', order='ascending'), title='Mois'),
                    y=alt.Y('nombre_traite', title='Dossiers Traités'),
                    tooltip=['Mois', 'nombre_traite']
                ).properties(height=250)
                st.altair_chart(chart_bar, use_container_width=True)
                
            else:
                st.warning("Pas de données sur la période sélectionnée pour ce centre.")

with tab3:
    st.markdown("### Couverture Territoriale")
    
    if df_socio is not None:
        kpi_pen = calculate_penetration_rate(df_filtered_demandes, df_socio)
        reg_dist = calculate_regional_distribution(df_filtered_demandes)
        
        c_map, c_list = st.columns([3, 2])
        
        with c_map:
            st.subheader("Répartition Régionale")
            if reg_dist is not None:
                chart_reg = alt.Chart(reg_dist).mark_bar().encode(
                    x=alt.X('nb_demandes', title='Volume'),
                    y=alt.Y('region', sort='-x', title='Région'),
                    color=alt.Color('region', legend=None),
                    tooltip=['region', 'nb_demandes']
                ).properties(height=400)
                st.altair_chart(chart_reg, use_container_width=True)

        with c_list:
            st.subheader("Zones Sous-Desservies")
            st.caption("Communes avec le plus faible taux de demande / habitant")
            if kpi_pen is not None:
                worst_10 = kpi_pen.sort_values('taux_penetration_1000').head(10)[['commune', 'population', 'taux_penetration_1000']]
                # Styling the dataframe
                st.dataframe(
                    worst_10.style.format({'taux_penetration_1000': '{:.2f}', 'population': '{:,}'})
                    .background_gradient(subset=['taux_penetration_1000'], cmap="Reds_r"),
                    use_container_width=True
                )
    else:
        st.error("Données territoriales manquantes.")
