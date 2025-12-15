# Importar librerías
import pandas as pd
from pathlib import Path

# Establecer rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR / 'output'

# 3.1: Mergear Clifd (Facturas)

# Leer archivos CSV  
df_clifd = pd.read_csv(DATA_DIR / 'Clifd.csv', encoding="latin1")
df_clif = pd.read_csv(DATA_DIR / "Clif.csv", encoding="latin1")

# Mergear dataframes por campo Numfac
df_clifd = pd.merge(df_clifd, df_clif[['Numfac', 'Fecfac', 'Estado', 'Clacho']],
                    on='Numfac', how='left', suffixes=('', '_Clif'))

# Filtrar por Estado = 'yes' y Clacho nulo
df_clifd = df_clifd[(df_clifd['Estado_Clif'] == 'yes') & (df_clifd['Clacho'].isnull())][['Claart', 'Fecfac', 'Cant']]

# Guardar dataframe 
df_clifd.to_csv(OUTPUT_DIR / "Mer_Clifd.csv", index=False, encoding="latin1")

# 3.2: Mergear Clird (Remisiones)

# Leer archivos CSV
df_clird = pd.read_csv(DATA_DIR / 'Clird.csv', encoding='latin1')
df_clir = pd.read_csv(DATA_DIR / 'Clir.csv', encoding='latin1')

# Mergear dataframes por campo Numrem 
df_clird = pd.merge(df_clird, df_clir[['Numrem','Fecrem','Estado']],
                    on='Numrem', how='left', suffixes=('', '_Clir'))

# Filtrar por Estado = 'yes'
df_filtrado = df_clird[df_clird['Estado_Clir'] == 'yes'][['Claart', 'Fecrem', 'Cant']]

# Guardar dataframe 
df_filtrado.to_csv(OUTPUT_DIR / "Mer_Clird.csv", index=False, encoding="latin1")

# 3.3: Mergear clied (Notas de crédito entrega)

# Leer archivos CSV
df_clie = pd.read_csv(DATA_DIR / 'clie.csv', encoding='latin1')
df_clied = pd.read_csv(DATA_DIR / 'clied.csv', encoding='latin1')

# Mergear dataframes por campo Nummov 
df_clied = pd.merge(df_clied, df_clie[['Nummov','Fecncre','Estado']],
                    on='Nummov', how='left', suffixes=('','_clie'))

# Filtrar por Estado = 'yes'
df_clied = df_clied[df_clied['Estado_clie'] == 'yes'][['Claart', 'Fecncre', 'Cant']]

# Guardar dataframe 
df_clied.to_csv(OUTPUT_DIR / "Mer_clied.csv", index=False, encoding="latin1")

# 3.4: Mergear Clifad (Facturas anticipo)

# Leer archivos CSV
df_clifa = pd.read_csv(DATA_DIR / 'Clifa.csv', encoding='latin1')
df_clifad = pd.read_csv(DATA_DIR / 'Clifad.csv', encoding="latin1")

# Mergear dataframes por campo Numfac
df_clifad = pd.merge(df_clifad, df_clifa[['Numfac','Fecfac','Estado', 'Clacho']], 
                     on='Numfac', how='left', suffixes=('', '_Clifa'))

# Filtrar por Estado = 'yes' 
df_clifad = df_clifad[(df_clifad['Estado_Clifa'] == 'yes')][['Claart', 'Fecfac', 'Cant']]

# Guardar dataframe
df_clifad.to_csv(OUTPUT_DIR / "Mer_Clifad.csv", index=False, encoding="latin1")

# 3.5: Mergear Clind (Notas de crédito)

# Leer archivos CSV
df_clin = pd.read_csv(DATA_DIR / 'Clin.csv', encoding='latin1')
df_clind = pd.read_csv(DATA_DIR / 'Clind.csv', encoding='latin1')

# Mergear dataframes por campo Nncre 
df_clind = pd.merge(df_clind, df_clin[['Nncre','Fecncre','Estado']],
                    on='Nncre', how='left', suffixes=('','_Clin'))

# Filtrar por Estado = 'yes'
df_clind = df_clind[df_clind['Estado_Clin'] == 'yes'][['Claart', 'Fecncre', 'Cant']]

# Guardar dataframe
df_clind.to_csv(OUTPUT_DIR / "Mer_Clind.csv", index=False, encoding="latin1")

# 4.1: Consolidar todos los movimientos (MerAll)

