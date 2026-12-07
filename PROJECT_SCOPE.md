# Project Scope – Accidents routiers en France

## 1. Contexte et problématique

Ce projet MLOps vise à industrialiser et déployer un modèle de prédiction de la gravité des accidents corporels de la circulation routière en France, à partir des données historiques ouvertes issues des bases BAAC (Bulletins d’Analyse des Accidents Corporels de la circulation), disponibles sur data.gouv.fr.

À partir des premières caractéristiques connues d'un accident (localisation, conditions météorologiques, luminosité, type de voie, etc.), l'application fournit aux **forces de l'ordre** une estimation prévisionnelle de sa gravité, avant même leur arrivée sur les lieux. Cette information constitue une aide à l'anticipation, permettant d'orienter la prise de décision et de faciliter l'allocation des moyens humains et matériels.

L'enjeu principal ne réside pas dans la recherche de performance pure de l'algorithme, mais dans la mise en place d'une architecture robuste garantissant la reproductibilité, le suivi des versions, le réentraînement automatisé et la surveillance de la dérive des données en production.

> **Note :** La prédiction fournie constitue un outil d'aide à la décision à titre indicatif et ne se substitue en aucun cas à l'évaluation humaine ni aux protocoles d'intervention des services de police et de secours.

## 2. Objectifs fonctionnels

- Collecter et préparer les données historiques des accidents routiers.
- Développer un modèle de Machine Learning permettant de prédire la gravité d'un accident.
- Mettre à disposition le modèle à travers une API REST.
- Proposer une interface utilisateur permettant de réaliser des prédictions.
- Enregistrer les prédictions et les informations nécessaires à leur suivi.

## 3. Objectifs MLOps

- Mettre en place un environnement de développement reproductible.
- Centraliser les données dans une base de données.
- Suivre les expériences et les modèles avec MLflow.
- Versionner les datasets avec DVC.
- Conteneuriser les composants avec Docker.
- Automatiser les pipelines avec Airflow.
- Détecter les dérives de données avec Evidently.
- Surveiller les performances avec Prometheus et Grafana.
- Mettre en place un mécanisme de réentraînement du modèle.

## 4. Technologies envisagées

- Langage : Python
- Machine Learning : Scikit-learn
- API : FastAPI
- Base de données : PostgreSQL
- Tracking et Model Registry : MLflow
- Versionning des données : DVC
- Conteneurisation : Docker et Docker Compose
- Orchestration : Apache Airflow
- Détection de dérive : Evidently
- Monitoring : Prometheus et Grafana
- Interface utilisateur : Streamlit

## 5. Roadmap

| Phase | Échéance | Livrable |
|---|---|---|
| Fondations | 17 décembre | Modèle ML et API |
| Suivi et versionning | 21 janvier | MLflow et gestion des versions |
| Microservices | 21 février | Architecture Docker et orchestration |
| Monitoring | 4 mars | Drift, monitoring et Streamlit |
| Soutenance | 15–16 mars | Démonstration finale |

## 6. Critères de réussite

Le projet sera considéré comme fonctionnel lorsque l'ensemble des composants permettra de collecter les données, entraîner un modèle, effectuer des prédictions, suivre les versions, détecter les dérives et automatiser les opérations principales du cycle de vie du modèle.

## 7. Conformité réglementaire et IA responsable – AI Act

Le projet prendra en compte les exigences du règlement européen sur l'intelligence artificielle (AI Act – Règlement UE 2024/1689).

Compte tenu de l'utilisation envisagée auprès des services de police et de secours, une analyse préliminaire de la classification du système sera réalisée, notamment au regard de l'annexe III, point 5(d), concernant l'évaluation et la classification des appels d'urgence ainsi que la priorisation des services de première intervention.

Les principes suivants seront intégrés dans la conception de la solution :

### 7.1 Transparence et explicabilité
- Documenter le fonctionnement général du modèle.
- Identifier les principales variables influençant les prédictions.
- Produire une Model Card décrivant les caractéristiques, les limites et les performances du modèle.

### 7.2 Supervision humaine
- La prédiction constitue une aide à la décision.
- Aucune intervention ne doit être déclenchée ou refusée automatiquement sur la seule base de la prédiction.
- La décision finale reste sous la responsabilité des professionnels habilités.

### 7.3 Gestion des risques
- Identifier les risques liés aux erreurs de classification.
- Évaluer les conséquences des faux négatifs et des faux positifs.
- Surveiller les performances du modèle selon les différentes catégories d'accidents.
- Documenter les limites d'utilisation du modèle.

### 7.4 Traçabilité et gouvernance
- Versionner les données et les modèles.
- Conserver l'historique des entraînements et des évaluations.
- Documenter les modifications apportées au modèle.
- Assurer la traçabilité des prédictions.

### 7.5 Surveillance continue
- Détecter les dérives des données avec Evidently.
- Surveiller les performances du modèle.
- Définir des seuils d'alerte.
- Prévoir un mécanisme de réentraînement et de validation avant toute mise à jour en production.

**Objectif :** développer une solution d'intelligence artificielle responsable, transparente, traçable et adaptée à son contexte d'utilisation.