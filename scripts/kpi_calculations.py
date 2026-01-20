import pandas as pd

def calculate_processing_time(df_demandes):
    """
    KPI 1: Délai Moyen de Traitement
    Retourne la moyenne de 'delai_traitement_jours'.
    """
    if df_demandes is None or 'delai_traitement_jours' not in df_demandes.columns:
        return None
    
    mean_delay = df_demandes['delai_traitement_jours'].mean()
    return pd.DataFrame({'kpi': ['Délai Moyen'], 'valeur_jours': [mean_delay]})

def calculate_center_utilization(df_logs, df_centres):
    """
    KPI 2: Taux d'Utilisation des Centres
    Ratio = (Total Traité / (Personnel * Capacite Jour?)) -> Ici on va simplifier.
    On suppose que 'personnel_capacite_jour' est la capacité totale du centre par jour.
    On compare avec 'nombre_traite' dans les logs.
    """
    if df_logs is None or df_centres is None:
        return None
        
    # Merge logs avec infos centres pour avoir la capacité
    df_merged = pd.merge(df_logs, df_centres[['centre_id', 'personnel_capacite_jour']], on='centre_id', how='left')
    
    # Calcul du taux par jour
    df_merged['taux_utilisation'] = (df_merged['nombre_traite'] / df_merged['personnel_capacite_jour']) * 100
    
    # Moyenne globale par centre
    kpi_by_center = df_merged.groupby('centre_id')['taux_utilisation'].mean().reset_index()
    return kpi_by_center.sort_values('taux_utilisation', ascending=False)

def calculate_penetration_rate(df_demandes, df_socio):
    """
    KPI 3: Taux de Pénétration (Demandes / Habitant * 1000)
    Par commune.
    """
    if df_demandes is None or df_socio is None:
        return None
        
    # Volume par commune
    vol_commune = df_demandes.groupby('commune').size().reset_index(name='nb_demandes')
    
    # Merge avec population
    df_kpi = pd.merge(vol_commune, df_socio[['commune', 'population']], on='commune', how='inner')
    
    df_kpi['taux_penetration_1000'] = (df_kpi['nb_demandes'] / df_kpi['population']) * 1000
    return df_kpi.sort_values('taux_penetration_1000', ascending=False)

def calculate_regional_distribution(df_demandes):
    """
    KPI 4: Répartition Régionale
    Volume par région.
    """
    if df_demandes is None:
        return None
    
    return df_demandes['region'].value_counts().reset_index(name='nb_demandes').rename(columns={'index':'region'})

def calculate_rejection_rate(df_demandes):
    """
    KPI 5: Taux de Rejet Global
    """
    if df_demandes is None:
        return None
    
    # On suppose statut 'Rejetée' ou calcul via colonne 'taux_rejet' si existante aggregée?
    # Le fichier a une colonne 'taux_rejet' déjà calculée ou aggregée?
    # Dans l'EDA on a vu 'statut_demande' = Rejetée.
    # On va calculer le % de statut=Rejetée
    
    total = len(df_demandes)
    rejets = df_demandes[df_demandes['statut_demande'] == 'Rejetée'].shape[0]
    rate = (rejets / total) * 100 if total > 0 else 0
    
    return pd.DataFrame({'kpi': ['Taux de Rejet Global'], 'valeur_pourcent': [rate]})

def calculate_agent_productivity(df_logs):
    """
    KPI 6: Productivité par Agent
    Moyenne de (nombre_traite / personnel_present)
    """
    if df_logs is None:
        return None
    
    df_logs['prod_agent'] = df_logs['nombre_traite'] / df_logs['personnel_present']
    mean_prod = df_logs['prod_agent'].mean()
    
    return pd.DataFrame({'kpi': ['Productivité Moyenne Agent'], 'dossiers_par_agent_par_jour': [mean_prod]})
