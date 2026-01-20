# Définition des KPI

Ce document recense les indicateurs clés de performance pour le pilotage des services publics.

| KPI # | Nom du KPI | Catégorie | Objectif Métier | Description / Interprétation | Règle de Calcul | Requête SQL (Fichier) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Délai Moyen de Traitement** | Opérationnel (Délais) | Réduire le temps d'attente citoyen | Moyenne du nombre de jours entre la soumission de la demande et sa clôture. Un délai élevé indique des goulots d'étranglement. | `Moyenne(date_fin - date_demande)` ou `Moyenne(delai_traitement_jours)` | `kpi_1_delai_moyen.sql` |
| **2** | **Taux d'Utilisation des Centres** | Opérationnel (Capacité) | Optimiser les ressources | Rapport entre le nombre de demandes traitées et la capacité théorique des centres. Indique la sous/sur-utilisation. | `(Somme(nombre_traite) / Somme(personnel_capacite_jour)) * 100` (sur une période) | `kpi_2_taux_utilisation.sql` |
| **3** | **Taux de Pénétration** | Accessibilité | Mesurer l'accès au service | Nombre de demandes pour 1000 habitants sur un territoire donné. Indique si le service touche bien la population cible. | `(Nombre Demandes / Population) * 1000` | `kpi_3_taux_penetration.sql` |
| **4** | **Répartition Régionale** | Accessibilité (Couverture) | Identifier les disparités territoriales | Volume de demandes par région ou préfecture. Permet d'allouer les ressources selon la demande géographique. | `Count(demandes) GROUP BY region` | `kpi_4_repartition_regionale.sql` |
| **5** | **Taux de Rejet** | Qualité de Service | Améliorer la qualité des dossiers | Pourcentage de demandes rejetées par rapport au total. Un taux élevé signale un besoin de pédagogie ou simplification. | `(Nombre Rejets / Nombre Total Demandes) * 100` | `kpi_5_taux_rejet.sql` |
| **6** | **Productivité Agent** | Efficience / Charge | Évaluer la performance RH | Nombre moyen de dossiers traités par agent présent. Mesure la productivité individuelle moyenne. | `Somme(nombre_traite) / Somme(personnel_present)` | `kpi_6_productivite_agent.sql` |
