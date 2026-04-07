#limpieza d datos

def limpiar_datos(df):
    df = df.dropna()           
    df = df.drop_duplicates()  
    return df


