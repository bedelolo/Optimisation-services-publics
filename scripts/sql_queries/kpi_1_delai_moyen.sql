-- KPI 1: Délai Moyen de Traitement (Jours)
-- Objectif: Mesurer la rapidité du service
SELECT 
    AVG(delai_traitement_jours) as delai_moyen_global
FROM 
    demandes_service_public;
