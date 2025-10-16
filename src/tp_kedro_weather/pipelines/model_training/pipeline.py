"""Pipeline for model training."""
from kedro.pipeline import Pipeline, node, pipeline
from .nodes import train_model


def create_pipeline(**kwargs) -> Pipeline:
    """
    Crée le pipeline d'entraînement du modèle.
    
    Returns:
        Pipeline Kedro pour l'entraînement du modèle
    """
    return pipeline(
        [
            node(
                func=train_model,
                inputs=["donnees_nettoyees", "params:model_training"],
                outputs=["trained_model", "metrics"],
                name="train_model_node",
            ),
        ]
    )

