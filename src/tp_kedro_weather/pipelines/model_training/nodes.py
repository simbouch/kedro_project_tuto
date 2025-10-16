"""Nodes for the model training pipeline."""
import pandas as pd
import logging
from typing import Dict, Any
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

logger = logging.getLogger(__name__)


def train_model(df: pd.DataFrame, parameters: dict) -> tuple:
    """
    Entraîne un modèle de régression linéaire pour prédire la température.
    
    Args:
        df: DataFrame avec les données nettoyées
        parameters: Paramètres de configuration depuis parameters.yml
        
    Returns:
        Tuple contenant (modèle entraîné, métriques de performance)
    """
    logger.info("Début de l'entraînement du modèle...")
    
    # Récupérer les paramètres
    features = parameters.get("features", ["humidity", "windspeed"])
    target = parameters.get("target", "temperature")
    test_size = parameters.get("test_size", 0.2)
    random_state = parameters.get("random_state", 42)
    
    logger.info(f"Features utilisées : {features}")
    logger.info(f"Target : {target}")
    logger.info(f"Taille du test set : {test_size * 100}%")
    
    # Préparer les données
    X = df[features]
    y = df[target]
    
    logger.info(f"Forme de X : {X.shape}")
    logger.info(f"Forme de y : {y.shape}")
    
    # Diviser les données en train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    logger.info(f"Taille du train set : {len(X_train)} échantillons")
    logger.info(f"Taille du test set : {len(X_test)} échantillons")
    
    # Entraîner le modèle
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    logger.info("Modèle entraîné avec succès !")
    logger.info(f"Coefficients : {dict(zip(features, model.coef_))}")
    logger.info(f"Intercept : {model.intercept_}")
    
    # Faire des prédictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Calculer les métriques
    mse_train = mean_squared_error(y_train, y_pred_train)
    mse_test = mean_squared_error(y_test, y_pred_test)

    metrics = {
        "train": {
            "mse": mse_train,
            "rmse": mse_train ** 0.5,  # Racine carrée du MSE
            "mae": mean_absolute_error(y_train, y_pred_train),
            "r2": r2_score(y_train, y_pred_train),
        },
        "test": {
            "mse": mse_test,
            "rmse": mse_test ** 0.5,  # Racine carrée du MSE
            "mae": mean_absolute_error(y_test, y_pred_test),
            "r2": r2_score(y_test, y_pred_test),
        },
        "model_info": {
            "features": features,
            "target": target,
            "coefficients": dict(zip(features, model.coef_.tolist())),
            "intercept": float(model.intercept_),
            "n_train_samples": len(X_train),
            "n_test_samples": len(X_test),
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

