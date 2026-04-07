from kedro.pipeline import Pipeline, node
from .nodes import limpiar

def create_pipeline(**kwargs):
    return Pipeline([
        node(limpiar, "ventas", "ventas_clean"),
        node(limpiar, "clientes", "clientes_clean"),
        node(limpiar, "productos", "productos_clean"),
        node(limpiar, "devoluciones", "devoluciones_clean"),
    ])