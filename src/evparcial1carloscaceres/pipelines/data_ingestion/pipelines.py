from kedro.pipeline import Pipeline, node
from .nodes import *

def create_pipeline(**kwargs):
    return Pipeline([
        node(explorar_ventas, "ventas", "ventas", name="explorar_ventas"),
        node(explorar_clientes, "clientes", "clientes", name="explorar_clientes"),
        node(explorar_productos, "productos", "productos", name="explorar_productos"),
        node(explorar_devoluciones, "devoluciones", "devoluciones", name="explorar_devoluciones"),
    ])