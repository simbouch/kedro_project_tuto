"""Project pipelines."""
from typing import Dict

from kedro.framework.project import find_pipelines
from kedro.pipeline import Pipeline

from tp_kedro_weather.pipelines import data_processing, model_training


def register_pipelines() -> Dict[str, Pipeline]:
    """Register the project's pipelines.

    Returns:
        A mapping from pipeline names to ``Pipeline`` objects.
    """
    data_processing_pipeline = data_processing.create_pipeline()
    model_training_pipeline = model_training.create_pipeline()

    return {
        "__default__": data_processing_pipeline + model_training_pipeline,
        "data_processing": data_processing_pipeline,
        "model_training": model_training_pipeline,
    }

