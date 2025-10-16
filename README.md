# 🌤️ Projet Kedro Weather - Tutoriel Complet

## 📋 Vue d'ensemble

Ce projet est un tutoriel complet sur **Kedro**, un framework Python pour créer des pipelines de données reproductibles et maintenables. Le projet démontre :

- ✅ Structurer un projet avec Kedro
- ✅ Créer des pipelines pour automatiser le traitement des données
- ✅ Gestion des datasets via un catalogue
- ✅ Nettoyage de données avec valeurs manquantes
- ✅ Entraînement et évaluation d'un modèle de Machine Learning
- ✅ Sauvegarde des résultats de manière reproductible

## 🎯 Objectif

Prédire la **température** à partir de l'**humidité** et de la **vitesse du vent** en utilisant un modèle de régression linéaire.

## 📁 Structure du projet

```
kedro_project/
├── conf/                           # Configuration
│   ├── base/
│   │   ├── catalog.yml            # Catalogue des datasets
│   │   ├── parameters.yml         # Paramètres du projet
│   │   └── logging.yml            # Configuration des logs
│   └── local/                     # Configuration locale
├── data/
│   ├── 01_raw/                    # Données brutes
│   │   └── weather_data.csv
│   ├── 02_intermediate/           # Données nettoyées
│   │   └── donnees_nettoyees.csv
│   └── 04_models/                 # Modèles et métriques
│       ├── modele.pkl
│       └── metrics.pkl
├── src/tp_kedro_weather/
│   ├── pipelines/
│   │   ├── data_processing/       # Pipeline de traitement
│   │   └── model_training/        # Pipeline d'entraînement
│   ├── pipeline_registry.py       # Enregistrement des pipelines
│   └── settings.py                # Configuration du projet
├── pyproject.toml                 # Dépendances
├── run_pipeline.py                # Script d'exécution
└── visualize_results.py           # Visualisation des résultats
```

## 🚀 Installation

```bash
pip install -e .
```

Cette commande installe :
- kedro ~= 0.19.0
- kedro-datasets ~= 2.0.0
- pandas ~= 2.0
- numpy ~= 1.24
- scikit-learn ~= 1.3

## 📊 Utilisation

### 1. Exécuter le pipeline complet

```bash
kedro run
```

Cette commande exécute automatiquement :
1. **Chargement des données** : Lecture du fichier CSV brut
2. **Nettoyage des données** : Conversion des types, gestion des valeurs manquantes
3. **Entraînement du modèle** : Régression linéaire avec train/test split
4. **Sauvegarde des résultats** : Modèle et métriques au format pickle

### 2. Visualiser les résultats

```bash
python visualize_results.py
```

Affiche :
- 📊 Informations du modèle
- 🔢 Coefficients de régression
- 📈 Métriques d'entraînement (MSE, RMSE, MAE, R²)
- 🎯 Métriques de test
- 💡 Interprétation des résultats

### 3. Exécuter un pipeline spécifique

```bash
# Pipeline de traitement des données uniquement
kedro run --pipeline data_processing

# Pipeline d'entraînement uniquement
kedro run --pipeline model_training
```

### 4. Visualiser le pipeline

```bash
kedro viz
```

## 📈 Résultats obtenus

Le modèle de régression linéaire obtient les performances suivantes :

### Métriques de Test
- **R² (Coefficient de détermination)** : 0.8765 (87.65%)
- **RMSE (Root Mean Squared Error)** : 0.36°C
- **MAE (Mean Absolute Error)** : 0.31°C

### Équation du modèle
```
temperature = -4.92 + 0.2178 × humidity + 0.4782 × windspeed
```

### Interprétation
- Le modèle explique **87.65%** de la variance de la température
- L'erreur moyenne de prédiction est de **0.31°C**
- La vitesse du vent a un impact plus important que l'humidité

## 🔧 Pipelines

### Pipeline 1 : Data Processing

**Nodes** :
1. `load_weather_data` : Charge les données brutes
2. `clean_weather_data` : Nettoie les données
   - Convertit les colonnes numériques
   - Remplace les valeurs manquantes par la moyenne

**Entrées** : `weather_data_raw` (CSV)
**Sorties** : `donnees_nettoyees` (CSV)

### Pipeline 2 : Model Training

**Nodes** :
1. `train_model` : Entraîne le modèle de régression
   - Split train/test (80/20)
   - Entraîne un modèle LinearRegression
   - Calcule les métriques

**Entrées** : `donnees_nettoyees` (CSV)
**Sorties** : `trained_model` (pickle), `metrics` (pickle)

## 📚 Ressources

- [Documentation Kedro](https://docs.kedro.org)
- [Kedro Tutorial](https://docs.kedro.org/en/stable/tutorial/tutorial_template.html)

## ✅ Checklist du tutoriel

- [x] Créer le projet Kedro
- [x] Préparer les données avec valeurs manquantes
- [x] Créer le node de chargement des données
- [x] Créer le node de nettoyage des données
- [x] Créer le node d'entraînement du modèle
- [x] Configurer la sauvegarde des résultats
- [x] Créer le pipeline complet
- [x] Tester le pipeline
- [x] Visualiser les résultats

## 🎉 Conclusion

Ce projet démontre comment utiliser Kedro pour créer un pipeline de Machine Learning complet, reproductible et maintenable.

