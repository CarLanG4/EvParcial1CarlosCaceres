from kedro.pipeline import Pipeline, node
from .nodes import validar

def create_pipeline(**kwargs):
    return Pipeline([
        node(validar, "dataset_final", "dataset_final")
    ])