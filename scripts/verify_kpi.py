"""
Script de vérification des calculs KPI
Teste chaque fonction avec des données de test pour valider la logique
"""

import pandas as pd
import sys
import os

# Add scripts to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from kpi_calculations import (
    calculate_processing_time,
    calculate_center_utilization,
    calculate_penetration_rate,
    calculate_regional_distribution,
    calculate_rejection_rate,
    calculate_agent_productivity
)
from utils import load_data

print("=" * 80)
print("VÉRIFICATION DES CALCULS KPI")
print("=" * 80)

# Charger les données réelles
processed_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
df_demandes = load_data(os.path.join(processed_dir, 'demandes_service_public.csv'))
df_logs = load_data(os.path.join(processed_dir, 'logs_activite.csv'))
df_centres = load_data(os.path.join(processed_dir, 'centres_service.csv'))
df_socio = load_data(os.path.join(processed_dir, 'donnees_socioeconomiques.csv'))

print("\n1. VÉRIFICATION - Délai Moyen de Traitement")
print("-" * 80)
kpi1 = calculate_processing_time(df_demandes)
print(f"Résultat KPI: {kpi1}")
# Vérification manuelle
manual_avg = df_demandes['delai_traitement_jours'].mean()
print(f"Vérification manuelle: {manual_avg:.2f} jours")
print(f"✓ CORRECT" if abs(kpi1['valeur_jours'].iloc[0] - manual_avg) < 0.01 else "✗ ERREUR")

print("\n2. VÉRIFICATION - Taux d'Utilisation des Centres")
print("-" * 80)
kpi2 = calculate_center_utilization(df_logs, df_centres)
print(f"Top 3 centres:\n{kpi2.head(3)}")
# Vérification manuelle pour un centre
sample_centre = kpi2.iloc[0]['centre_id']
merged = pd.merge(df_logs, df_centres[['centre_id', 'personnel_capacite_jour']], on='centre_id')
sample_data = merged[merged['centre_id'] == sample_centre]
manual_util = ((sample_data['nombre_traite'] / sample_data['personnel_capacite_jour']) * 100).mean()
kpi_util = kpi2[kpi2['centre_id'] == sample_centre]['taux_utilisation'].iloc[0]
print(f"Vérification manuelle pour {sample_centre}: {manual_util:.2f}%")
print(f"Résultat KPI: {kpi_util:.2f}%")
print(f"✓ CORRECT" if abs(kpi_util - manual_util) < 0.01 else "✗ ERREUR")

print("\n3. VÉRIFICATION - Taux de Pénétration")
print("-" * 80)
kpi3 = calculate_penetration_rate(df_demandes, df_socio)
print(f"Top 3 communes:\n{kpi3.head(3)[['commune', 'nb_demandes', 'population', 'taux_penetration_1000']]}")
# Vérification manuelle
sample_commune = kpi3.iloc[0]['commune']
nb_dem = df_demandes[df_demandes['commune'] == sample_commune].shape[0]
pop = df_socio[df_socio['commune'] == sample_commune]['population'].iloc[0]
manual_pen = (nb_dem / pop) * 1000
kpi_pen = kpi3[kpi3['commune'] == sample_commune]['taux_penetration_1000'].iloc[0]
print(f"Vérification manuelle pour {sample_commune}: {manual_pen:.2f} pour 1000 hab")
print(f"Résultat KPI: {kpi_pen:.2f}")
print(f"✓ CORRECT" if abs(kpi_pen - manual_pen) < 0.01 else "✗ ERREUR")

print("\n4. VÉRIFICATION - Répartition Régionale")
print("-" * 80)
kpi4 = calculate_regional_distribution(df_demandes)
print(f"Répartition:\n{kpi4}")
# Vérification manuelle
manual_dist = df_demandes['region'].value_counts().reset_index()
manual_dist.columns = ['region', 'nb_demandes']
print(f"Vérification manuelle:\n{manual_dist}")
print(f"✓ CORRECT" if kpi4.equals(manual_dist.sort_values('nb_demandes', ascending=False).reset_index(drop=True)) else "✗ ERREUR")

print("\n5. VÉRIFICATION - Taux de Rejet")
print("-" * 80)
kpi5 = calculate_rejection_rate(df_demandes)
print(f"Résultat KPI: {kpi5}")
# Vérification manuelle
total = len(df_demandes)
rejets = df_demandes[df_demandes['statut_demande'] == 'Rejetée'].shape[0]
manual_reject = (rejets / total) * 100
print(f"Vérification manuelle: {rejets} rejets / {total} total = {manual_reject:.2f}%")
print(f"✓ CORRECT" if abs(kpi5['valeur_pourcent'].iloc[0] - manual_reject) < 0.01 else "✗ ERREUR")

print("\n6. VÉRIFICATION - Productivité Agent")
print("-" * 80)
kpi6 = calculate_agent_productivity(df_logs)
print(f"Résultat KPI: {kpi6}")
# Vérification manuelle
df_logs_copy = df_logs.copy()
df_logs_copy['prod'] = df_logs_copy['nombre_traite'] / df_logs_copy['personnel_present']
manual_prod = df_logs_copy['prod'].mean()
print(f"Vérification manuelle: {manual_prod:.2f} dossiers/agent/jour")
print(f"✓ CORRECT" if abs(kpi6['dossiers_par_agent_par_jour'].iloc[0] - manual_prod) < 0.01 else "✗ ERREUR")

print("\n" + "=" * 80)
print("VÉRIFICATION TERMINÉE")
print("=" * 80)
