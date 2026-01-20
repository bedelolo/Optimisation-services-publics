import pandas as pd
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import load_data

def check_communes():
    # Load data
    df_demandes = load_data('data/processed/demandes_service_public.csv')
    df_socio = load_data('data/processed/donnees_socioeconomiques.csv')

    # Calculate Volume per Commune
    vol_commune = df_demandes.groupby('commune').size().reset_index(name='nb_demandes')

    # Merge with Population Data
    # Inner join to only keep communes that have demand data AND socio-economic data
    df_kpi = pd.merge(vol_commune, df_socio[['commune', 'population', 'region']], on='commune', how='inner')

    # Calculate Penetration Rate (per 1000 inhabitants)
    df_kpi['taux_penetration_1000'] = (df_kpi['nb_demandes'] / df_kpi['population']) * 1000

    # Sort by Penetration Rate Ascending (Worst served first)
    worst_served = df_kpi.sort_values('taux_penetration_1000').head(10)

    with open('commune_check_results.txt', 'w', encoding='utf-8') as f:
        f.write("--- TOP 10 COMMUNES SOUS-DESSERVIES (Taux le plus faible) ---\n")
        f.write(worst_served[['commune', 'region', 'population', 'nb_demandes', 'taux_penetration_1000']].to_string(index=False))
        f.write("\n")
    
    print("Results written to commune_check_results.txt")

if __name__ == "__main__":
    check_communes()
