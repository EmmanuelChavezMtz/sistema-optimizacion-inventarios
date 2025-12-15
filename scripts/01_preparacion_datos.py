# Importar librerías
import pandas as pd
from pathlib import Path

# Establecer rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)

# 1.1: Actualizar FecUltCom en Artículos

# Leer archivos CSV en dataframes
df_articulos = pd.read_csv(DATA_DIR / "Articulos.csv", encoding="latin1")  
df_profd = pd.read_csv(DATA_DIR / "Profd.csv", encoding="latin1")
df_prof = pd.read_csv(DATA_DIR / "Prof.csv", encoding="latin1")

# Unir dataframes por clave común 
df_merge = df_articulos.merge(df_profd, on="Claart", how="left").merge(df_prof, on="Numfac", how="left")

# Obtener fecha máxima por articulo
df_fecha_max = df_merge.groupby("Claart")["Fecfac"].max().reset_index() 

# Establecer indices
df_articulos = df_articulos.set_index("Claart")
df_fecha_max = df_fecha_max.set_index("Claart")

# Llenar valores nulos en df_articulos con fecha máxima  
df_articulos["FecUltCom"] = df_articulos["FecUltCom"].fillna(df_fecha_max["Fecfac"])

# Reestablecer indice a columna
df_articulos = df_articulos.reset_index() 

# Llenar valores nulos restantes
df_articulos["FecUltCom"] = df_articulos["FecUltCom"].fillna("27/07/16")

# 1.2: Actualizar FecUltven en Artículos

# Leer archivo CSV de movimientos
df_movinv = pd.read_csv(DATA_DIR / "Movinv.csv", encoding="latin1")

# Convertir fecha a datetime
df_movinv['Fecmovinv'] = pd.to_datetime(df_movinv['Fecmovinv'], format="%d/%m/%y")

# Filtrar por tipos de movimiento relevantes (ventas)
tipos_venta = [100, 102, 111]
df_filtrado = df_movinv[df_movinv['Tipmovinv'].isin(tipos_venta)]

# Obtener fecha máxima por código de artículo
fecha_max = df_filtrado.groupby('Claart')['Fecmovinv'].max()

# Convertir a formato DD/MM/YY
fecha_max = fecha_max.dt.strftime('%d/%m/%y').to_dict()

# Asignar fecha máxima en dataframe de artículos
df_articulos['FecUltven'] = df_articulos['Claart'].map(fecha_max).fillna(df_articulos['FecUltven'])

# 1.3: Actualizar Fecultven en Clientes

# Leer archivos CSV
df_clientes = pd.read_csv(DATA_DIR / "Clientes.csv", encoding="latin1")

# Eliminar filas con fecha de última venta nula
df_clientes = df_clientes.dropna(subset=["Fecultven"])

# 1.4: Actualizar Fecultcom en Proveedores

# Leer archivos CSV
df_proveedores = pd.read_csv(DATA_DIR / "Proveedores.csv", encoding="latin1")

# Convertir columnas de fecha a datetime
df_prof_temp = df_prof.copy()
df_prof_temp["Fecfac"] = pd.to_datetime(df_prof_temp["Fecfac"], format="%d/%m/%y")
df_proveedores["Fecultcom"] = pd.to_datetime(df_proveedores["Fecultcom"], format="%d/%m/%y")

# Obtener fecha máxima de factura por proveedor
fecha_mas_reciente = df_prof_temp.groupby("Clapro")["Fecfac"].max().reset_index()

# Unir dataframes y llenar fecha última compra con fecha máxima
df_proveedores = df_proveedores.merge(fecha_mas_reciente, on="Clapro", how="left")
df_proveedores["Fecultcom"] = df_proveedores["Fecultcom"].fillna(df_proveedores["Fecfac"])

# Eliminar columna utilizada para llenado
df_proveedores.drop("Fecfac", axis=1, inplace=True)

# Formatear fechas a string
df_proveedores["Fecultcom"] = df_proveedores["Fecultcom"].dt.strftime("%d/%m/%y")

