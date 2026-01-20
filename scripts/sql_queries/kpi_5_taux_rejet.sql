-- KPI 5: Taux de Rejet Global (%)
-- Objectif: Mesurer la qualité des dossiers
SELECT 
    (SUM(CASE WHEN statut_demande = 'Rejetée' THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) as taux_rejet_global
FROM 
    demandes_service_public;
