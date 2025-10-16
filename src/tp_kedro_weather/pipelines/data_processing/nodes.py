"""Nodes for the data processing pipeline."""
import pandas as pd
import logging

logger = logging.getLogger(__name__)


def load_weather_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Charge les données météo depuis le CSV.
    
    Args:
        df: DataFrame chargé automatiquement par Kedro depuis le catalogue
        
    Returns:
        DataFrame avec les données brutes
    """
    logger.info(f"Données chargées : {len(df)} lignes")
    logger.info(f"Colonnes : {df.columns.tolist()}")
    logger.info(f"Aperçu des données :\n{df.head()}")
    
    return df


def clean_weather_data(df: pd.DataFrame, parameters: dict) -> pd.DataFrame:
    """
    Nettoie les données météo en gérant les valeurs manquantes et les conversions.
    
    Args:
        df: DataFrame avec les données brutes
        parameters: Paramètres de configuration depuis parameters.yml
        
    Returns:
        DataFrame nettoyé
    """
    logger.info("Début du nettoyage des données...")
    
    # Créer une copie pour ne pas modifier l'original
    df_clean = df.copy()
    
    # Récupérer les colonnes numériques depuis les paramètres
    numeric_columns = parameters.get("numeric_columns", ["humidity", "windspeed"])
    
    # Convertir les colonnes en numériques (les valeurs invalides deviennent NaN)
    for col in numeric_columns:
        if col in df_clean.columns:
            logger.info(f"Conversion de la colonne '{col}' en numérique...")
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
            
            # Compter les valeurs manquantes
            missing_count = df_clean[col].isna().sum()
            if missing_count > 0:
                logger.warning(f"  - {missing_count} valeurs manquantes détectées dans '{col}'")
    
    # Afficher les statistiques avant le remplissage
    logger.info(f"Valeurs manquantes avant remplissage :\n{df_clean.isna().sum()}")
    
    # Remplacer les valeurs manquantes par la moyenne de chaque colonne
    for col in numeric_columns:
        if col in df_clean.columns:
            mean_value = df_clean[col].mean()
            df_clean[col].fillna(mean_value, inplace=True)
            logger.info(f"Valeurs manquantes de '{col}' remplacées par la moyenne : {mean_value:.2f}")
    
    # Vérifier qu'il n'y a plus de valeurs manquantes
    logger.info(f"Valeurs manquantes après remplissage :\n{df_clean.isna().sum()}")
    
    logger.info(f"Nettoyage terminé : {len(df_clean)} lignes conservées")
    logger.info(f"Statistiques des données nettoyées :\n{df_clean.describe()}")
    
    return df_clean

