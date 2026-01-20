-- KPI 4: Répartition Régionale des Demandes
-- Objectif: Identifier la charge par région
SELECT 
    region,
    COUNT(demande_id) as total_demandes,
    (COUNT(demande_id) * 100.0 / (SELECT COUNT(*) FROM demandes_service_public)) as part_regiónale_pourcent
FROM 
    demandes_service_public
GROUP BY 
    region
ORDER BY 
    total_demandes DESC;
