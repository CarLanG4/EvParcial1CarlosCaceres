from kedro.framework.project import find_pipelines
from kedro.pipeline import Pipeline


def register_pipelines() -> dict[str, Pipeline]:
    """Register the project's pipelines.

    Returns:
        A mapping from pipeline names to ``Pipeline`` objects.
    """
    pipelines = find_pipelines(raise_errors=True)
    pipelines["__default__"] = sum(pipelines.values())
    return pipelines


from evparcial1carloscaceres.pipelines.data_ingestion.pipeline import create_pipeline as ingestion
from evparcial1carloscaceres.pipelines.data_cleaning.pipeline import create_pipeline as cleaning
from evparcial1carloscaceres.pipelines.data_transform.pipeline import create_pipeline as transform
from evparcial1carloscaceres.pipelines.data_validation.pipeline import create_pipeline as validation

def register_pipelines():
    return {
        "__default__": ingestion() + cleaning() + transform() + validation()
    }