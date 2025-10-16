# 📚 TUTORIEL KEDRO - GUIDE COMPLET

## 🎯 Objectifs du tutoriel

Ce tutoriel vous guide pas à pas dans la création d'un projet Kedro complet pour :
1. Structurer un projet de data science
2. Créer des pipelines automatisés
3. Gérer les données avec un catalogue
4. Nettoyer des données avec valeurs manquantes
5. Entraîner et évaluer un modèle ML

---

## 📝 ÉTAPE 0 : Préparation de l'environnement

### Créer un environnement virtuel (optionnel mais recommandé)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### Installer Kedro

```bash
pip install kedro
```

---

## 📝 ÉTAPE 1 : Créer le projet Kedro

### Commande de création

```bash
kedro new --name tp_kedro_weather --tools none --example no
cd tp_kedro_weather
```

### Installer les dépendances

```bash
pip install -e .
```

---

## 📝 ÉTAPE 2 : Préparer les données

### Créer le fichier de données brutes

**Fichier** : `data/01_raw/weather_data.csv`

```csv
date,humidity,windspeed,temperature
2024-01-01,65.0,12.5,15.2
2024-01-02,70.0,invalid,16.8
2024-01-03,,10.2,14.5
2024-01-04,75.0,15.3,18.1
2024-01-05,80.0,N/A,19.5
...
```

**Points importants** :
- Contient des valeurs manquantes (vides, "N/A")
- Contient des valeurs invalides ("invalid")
- 30 lignes de données météorologiques

---

## 📝 ÉTAPE 3 : Configurer le catalogue de données

**Fichier** : `conf/base/catalog.yml`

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

## 📝 ÉTAPE 4 : Configurer les paramètres

**Fichier** : `conf/base/parameters.yml`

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

## 📝 ÉTAPE 5 : Créer le pipeline de traitement des données

### 5.1 Créer les nodes

**Fichier** : `src/tp_kedro_weather/pipelines/data_processing/nodes.py`

```python
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_weather_data(df: pd.DataFrame) -> pd.DataFrame:
    """Charge les données météorologiques."""
    logger.info(f"Données chargées : {len(df)} lignes")
    logger.info(f"Colonnes : {df.columns.tolist()}")
    logger.info(f"Aperçu des données :\n{df.head()}")
    return df

def clean_weather_data(df: pd.DataFrame, parameters: dict) -> pd.DataFrame:
    """Nettoie les données météorologiques."""
    logger.info("Début du nettoyage des données...")
    
    df_clean = df.copy()
    numeric_columns = parameters["numeric_columns"]
    
    # Convertir les colonnes en numérique
    for col in numeric_columns:
        if col in df_clean.columns:
            logger.info(f"Conversion de la colonne '{col}' en numérique...")
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
            
            # Compter les valeurs manquantes
            missing_count = df_clean[col].isna().sum()
            if missing_count > 0:
                logger.warning(f"  - {missing_count} valeurs manquantes détectées dans '{col}'")
    
    # Afficher les valeurs manquantes
    logger.info(f"Valeurs manquantes avant remplissage :\n{df_clean.isna().sum()}")
    
    # Remplacer les valeurs manquantes par la moyenne
    for col in numeric_columns:
        if col in df_clean.columns:
            mean_value = df_clean[col].mean()
            df_clean[col] = df_clean[col].fillna(mean_value)
            logger.info(f"Valeurs manquantes de '{col}' remplacées par la moyenne : {mean_value:.2f}")
    
    logger.info(f"Valeurs manquantes après remplissage :\n{df_clean.isna().sum()}")
    logger.info(f"Nettoyage terminé : {len(df_clean)} lignes conservées")
    logger.info(f"Statistiques des données nettoyées :\n{df_clean[numeric_columns].describe()}")
    
    return df_clean
```

### 5.2 Créer le pipeline

**Fichier** : `src/tp_kedro_weather/pipelines/data_processing/pipeline.py`

```python
from kedro.pipeline import Pipeline, node
from .nodes import load_weather_data, clean_weather_data

def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline([
        node(
            func=load_weather_data,
            inputs="weather_data_raw",
            outputs="weather_data_loaded",
            name="load_weather_data_node",
        ),
        node(
            func=clean_weather_data,
            inputs=["weather_data_loaded", "params:data_processing"],
            outputs="donnees_nettoyees",
            name="clean_weather_data_node",
        ),
    ])
```

---

## 📝 ÉTAPE 6 : Créer le pipeline d'entraînement du modèle

### 6.1 Créer les nodes

**Fichier** : `src/tp_kedro_weather/pipelines/model_training/nodes.py`

