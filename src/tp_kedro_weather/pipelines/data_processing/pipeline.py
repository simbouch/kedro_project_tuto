"""Pipeline for data processing."""
from kedro.pipeline import Pipeline, node, pipeline
from .nodes import load_weather_data, clean_weather_data


def create_pipeline(**kwargs) -> Pipeline:
    """
    Crée le pipeline de traitement des données.
    
    Returns:
        Pipeline Kedro pour le traitement des données
    """
    return pipeline(
        [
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
        ]
    )

