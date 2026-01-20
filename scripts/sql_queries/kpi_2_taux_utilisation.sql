-- KPI 2: Taux d'Utilisation des Centres (%)
-- Objectif: Mesurer l'occupation par rapport à la capacité théorique
-- Nécessite une jointure entre les logs d'activité et la table des centres
SELECT 
    L.centre_id,
    C.nom_centre,
    AVG( (L.nombre_traite / CAST(C.personnel_capacite_jour AS FLOAT)) * 100 ) as taux_utilisation_moyen
FROM 
    logs_activite L
JOIN 
    centres_service C ON L.centre_id = C.centre_id
GROUP BY 
    L.centre_id, C.nom_centre
ORDER BY 
    taux_utilisation_moyen DESC;
