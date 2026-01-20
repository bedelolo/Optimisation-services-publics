import pandas as pd
import os
import sys

# Add the current directory to sys.path to ensure we can import utils if run directly
# Assumes script is run from project root or scripts folder
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from scripts.utils import load_data, save_data

RAW_DATA_DIR = os.path.join(parent_dir, "data", "raw")
PROCESSED_DATA_DIR = os.path.join(parent_dir, "data", "processed")

def clean_logs_activite(df):
    """
    Nettoie le dataset logs_activite.
    Règles:
    - Remplacer NaN dans 'type_document' par 'Non Applicable' (cas Maintenance)
    - Remplacer NaN dans 'raison_rejet' par 'Aucun Rejet'
    - Conversion des dates
    """
    if df is None: return None
    print("Nettoyage logs_activite...")
    
    # Gestion des valeurs manquantes
    # Justification: Les opérations de maintenance n'ont pas de type de document.
    df['type_document'] = df['type_document'].fillna('Non Applicable')
    
    # Justification: Si pas de rejet, la raison est vide.
    df['raison_rejet'] = df['raison_rejet'].fillna('Aucun Rejet')
    
    # Dates
    if 'date_operation' in df.columns:
        df['date_operation'] = pd.to_datetime(df['date_operation'], errors='coerce')
        
    return df

def clean_demandes(df):
    """
    Nettoie le dataset demandes_service_public.
    Règles:
    - Conversion date_demande
    """
    if df is None: return None
    print("Nettoyage demandes_service_public...")
    
    if 'date_demande' in df.columns:
        df['date_demande'] = pd.to_datetime(df['date_demande'], errors='coerce')
        
    return df

def clean_centres(df):
    """
    Nettoie le dataset centres_service.
    Règles:
    - Conversion date_ouverture
    """
    if df is None: return None
    print("Nettoyage centres_service...")
    
    if 'date_ouverture' in df.columns:
        df['date_ouverture'] = pd.to_datetime(df['date_ouverture'], errors='coerce')
        
    return df

def clean_data():
    """
    Fonction principale executant le pipeline de nettoyage.
    """
    # 1. Chargement
    df_logs = load_data(os.path.join(RAW_DATA_DIR, "logs_activite.csv"))
    df_demandes = load_data(os.path.join(RAW_DATA_DIR, "demandes_service_public.csv"))
    df_centres = load_data(os.path.join(RAW_DATA_DIR, "centres_service.csv"))
    
    # Chargement direct des autres fichiers qui nécessitent peu de nettoyage mais doivent être déplacés/validés
    other_files = [
        "details_communes.csv",
        "developpement.csv",
        "documents_administratifs_ext.csv", 
        "donnees_socioeconomiques.csv",
        "reseau_routier_togo_ext.csv"
    ]
    
    # 2. Nettoyage spécifique
    df_logs_clean = clean_logs_activite(df_logs)
    df_demandes_clean = clean_demandes(df_demandes)
    df_centres_clean = clean_centres(df_centres)
    
    # 3. Sauvegarde
    if df_logs_clean is not None:
        save_data(df_logs_clean, os.path.join(PROCESSED_DATA_DIR, "logs_activite.csv"))
        
    if df_demandes_clean is not None:
        save_data(df_demandes_clean, os.path.join(PROCESSED_DATA_DIR, "demandes_service_public.csv"))
        
    if df_centres_clean is not None:
        save_data(df_centres_clean, os.path.join(PROCESSED_DATA_DIR, "centres_service.csv"))

    # Sauvegarde des autres fichiers (copie simple après chargement pour validation format)
    for file in other_files:
        df = load_data(os.path.join(RAW_DATA_DIR, file))
        if df is not None:
            save_data(df, os.path.join(PROCESSED_DATA_DIR, file))

if __name__ == "__main__":
    clean_data()
