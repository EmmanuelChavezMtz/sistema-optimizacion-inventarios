# Importar librerías
import pandas as pd
import numpy as np
from pathlib import Path

# Establecer rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR / 'output'

# Leer los archivos CSV en dataframes
df_articulos = pd.read_csv(DATA_DIR / 'Articulos.csv', encoding='latin1')
df_proveedores = pd.read_csv(DATA_DIR / 'Proveedores.csv', encoding='latin1')
df_merall = pd.read_csv(OUTPUT_DIR / 'MerAll.csv', encoding='latin1')

# Combinar dataframes utilizando la columna 'Clapro' como clave en común
df_stock = pd.merge(df_merall, df_proveedores, how='inner', left_on='Clapro', right_on='Clapro')

# Calcular variables Entrega Habitual & Consumo Promedio
df_stock['Entrega_Habitual'] = (df_stock['Limcrepro'] + df_stock['Clazon']) / 2
df_stock['Consumo_Promedio'] = df_stock['Cant'] / df_stock['Dias_Totales']

# Calcular el Stock Mínimo
df_stock['Stock Minimo'] = df_stock['Entrega_Habitual'] * df_stock['Consumo_Promedio']

# Seleccionar columnas relevantes y renombrar variable Entrega con Retraso
df_stock = df_stock [['Claart', 'Cant', 'Dias_Totales', 'Consumo_Promedio', 'Entrega_Habitual', 'Stock Minimo', 'Clazon']]
df_stock = df_stock.rename(columns={'Clazon': 'Entrega_Retraso'})

# Calcular el Stock Máximo
df_stock['Stock Maximo'] = df_stock['Entrega_Habitual'] * df_stock['Consumo_Promedio'] + df_stock['Stock Minimo']

# Calcular el Stock Mínimo de Seguridad
df_stock['Stock de Seguridad'] = (df_stock['Entrega_Retraso'] - df_stock['Entrega_Habitual']) * df_stock['Consumo_Promedio']
df_stock = df_stock[['Claart', 'Stock Minimo', 'Stock Maximo', 'Stock de Seguridad']]

# Agregar columnas de Existencia y Descripción de Artículo
df_stock = df_stock.merge(df_articulos[['Claart', 'Ex', 'Desart']], on='Claart', how='left')
df_stock = df_stock.rename(columns={'Ex': 'Existencia', 'Desart': 'Descripción'})
df_stock = df_stock [['Claart', 'Descripción', 'Existencia', 'Stock Minimo', 'Stock Maximo', 'Stock de Seguridad']]

# Agregar y calcular Recomendación
df_stock['Recomendacion'] = np.where(df_stock['Existencia'] < df_stock['Stock Minimo'],
                                     df_stock['Stock Minimo'] - df_stock['Existencia'],
                                     np.where(df_stock['Existencia'] > df_stock['Stock Maximo'],
                                              df_stock['Stock Maximo'] - df_stock['Existencia'],
                                              0))

# Guardar dataframe
df_stock.to_csv(OUTPUT_DIR / 'Stock.csv', index=False, encoding="latin1")