# 🚀 Optimisation des Services Publics

Ce projet vise à analyser et optimiser la performance des services administratifs publics grâce à une approche pilotée par la donnée (Data-Driven). Il s'appuie sur l'analyse de demandes citoyennes, de logs d'activité et de données socio-économiques pour fournir un outil de pilotage décisionnel.

---

## 📋 Objectifs du Projet

*   **Analyser** la performance opérationnelle (délais, productivité).
*   **Mesurer** la qualité du service rendu (taux de rejet).
*   **Identifier** les disparités territoriales et les zones sous-desservies.
*   **Fournir** un Dashboard interactif pour le pilotage stratégique et opérationnel.

---

## 🏗️ Structure du Projet

```
optimisation-services-publics/
├── data/                       # Données brutes et traitées
│   ├── raw/                    # Fichiers sources (CSV originaux)
│   ├── processed/              # Fichiers nettoyés (utilisés par le dashboard)
│   └── data_dictionary.md      # Dictionnaire des données
├── dashboard/                  # Application Streamlit
│   └── app.py                  # Point d'entrée du tableau de bord
├── kpi/                        # Définitions des indicateurs
│   └── kpi_definitions.md      # Documentation technique des KPI
├── notebooks/                  # Notebooks Jupyter d'analyse
│   ├── 01_eda.ipynb            # Analyse Exploratoire (EDA)
│   ├── 02_data_cleaning.ipynb  # Pipeline de nettoyage
│   └── 03_kpi_calculation.ipynb # Calcul et reporting des KPI
├── scripts/                    # Scripts Python utilitaires
│   ├── data_cleaning.py        # Script de nettoyage automatisé
│   ├── kpi_calculations.py     # Fonctions de calcul des KPI
│   ├── utils.py                # Fonctions transverses (chargement données)
│   ├── verify_kpi.py           # Script de vérification unitaire des KPI
│   └── verify_presentation_data.py # Vérification des chiffres clés
└── README.md                   # Documentation du projet
```

---

## 🛠️ Installation et Prérequis

Ce projet nécessite **Python 3.8+**.

1.  **Cloner le projet** ou télécharger les fichiers.
2.  **Installer les dépendances** :
    ```bash
    pip install pandas numpy streamlit altair matplotlib seaborn
    ```

---

## 🚀 Utilisation

### 1. Lancer le Dashboard (Tableau de Bord)
Pour accéder à l'interface de pilotage interactive :
```bash
python -m streamlit run dashboard/app.py 
```
Le dashboard s'ouvrira automatiquement dans votre navigateur (généralement à l'adresse `http://localhost:8501`).

**Fonctionnalités du Dashboard :**
*   **Synthèse Stratégique** : KPI globaux (Délai, Rejets, Satisfaction).
*   **Vue Opérationnelle** : Performance détaillée par centre (Productivité, Utilisation).
*   **Analyse Territoriale** : Carte des disparités et identification des zones sous-desservies.
*   **Filtres** : Période, Région, Commune, Type de document.

### 2. Exécuter le Pipeline de Données
Si vous modifiez les données brutes dans `data/raw`, relancez le nettoyage :
```bash
python scripts/data_cleaning.py
```

### 3. Vérification des KPI
Pour s'assurer de la fiabilité des calculs :
```bash
python scripts/verify_kpi.py
```

---

## 📊 Indicateurs Clés (Aperçu 2023)

*   **Volume** : 600 demandes analysées sur 55 centres.
*   **Délai Moyen** : **22.7 jours** (Objectif : < 10 jours).
*   **Taux de Rejet** : **34%** (Critique).
*   **Centres Surchargés** : Bafilo (272%), Blitta-Gare (245%), Amlamé (242%).
*   **Zones Sous-Desservies** : Paradoxalement, les grandes villes (**Lomé, Aného**) ont le plus faible taux de guichets par habitant.

---

## 👤 Auteur

**Bedel OLOUKPONA**  
*Data & Business Analyst*
