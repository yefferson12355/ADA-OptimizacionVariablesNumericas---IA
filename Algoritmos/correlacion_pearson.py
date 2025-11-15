# Guardar esto en: Algoritmos/correlacion_pearson.py

import numpy as np
import pandas as pd

def correlacion_pearson(x, y):
    """
    Calcula el coeficiente de correlación de Pearson entre dos variables.
    """
    
    # Limpieza de datos - eliminar filas con NaN
    df = pd.DataFrame({'x': x, 'y': y})
    df_limpio = df.dropna()
    
    # Verificar que hay suficientes datos
    n = len(df_limpio)
    if n < 2:
        return np.nan

    # Obtener valores limpios
    x_limpio = df_limpio['x']
    y_limpio = df_limpio['y']

    # Calcular medias
    mean_x = np.mean(x_limpio)
    mean_y = np.mean(y_limpio)

    # Calcular desviaciones
    dev_x = x_limpio - mean_x
    dev_y = y_limpio - mean_y

    # Calcular numerador
    numerador = np.sum(dev_x * dev_y)

    # Calcular denominador
    sum_sq_dev_x = np.sum(dev_x**2)
    sum_sq_dev_y = np.sum(dev_y**2)
    denominador = np.sqrt(sum_sq_dev_x * sum_sq_dev_y)

    # Manejar división por cero
    if denominador == 0:
        return np.nan

    # Calcular coeficiente r
    r = numerador / denominador
    
    return r