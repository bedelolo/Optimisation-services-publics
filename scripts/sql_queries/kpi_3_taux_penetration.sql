-- KPI 3: Taux de Pénétration (Demandes pour 1000 habitants)
-- Objectif: Mesurer l'accès au service par commune
SELECT 
    D.commune,
    COUNT(D.demande_id) as volume_demandes,
    S.population,
    (COUNT(D.demande_id) / CAST(S.population AS FLOAT)) * 1000 as demandes_pour_1000_hab
FROM 
    demandes_service_public D
JOIN 
    donnees_socioeconomiques S ON D.commune = S.commune
GROUP BY 
    D.commune, S.population
ORDER BY 
    demandes_pour_1000_habASC;