# Eliminar filas con fecha nula
df_proveedores = df_proveedores.dropna(subset=["Fecultcom"])

# 2.1: Descomponer fechas en Artículos

# Convertir columnas de fecha a datetime
df_articulos['FecUltCom'] = pd.to_datetime(df_articulos['FecUltCom'], format="%d/%m/%y")

# Separar fecha última compra en día, mes y año
df_articulos.insert(df_articulos.columns.get_loc('FecUltCom') + 1, 'FUCDia', df_articulos['FecUltCom'].dt.day)
df_articulos.insert(df_articulos.columns.get_loc('FUCDia') + 1, 'FUCMes', df_articulos['FecUltCom'].dt.month)
df_articulos.insert(df_articulos.columns.get_loc('FUCMes') + 1, 'FUCAño', df_articulos['FecUltCom'].dt.year)

# Convertir fecha última compra a string 
df_articulos["FecUltCom"] = df_articulos["FecUltCom"].dt.strftime("%d/%m/%y")

# Repetir proceso para fecha última venta
df_articulos['FecUltven'] = pd.to_datetime(df_articulos['FecUltven'], format="%d/%m/%y", errors='coerce')

df_articulos.insert(df_articulos.columns.get_loc('FecUltven') + 1, 'FUvDia', df_articulos['FecUltven'].dt.day)
df_articulos.insert(df_articulos.columns.get_loc('FUvDia') + 1, 'FUvMes', df_articulos['FecUltven'].dt.month)
df_articulos.insert(df_articulos.columns.get_loc('FUvMes') + 1, 'FUvAño', df_articulos['FecUltven'].dt.year)

df_articulos["FecUltven"] = df_articulos["FecUltven"].dt.strftime("%d/%m/%y")

# 2.2: Descomponer fechas en Clientes

# Convertir columna de fecha a datetime
df_clientes['Fecultven'] = pd.to_datetime(df_clientes['Fecultven'], format="%d/%m/%y")

# Separar fecha última venta en día, mes y año
df_clientes.insert(df_clientes.columns.get_loc('Fecultven') + 1, 'FuvDia', df_clientes['Fecultven'].dt.day)
df_clientes.insert(df_clientes.columns.get_loc('FuvDia') + 1, 'FuvMes', df_clientes['Fecultven'].dt.month)
df_clientes.insert(df_clientes.columns.get_loc('FuvMes') + 1, 'FuvAño', df_clientes['Fecultven'].dt.year)

# Convertir fecha última venta a string
df_clientes["Fecultven"] = df_clientes["Fecultven"].dt.strftime("%d/%m/%y")

# 2.3: Descomponer fechas en Proveedores

# Convertir columna de fecha a datetime 
df_proveedores['Fecultcom'] = pd.to_datetime(df_proveedores['Fecultcom'], format="%d/%m/%y")

# Separar fecha última compra en día, mes y año
df_proveedores.insert(df_proveedores.columns.get_loc('Fecultcom') + 1, 'FucDia', df_proveedores['Fecultcom'].dt.day)
df_proveedores.insert(df_proveedores.columns.get_loc('FucDia') + 1, 'FucMes', df_proveedores['Fecultcom'].dt.month)
df_proveedores.insert(df_proveedores.columns.get_loc('FucMes') + 1, 'FucAño', df_proveedores['Fecultcom'].dt.year)

# Convertir fecha última compra a string
df_proveedores["Fecultcom"] = df_proveedores["Fecultcom"].dt.strftime("%d/%m/%y") 

# Guardar archivos procesados
df_articulos.to_csv(OUTPUT_DIR / "Articulos_procesado.csv", index=False, encoding="latin1")
df_clientes.to_csv(OUTPUT_DIR / "Clientes_procesado.csv", index=False, encoding="latin1")
df_proveedores.to_csv(OUTPUT_DIR / "Proveedores_procesado.csv", index=False, encoding="latin1")