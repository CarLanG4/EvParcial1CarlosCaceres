def unir_datos(ventas, clientes, productos):
    df = ventas.merge(clientes, on="cliente_id", how="left")
    df = df.merge(productos, on="producto_id", how="left")
    return df


def agregar_devoluciones(df, devoluciones):
    df["devuelto"] = df["venta_id"].isin(devoluciones["venta_id"])
    return df


def feature_total(df):
    if "precio" in df.columns and "cantidad" in df.columns:
        df["total"] = df["precio"] * df["cantidad"]
    return df