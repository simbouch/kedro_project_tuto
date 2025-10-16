# 📂 STRUCTURE COMPLÈTE DU PROJET

## 🌳 Arborescence du projet

```
kedro_project/
│
├── 📄 .gitignore                          # Fichiers à ignorer par Git
├── 📄 .kedro.yml                          # Configuration Kedro
├── 📄 pyproject.toml                      # Dépendances et configuration du projet
├── 📄 README.md                           # Documentation principale
├── 📄 TUTORIEL_COMPLET.md                 # Guide pas à pas détaillé
├── 📄 COMMANDES_UTILES.md                 # Référence des commandes Kedro
├── 📄 RESUME_PROJET.md                    # Résumé du projet
├── 📄 STRUCTURE_PROJET.md                 # Ce fichier
├── 📄 run_pipeline.py                     # Script d'exécution du pipeline
├── 📄 visualize_results.py                # Script de visualisation des résultats
│
├── 📁 conf/                               # Configuration du projet
│   ├── 📁 base/                           # Configuration de base
│   │   ├── 📄 catalog.yml                 # Catalogue des datasets
│   │   ├── 📄 parameters.yml              # Paramètres du projet
│   │   └── 📄 logging.yml                 # Configuration des logs
│   └── 📁 local/                          # Configuration locale (non versionnée)
│       └── 📄 .gitkeep
│
├── 📁 data/                               # Données du projet
│   ├── 📁 01_raw/                         # Données brutes
│   │   ├── 📄 .gitkeep
│   │   └── 📄 weather_data.csv            # Données météo brutes (30 lignes)
│   ├── 📁 02_intermediate/                # Données intermédiaires
│   │   ├── 📄 .gitkeep
│   │   └── 📄 donnees_nettoyees.csv       # Données nettoyées (généré)
│   └── 📁 04_models/                      # Modèles et métriques
│       ├── 📄 .gitkeep
│       ├── 📄 modele.pkl                  # Modèle entraîné (généré)
│       └── 📄 metrics.pkl                 # Métriques du modèle (généré)
│
├── 📁 logs/                               # Logs d'exécution
│   └── 📄 .gitkeep
│
└── 📁 src/                                # Code source
    └── 📁 tp_kedro_weather/               # Package principal
        ├── 📄 __init__.py                 # Initialisation du package
        ├── 📄 __main__.py                 # Point d'entrée du projet
        ├── 📄 settings.py                 # Configuration du projet
        ├── 📄 pipeline_registry.py        # Enregistrement des pipelines
        │
        └── 📁 pipelines/                  # Pipelines du projet
            ├── 📄 __init__.py
            │
            ├── 📁 data_processing/        # Pipeline de traitement des données
            │   ├── 📄 __init__.py
            │   ├── 📄 nodes.py            # Fonctions de traitement
            │   └── 📄 pipeline.py         # Définition du pipeline
            │
            └── 📁 model_training/         # Pipeline d'entraînement
                ├── 📄 __init__.py
                ├── 📄 nodes.py            # Fonctions d'entraînement
                └── 📄 pipeline.py         # Définition du pipeline
```

---

## 📋 Description des fichiers principaux

### 🔧 Configuration

| Fichier | Description |
|---------|-------------|
| `.kedro.yml` | Configuration Kedro (source_dir) |
| `pyproject.toml` | Dépendances et métadonnées du projet |
| `conf/base/catalog.yml` | Définition des datasets (CSV, pickle) |
| `conf/base/parameters.yml` | Paramètres configurables du projet |
| `conf/base/logging.yml` | Configuration des logs |

### 📊 Données

| Fichier | Type | Description |
|---------|------|-------------|
| `data/01_raw/weather_data.csv` | CSV | Données brutes (30 lignes, avec valeurs manquantes) |
| `data/02_intermediate/donnees_nettoyees.csv` | CSV | Données nettoyées (généré par le pipeline) |
| `data/04_models/modele.pkl` | Pickle | Modèle LinearRegression entraîné |
| `data/04_models/metrics.pkl` | Pickle | Métriques de performance (MSE, RMSE, MAE, R²) |

### 🐍 Code source

| Fichier | Description |
|---------|-------------|
| `src/tp_kedro_weather/__init__.py` | Initialisation du package |
| `src/tp_kedro_weather/__main__.py` | Point d'entrée pour `python -m tp_kedro_weather` |
| `src/tp_kedro_weather/settings.py` | Configuration du projet Kedro |
| `src/tp_kedro_weather/pipeline_registry.py` | Enregistrement des pipelines |

### 📦 Pipelines

#### Pipeline 1 : Data Processing

| Fichier | Description |
|---------|-------------|
| `pipelines/data_processing/nodes.py` | Fonctions de chargement et nettoyage |
| `pipelines/data_processing/pipeline.py` | Définition du pipeline de traitement |

**Nodes** :
- `load_weather_data` : Charge les données brutes
- `clean_weather_data` : Nettoie les données (conversion, remplissage)

