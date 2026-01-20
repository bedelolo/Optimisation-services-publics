-- KPI 6: Productivité Agent (Dossiers/Agent/Jour)
-- Objectif: Evaluer l'efficience moyenne
SELECT 
    AVG(nombre_traite / NULLIF(personnel_present, 0)) as productivite_moyenne
FROM 
    logs_activite;
