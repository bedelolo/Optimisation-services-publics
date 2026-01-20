import pandas as pd
import os

def load_data(path):
    """
    Charge un fichier CSV en DataFrame Pandas.
    Args:
        path (str): Le chemin vers le fichier CSV.
    Returns:
        pd.DataFrame: Le DataFrame chargé ou None si une erreur survient.
    """
    try:
        if not os.path.exists(path):
            print(f"Erreur: Le fichier {path} n'existe pas.")
            return None
        df = pd.read_csv(path)
        print(f"Données chargées depuis {path} : {df.shape}")
        return df
    except Exception as e:
        print(f"Erreur lors du chargement de {path} : {e}")
        return None

def save_data(df, path):
    """
    Sauvegarde un DataFrame Pandas en fichier CSV.
    Args:
        df (pd.DataFrame): Le DataFrame à sauvegarder.
        path (str): Le chemin de destination.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        df.to_csv(path, index=False)
        print(f"Données sauvegardées dans {path}")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde dans {path} : {e}")