#### Pipeline 2 : Model Training

| Fichier | Description |
|---------|-------------|
| `pipelines/model_training/nodes.py` | Fonction d'entraînement du modèle |
| `pipelines/model_training/pipeline.py` | Définition du pipeline d'entraînement |

**Nodes** :
- `train_model` : Entraîne le modèle et calcule les métriques

### 📚 Documentation

| Fichier | Description |
|---------|-------------|
| `README.md` | Documentation principale du projet |
| `TUTORIEL_COMPLET.md` | Guide pas à pas pour créer le projet |
| `COMMANDES_UTILES.md` | Référence des commandes Kedro |
| `RESUME_PROJET.md` | Résumé des réalisations et résultats |
| `STRUCTURE_PROJET.md` | Ce fichier (structure du projet) |

### 🛠️ Scripts utilitaires

| Fichier | Description |
|---------|-------------|
| `run_pipeline.py` | Script pour exécuter le pipeline facilement |
| `visualize_results.py` | Script pour afficher les résultats du modèle |

---

## 📦 Dépendances (pyproject.toml)

```toml
[project]
name = "tp_kedro_weather"
version = "0.1"

dependencies = [
    "kedro~=0.19.0",
    "kedro-datasets[pandas.CSVDataset,pickle.PickleDataset]~=2.0.0",
    "pandas~=2.0",
    "numpy~=1.24",
    "scikit-learn~=1.3",
]
```

---

## 🔄 Flux de données

```
weather_data_raw (CSV)
    ↓
[load_weather_data]
    ↓
weather_data_loaded (Memory)
    ↓
[clean_weather_data]
    ↓
donnees_nettoyees (CSV)
    ↓
[train_model]
    ↓
trained_model (Pickle) + metrics (Pickle)
```

---

## 📊 Catalogue de données (catalog.yml)

```yaml
# Données brutes
weather_data_raw:
  type: pandas.CSVDataset
  filepath: data/01_raw/weather_data.csv

# Données nettoyées
donnees_nettoyees:
  type: pandas.CSVDataset
  filepath: data/02_intermediate/donnees_nettoyees.csv

# Modèle entraîné
trained_model:
  type: pickle.PickleDataset
  filepath: data/04_models/modele.pkl

# Métriques du modèle
metrics:
  type: pickle.PickleDataset
  filepath: data/04_models/metrics.pkl
```

---

## ⚙️ Paramètres (parameters.yml)

```yaml
# Paramètres pour le nettoyage des données
data_processing:
  numeric_columns:
    - humidity
    - windspeed
  target_column: temperature

# Paramètres pour l'entraînement du modèle
model_training:
  features:
    - humidity
    - windspeed
  target: temperature
  test_size: 0.2
  random_state: 42
```

---

## 🚀 Commandes principales

```bash
# Installation
pip install -e .

# Exécution
kedro run                                    # Pipeline complet
kedro run --pipeline data_processing         # Pipeline de traitement
kedro run --pipeline model_training          # Pipeline d'entraînement

# Visualisation
python visualize_results.py                  # Afficher les résultats
kedro viz                                    # Interface web interactive

# Inspection
kedro catalog list                           # Lister les datasets
kedro registry list                          # Lister les pipelines
```

---

## 📈 Taille des fichiers

| Fichier | Taille approximative |
|---------|---------------------|
| `weather_data.csv` | ~1 KB (30 lignes) |
| `donnees_nettoyees.csv` | ~1 KB (30 lignes) |
| `modele.pkl` | ~1 KB (modèle simple) |
| `metrics.pkl` | ~1 KB (dictionnaire) |
| **Total données** | ~4 KB |

---

## 🔒 Fichiers ignorés par Git (.gitignore)

```
# Données
data/01_raw/*
data/02_intermediate/*
data/04_models/*

# Logs
logs/*

# Python
__pycache__/
*.py[cod]
*.egg-info/

# Environnement
venv/
.env

# IDE
.vscode/
.idea/
```

---

## ✅ Checklist de vérification

- [x] Structure du projet créée
- [x] Configuration (catalog, parameters) définie
- [x] Données brutes préparées
- [x] Pipeline de traitement implémenté
- [x] Pipeline d'entraînement implémenté
- [x] Pipelines enregistrés
- [x] Documentation complète
- [x] Scripts utilitaires créés
- [x] Pipeline testé et fonctionnel
- [x] Résultats vérifiés

---

## 🎯 Points clés

✅ **Modularité** : Code organisé en pipelines et nodes  
✅ **Configuration** : Paramètres externalisés  
✅ **Reproductibilité** : Pipeline versionné et documenté  
✅ **Maintenabilité** : Code clair et bien structuré  
✅ **Extensibilité** : Facile d'ajouter de nouveaux pipelines  

---

**Projet** : TP Kedro Weather  
**Version** : 0.1  
**Date** : 2025-10-15  
**Statut** : ✅ Complet