# Leer archivos CSV procesados
df_clifd = pd.read_csv(OUTPUT_DIR / 'Mer_Clifd.csv', encoding="latin1")
df_clird = pd.read_csv(OUTPUT_DIR / 'Mer_Clird.csv', encoding='latin1')
df_clied = pd.read_csv(OUTPUT_DIR / 'Mer_clied.csv', encoding='latin1')  
df_clifad = pd.read_csv(OUTPUT_DIR / 'Mer_Clifad.csv', encoding='latin1')
df_clind = pd.read_csv(OUTPUT_DIR / 'Mer_Clind.csv', encoding='latin1')

# Leer archivos CSV originales
df_articulos = pd.read_csv(DATA_DIR / 'Articulos.csv', encoding='latin1')
df_profd = pd.read_csv(DATA_DIR / 'Profd.csv', encoding="latin1")
df_prof = pd.read_csv(DATA_DIR / 'Prof.csv', encoding="latin1")

# Concatenar DataSets procesados
df_merged = pd.concat([df_clifd, df_clird, df_clied, df_clifad]) 

# Llenar fecha y eliminar columnas redundantes
df_merged['Fec'] = df_merged['Fecfac'].fillna(df_merged['Fecrem']).fillna(df_merged['Fecncre'])
df_merged.drop(['Fecfac', 'Fecrem', 'Fecncre'], axis=1, inplace=True)

# Convertir fecha a datetime
df_merged['Fec'] = pd.to_datetime(df_merged['Fec'], format="%d/%m/%y")

# Filtrar por fecha de referencia 
fecha_reciente = df_merged['Fec'].max()
fecha_referencia = fecha_reciente - pd.Timedelta(days=30)
df_filtrado = df_merged[df_merged['Fec'] >= fecha_referencia].copy()

# Formatear fecha
df_filtrado['Fec'] = df_filtrado['Fec'].dt.strftime('%d/%m/%y')

# Agrupar y sumar cantidad
df_cant = df_filtrado.groupby('Claart')['Cant'].sum().reset_index()

# Contar días únicos
df_dias = df_filtrado.groupby('Claart')['Fec'].nunique().reset_index()
df_dias = df_dias.rename(columns={'Fec': 'Dias_Totales'})

# Unir dataframes
df_merall = df_cant.merge(df_dias, on='Claart')

# Obtener proveedor de los articulos
df_merged_prov = df_profd.groupby('Claart')['Numfac'].max().reset_index()
df_merged_prov = pd.merge(df_merged_prov, df_profd, on=['Claart', 'Numfac'], how='left')
df_result = pd.merge(df_merged_prov, df_prof, on='Numfac', how='left')[['Claart', 'Clapro']]
df_final = pd.merge(df_merall, df_result, on='Claart', how='left')

# Filtrar por especial = 'no'
df_final = pd.merge(df_final, df_articulos[['Claart', 'especial']], how='left', on='Claart')
df_merall = df_final.loc[df_final['especial'] == 'no'][['Claart', 'Cant', 'Dias_Totales', 'Clapro']]

# Convertir fecha a datetime (DataSet Clind)
df_clind['Fecncre'] = pd.to_datetime(df_clind['Fecncre'], format="%d/%m/%y")

# Filtrar por fecha de referencia (DataSet Clind)
df_clind_filtrado = df_clind[df_clind['Fecncre'] >= fecha_referencia].copy()

# Formatear fecha
df_clind_filtrado['Fecncre'] = df_clind_filtrado['Fecncre'].dt.strftime('%d/%m/%y')

# Agrupar y sumar cantidad (DataSet Clind)
df_cant = df_clind_filtrado.groupby('Claart')['Cant'].sum().reset_index()

# Filtrar por especial = 'no' (DataSet Clind)
df_final = pd.merge(df_cant, df_articulos[['Claart', 'especial']], how='left', on='Claart')
df_clind_proc = df_final.loc[df_final['especial'] == 'no'][['Claart', 'Cant']]

# Restar cantidad de Clind a la concatenación
df_merall = pd.merge(df_merall, df_clind_proc[['Claart', 'Cant']], on='Claart', how='left')
df_merall['Cant_y'] = df_merall['Cant_y'].fillna(0)
df_merall['Cant'] = df_merall['Cant_x'] - df_merall['Cant_y']
df_merall = df_merall.drop(['Cant_x', 'Cant_y'], axis=1)
df_merall = df_merall[['Claart', 'Cant', 'Dias_Totales', 'Clapro']]

# Guardar dataframe
df_merall.to_csv(OUTPUT_DIR / "MerAll.csv", index=False, encoding="latin1")