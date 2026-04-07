from kedro.pipeline import Pipeline, node
from .nodes import *

def create_pipeline(**kwargs):
    return Pipeline([
        node(unir_datos,
             ["ventas_clean", "clientes_clean", "productos_clean"],
             "datos_unidos"),

        node(agregar_devoluciones,
             ["datos_unidos", "devoluciones_clean"],
             "datos_con_devoluciones"),

        node(feature_total,
             "datos_con_devoluciones",
             "dataset_final"),
    ])