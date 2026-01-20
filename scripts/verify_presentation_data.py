import pandas as pd
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import load_data
from scripts.kpi_calculations import (
    calculate_processing_time,
    calculate_rejection_rate,
    calculate_agent_productivity,
    calculate_center_utilization
)

# Force utf-8 for windows console output redirection
sys.stdout.reconfigure(encoding='utf-8')

def verify_data():
    print("--- VÉRIFICATION DES DONNÉES DE PRÉSENTATION ---\n")
    
    # Load data
    df_demandes = load_data('data/processed/demandes_service_public.csv')
    df_logs = load_data('data/processed/logs_activite.csv')
    df_centres = load_data('data/processed/centres_service.csv')
    df_socio = load_data('data/processed/donnees_socioeconomiques.csv')

    # 1. CONTEXTE
    print(f"1. VOLUME GLOBAL: {len(df_demandes)} demandes")
    print(f"2. NOMBRE DE CENTRES: {df_centres['centre_id'].nunique()} centres")
    print(f"3. NOMBRE DE RÉGIONS: {df_demandes['region'].nunique()} régions ({list(df_demandes['region'].unique())})")
    
    # 2. KPI OPÉRATIONNELS
    # Délai Moyen
    # Note: calculate_processing_time returns a dataframe with one row
    kpi_delay = calculate_processing_time(df_demandes)
    mean_delay = kpi_delay['valeur_jours'].iloc[0]
    print(f"4. DÉLAI MOYEN: {mean_delay:.1f} jours")
    
    # Taux de Rejet
    kpi_rejection = calculate_rejection_rate(df_demandes)
    rejection_rate = kpi_rejection['valeur_pourcent'].iloc[0]
    nb_rejets = df_demandes[df_demandes['statut_demande'] == 'Rejetée'].shape[0]
    print(f"5. TAUX DE REJET: {rejection_rate:.1f}% ({nb_rejets} demandes rejetées)")

    # Productivité (Moyenne globale sur les logs)
    # calculate_agent_productivity returns a grouped dataframe by center normally, 
    # but let's check the function signature or implementation.
    # Looking at likely implementation in app.py logic:
    # kpi_prod = calculate_agent_productivity(center_logs) -> returns DF with 'dossiers_par_agent_par_jour'
    # We will apply it to all logs
    try:
        # Simplified manual calc to be sure: Total Treated / Sum of Agents Present per day
        # Or average of daily productivity? Let's stick to simple understandable metric
        # Daily Productivity per agent = Treated / Agents
        df_logs['prod_journaliere'] = df_logs['nombre_traite'] / df_logs['personnel_present']
        avg_prod = df_logs['prod_journaliere'].mean()
        print(f"6. PRODUCTIVITÉ MOYENNE: {avg_prod:.1f} dossiers/agent/jour")
    except Exception as e:
        print(f"6. PRODUCTIVITÉ: Erreur calcul ({e})")

    # 3. UTILISATION DES CENTRES
    # We need to link logs with capacity.
    # df_logs has centre_id, df_centres has centre_id & personnel_capacite_jour
    df_merged = pd.merge(df_logs, df_centres, on='centre_id')
    # Utilization = Treated / Capacity * 100
    df_merged['utilization'] = (df_merged['nombre_traite'] / df_merged['personnel_capacite_jour']) * 100
    
    max_util = df_merged['utilization'].max()
    avg_util = df_merged['utilization'].mean()
    print(f"7. UTILISATION: Max {max_util:.1f}%, Moyenne {avg_util:.1f}%")
    
    # Top 3 Overloaded Centers (by average utilization)
    center_util = df_merged.groupby('nom_centre')['utilization'].mean().sort_values(ascending=False).head(3)
    print("\n   TOP 3 CENTRES SURCHARGÉS (Moyenne):")
    for name, util in center_util.items():
        print(f"   - {name}: {util:.1f}%")

    # 4. RÉPARTITION RÉGIONALE
    print("\n8. RÉPARTITION RÉGIONALE (Volume):")
    reg_counts = df_demandes['region'].value_counts()
    print(reg_counts.to_string())
    print(f"   Range: {reg_counts.min()} - {reg_counts.max()}")

    # 5. TERRITOIRE (Déjà vérifié mais on rappele)
    # Taux Pénétration
    vol_commune = df_demandes.groupby('commune').size().reset_index(name='nb_demandes')
    df_pen = pd.merge(vol_commune, df_socio, on='commune')
    df_pen['taux'] = (df_pen['nb_demandes'] / df_pen['population']) * 1000
    
    min_pen = df_pen['taux'].min()
    max_pen = df_pen['taux'].max()
    print(f"\n9. TAUX PÉNÉTRATION: Min {min_pen:.3f} ‰ - Max {max_pen:.3f} ‰")
    print("   Zones les moins desservies (Top 3):")
    print(df_pen.sort_values('taux').head(3)[['commune', 'taux']].to_string(index=False))

if __name__ == "__main__":
    verify_data()