```python
import pandas as pd
import logging
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

logger = logging.getLogger(__name__)

def train_model(df: pd.DataFrame, parameters: dict) -> tuple:
    """Entraîne un modèle de régression linéaire."""
    logger.info("Début de l'entraînement du modèle...")
    
    # Extraire les paramètres
    features = parameters["features"]
    target = parameters["target"]
    test_size = parameters["test_size"]
    random_state = parameters["random_state"]
    
    logger.info(f"Features utilisées : {features}")
    logger.info(f"Target : {target}")
    logger.info(f"Taille du test set : {test_size*100}%")
    
    # Préparer les données
    X = df[features]
    y = df[target]
    
    logger.info(f"Forme de X : {X.shape}")
    logger.info(f"Forme de y : {y.shape}")
    
    # Split train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    logger.info(f"Taille du train set : {len(X_train)} échantillons")
    logger.info(f"Taille du test set : {len(X_test)} échantillons")
    
    # Entraîner le modèle
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    logger.info("Modèle entraîné avec succès !")
    logger.info(f"Coefficients : {dict(zip(features, model.coef_.tolist()))}")
    logger.info(f"Intercept : {model.intercept_}")
    
    # Prédictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Calculer les métriques
    mse_train = mean_squared_error(y_train, y_pred_train)
    mse_test = mean_squared_error(y_test, y_pred_test)
    
    metrics = {
        "train": {
            "mse": mse_train,
            "rmse": mse_train ** 0.5,
            "mae": mean_absolute_error(y_train, y_pred_train),
            "r2": r2_score(y_train, y_pred_train),
        },
        "test": {
            "mse": mse_test,
            "rmse": mse_test ** 0.5,
            "mae": mean_absolute_error(y_test, y_pred_test),
            "r2": r2_score(y_test, y_pred_test),
        },
        "model_info": {
            "features": features,
            "target": target,
            "coefficients": dict(zip(features, model.coef_.tolist())),
            "intercept": float(model.intercept_),
        }
    }
    
    # Afficher les métriques
    logger.info("=" * 50)
    logger.info("MÉTRIQUES D'ENTRAÎNEMENT :")
    logger.info(f"  MSE  : {metrics['train']['mse']:.4f}")
    logger.info(f"  RMSE : {metrics['train']['rmse']:.4f}")
    logger.info(f"  MAE  : {metrics['train']['mae']:.4f}")
    logger.info(f"  R²   : {metrics['train']['r2']:.4f}")
    logger.info("=" * 50)
    logger.info("MÉTRIQUES DE TEST :")
    logger.info(f"  MSE  : {metrics['test']['mse']:.4f}")
    logger.info(f"  RMSE : {metrics['test']['rmse']:.4f}")
    logger.info(f"  MAE  : {metrics['test']['mae']:.4f}")
    logger.info(f"  R²   : {metrics['test']['r2']:.4f}")
    logger.info("=" * 50)
    
    return model, metrics
```

### 6.2 Créer le pipeline

**Fichier** : `src/tp_kedro_weather/pipelines/model_training/pipeline.py`

```python
from kedro.pipeline import Pipeline, node
from .nodes import train_model

def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline([
        node(
            func=train_model,
            inputs=["donnees_nettoyees", "params:model_training"],
            outputs=["trained_model", "metrics"],
            name="train_model_node",
        ),
    ])
```

---

## 📝 ÉTAPE 7 : Enregistrer les pipelines

**Fichier** : `src/tp_kedro_weather/pipeline_registry.py`

```python
from typing import Dict
from kedro.pipeline import Pipeline
from tp_kedro_weather.pipelines import data_processing, model_training

def register_pipelines() -> Dict[str, Pipeline]:
    """Enregistre tous les pipelines du projet."""
    data_processing_pipeline = data_processing.create_pipeline()
    model_training_pipeline = model_training.create_pipeline()
    
    return {
        "__default__": data_processing_pipeline + model_training_pipeline,
        "data_processing": data_processing_pipeline,
        "model_training": model_training_pipeline,
    }
```

---

## 📝 ÉTAPE 8 : Exécuter le pipeline

### Exécuter le pipeline complet

```bash
kedro run
```

### Exécuter un pipeline spécifique

```bash
kedro run --pipeline data_processing
kedro run --pipeline model_training
```

---

## 📝 ÉTAPE 9 : Vérifier les résultats

### Fichiers générés

```
data/
├── 02_intermediate/
│   └── donnees_nettoyees.csv  ✅ Données nettoyées
└── 04_models/
    ├── modele.pkl              ✅ Modèle entraîné
    └── metrics.pkl             ✅ Métriques du modèle
```

### Visualiser les résultats

```bash
python visualize_results.py
```

---

## 🎓 Concepts clés Kedro

### 1. **Pipeline**
Un graphe acyclique dirigé (DAG) de transformations de données.

### 2. **Node**
Une fonction pure qui transforme des données. Chaque node a :
- Des **inputs** (données d'entrée)
- Une **fonction** (transformation)
- Des **outputs** (données de sortie)

### 3. **Catalogue**
Fichier YAML qui définit où et comment charger/sauvegarder les données.

### 4. **Paramètres**
Configuration externalisée pour rendre le code réutilisable.

### 5. **Reproductibilité**
Kedro garantit que le pipeline peut être réexécuté avec les mêmes résultats.

---

## ✅ Checklist finale

- [x] Projet Kedro créé
- [x] Données préparées avec valeurs manquantes
- [x] Catalogue configuré
- [x] Paramètres définis
- [x] Pipeline de traitement créé
- [x] Pipeline d'entraînement créé
- [x] Pipelines enregistrés
- [x] Pipeline exécuté avec succès
- [x] Résultats vérifiés

---

## 🎉 Félicitations !

Vous avez créé un pipeline Kedro complet pour :
- ✅ Charger des données
- ✅ Nettoyer des données avec valeurs manquantes
- ✅ Entraîner un modèle de Machine Learning
- ✅ Sauvegarder les résultats de manière reproductible

**Prochaines étapes** :
- Ajouter des tests unitaires
- Créer des visualisations avec `kedro viz`
- Déployer le pipeline en production
- Ajouter plus de features au modèle

---

**Auteur** : Tutoriel Kedro Weather  
**Date** : 2025-10-15

