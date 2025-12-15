"""
Generador de Datos Adicionales para Script 2
==============================================

Genera los archivos de movimientos de clientes necesarios para 
el Script 2 (Consolidación de Movimientos).

Archivos a generar:
- Clif.csv / Clifd.csv (Facturas de clientes)
- Clir.csv / Clird.csv (Remisiones)
- clie.csv / clied.csv (Notas de crédito entrega)
- Clifa.csv / Clifad.csv (Facturas anticipo)
- Clin.csv / Clind.csv (Notas de crédito)
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# Rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'

# Cargar datos existentes
df_articulos = pd.read_csv(DATA_DIR / 'Articulos.csv', encoding='latin1')
df_clientes = pd.read_csv(DATA_DIR / 'Clientes.csv', encoding='latin1')

# Parámetros
FECHA_INICIO = datetime(2024, 1, 1)
FECHA_FIN = datetime(2025, 12, 14)

# FUNCIONES AUXILIARES

def fecha_aleatoria(inicio, fin):
    """Genera fecha aleatoria en formato DD/MM/YY"""
    delta = fin - inicio
    random_days = random.randint(0, delta.days)
    fecha = inicio + timedelta(days=random_days)
    return fecha.strftime("%d/%m/%y")

def generar_numero_documento(prefijo, num):
    """Genera número de documento"""
    return f"{prefijo}{num:06d}"

# 1. FACTURAS DE CLIENTES (Clif + Clifd)
print("\n[1/5] Generando Facturas de Clientes (Clif + Clifd)...")

clif_data = []
clifd_data = []
numfac_counter = 1

# Generar 300 facturas de clientes
for _ in range(300):
    numfac = generar_numero_documento("FC", numfac_counter)
    clacli = random.choice(df_clientes['Clacli'].values)
    fecfac = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    
    factura = {
        'Numfac': numfac,
        'Clacli': clacli,
        'Fecfac': fecfac,
        'Total': 0,  # Se calculará después
        'Estado': 'yes',
        'Clacho': None if np.random.random() > 0.1 else 'CHOFER1',  # 90% sin chofer
        'Obs': '',
        'numuser': '0'
    }
    clif_data.append(factura)
    
    # Generar detalles (2-8 artículos por factura)
    num_items = random.randint(2, 8)
    total = 0
    
    for _ in range(num_items):
        claart = random.choice(df_articulos['Claart'].values)
        cant = np.random.randint(1, 20)
        
        # Obtener precio del artículo
        precio = df_articulos.loc[df_articulos['Claart'] == claart, 'Precios'].values[0]
        subtotal = cant * precio
        total += subtotal
        
        detalle = {
            'Numfac': numfac,
            'Claart': claart,
            'Cant': cant,
            'Precio': precio,
            'Subtotal': round(subtotal, 2),
            'Estado': 'yes'
        }
        clifd_data.append(detalle)
    
    # Actualizar total en factura
    clif_data[-1]['Total'] = round(total, 2)
    numfac_counter += 1

df_clif = pd.DataFrame(clif_data)
df_clifd = pd.DataFrame(clifd_data)
print(f"   ✓ {len(df_clif)} facturas generadas")
print(f"   ✓ {len(df_clifd)} detalles de factura generados")

# 2. REMISIONES (Clir + Clird)
print("\n[2/5] Generando Remisiones (Clir + Clird)...")

clir_data = []
clird_data = []
numrem_counter = 1

# Generar 200 remisiones
for _ in range(200):
    numrem = generar_numero_documento("REM", numrem_counter)
    clacli = random.choice(df_clientes['Clacli'].values)
    fecrem = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    
    remision = {
        'Numrem': numrem,
        'Clacli': clacli,
        'Fecrem': fecrem,
        'Total': 0,
        'Estado': 'yes',
        'Obs': '',
        'numuser': '0'
    }
    clir_data.append(remision)
    
    # Generar detalles (1-5 artículos por remisión)
    num_items = random.randint(1, 5)
    total = 0
    
    for _ in range(num_items):
        claart = random.choice(df_articulos['Claart'].values)
        cant = np.random.randint(1, 15)
        precio = df_articulos.loc[df_articulos['Claart'] == claart, 'Precios'].values[0]
        subtotal = cant * precio
        total += subtotal
        
        detalle = {
            'Numrem': numrem,
            'Claart': claart,
            'Cant': cant,
            'Precio': precio,
            'Subtotal': round(subtotal, 2),
            'Estado': 'yes'
        }
        clird_data.append(detalle)
    
    clir_data[-1]['Total'] = round(total, 2)
    numrem_counter += 1

df_clir = pd.DataFrame(clir_data)
df_clird = pd.DataFrame(clird_data)
print(f"   ✓ {len(df_clir)} remisiones generadas")
print(f"   ✓ {len(df_clird)} detalles de remisión generados")

# 3. NOTAS DE CRÉDITO ENTREGA (clie + clied)
print("\n[3/5] Generando Notas de Crédito Entrega (clie + clied)...")

clie_data = []
clied_data = []
nummov_counter = 1

# Generar 100 notas de crédito entrega
for _ in range(100):
    nummov = generar_numero_documento("NCE", nummov_counter)
    clacli = random.choice(df_clientes['Clacli'].values)
    fecncre = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    
    nota = {
        'Nummov': nummov,
        'Clacli': clacli,
        'Fecncre': fecncre,
        'Total': 0,
        'Estado': 'yes',
        'Obs': '',
        'numuser': '0'
    }
    clie_data.append(nota)
    
    # Generar detalles
    num_items = random.randint(1, 4)
    total = 0
    
    for _ in range(num_items):
        claart = random.choice(df_articulos['Claart'].values)
        cant = np.random.randint(1, 10)
        precio = df_articulos.loc[df_articulos['Claart'] == claart, 'Precios'].values[0]
        subtotal = cant * precio
        total += subtotal
        
        detalle = {
            'Nummov': nummov,
            'Claart': claart,
            'Cant': cant,
            'Precio': precio,
            'Subtotal': round(subtotal, 2),
            'Estado': 'yes'
        }
        clied_data.append(detalle)
    
    clie_data[-1]['Total'] = round(total, 2)
    nummov_counter += 1

df_clie = pd.DataFrame(clie_data)
df_clied = pd.DataFrame(clied_data)
print(f"   ✓ {len(df_clie)} notas de crédito entrega generadas")
print(f"   ✓ {len(df_clied)} detalles generados")

# 4. FACTURAS ANTICIPO (Clifa + Clifad)
print("\n[4/5] Generando Facturas Anticipo (Clifa + Clifad)...")

clifa_data = []
clifad_data = []
numfac_ant_counter = 1

# Generar 80 facturas anticipo
for _ in range(80):
    numfac = generar_numero_documento("FA", numfac_ant_counter)
    clacli = random.choice(df_clientes['Clacli'].values)
    fecfac = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    
    factura = {
        'Numfac': numfac,
        'Clacli': clacli,
        'Fecfac': fecfac,
        'Total': 0,
        'Estado': 'yes',
        'Clacho': None,
        'Obs': '',
        'numuser': '0'
    }
    clifa_data.append(factura)
    
    # Generar detalles
    num_items = random.randint(1, 5)
    total = 0
    
    for _ in range(num_items):
        claart = random.choice(df_articulos['Claart'].values)
        cant = np.random.randint(1, 12)
        precio = df_articulos.loc[df_articulos['Claart'] == claart, 'Precios'].values[0]
        subtotal = cant * precio
        total += subtotal
        
        detalle = {
            'Numfac': numfac,
            'Claart': claart,
            'Cant': cant,
            'Precio': precio,
            'Subtotal': round(subtotal, 2),
            'Estado': 'yes'
        }
        clifad_data.append(detalle)
    
    clifa_data[-1]['Total'] = round(total, 2)
    numfac_ant_counter += 1

df_clifa = pd.DataFrame(clifa_data)
df_clifad = pd.DataFrame(clifad_data)
print(f"   ✓ {len(df_clifa)} facturas anticipo generadas")
print(f"   ✓ {len(df_clifad)} detalles generados")

# 5. NOTAS DE CRÉDITO (Clin + Clind)
print("\n[5/5] Generando Notas de Crédito (Clin + Clind)...")

clin_data = []
clind_data = []
nncre_counter = 1

# Generar 60 notas de crédito
for _ in range(60):
    nncre = generar_numero_documento("NC", nncre_counter)
    clacli = random.choice(df_clientes['Clacli'].values)
    fecncre = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    
    nota = {
        'Nncre': nncre,
        'Clacli': clacli,
        'Fecncre': fecncre,
        'Total': 0,
        'Estado': 'yes',
        'Obs': '',
        'numuser': '0'
    }
    clin_data.append(nota)
    
    # Generar detalles
    num_items = random.randint(1, 3)
    total = 0
    
    for _ in range(num_items):
        claart = random.choice(df_articulos['Claart'].values)
        cant = np.random.randint(1, 8)
        precio = df_articulos.loc[df_articulos['Claart'] == claart, 'Precios'].values[0]
        subtotal = cant * precio
        total += subtotal
        
        detalle = {
            'Nncre': nncre,
            'Claart': claart,
            'Cant': cant,
            'Precio': precio,
            'Subtotal': round(subtotal, 2),
            'Estado': 'yes'
        }
        clind_data.append(detalle)
    
    clin_data[-1]['Total'] = round(total, 2)
    nncre_counter += 1

df_clin = pd.DataFrame(clin_data)
df_clind = pd.DataFrame(clind_data)
print(f"   ✓ {len(df_clin)} notas de crédito generadas")
print(f"   ✓ {len(df_clind)} detalles generados")

# GUARDAR ARCHIVOS CSV
print("\n[6/6] Guardando archivos CSV...")

archivos = {
    'Clif.csv': df_clif,
    'Clifd.csv': df_clifd,
    'Clir.csv': df_clir,
    'Clird.csv': df_clird,
    'clie.csv': df_clie,
    'clied.csv': df_clied,
    'Clifa.csv': df_clifa,
    'Clifad.csv': df_clifad,
    'Clin.csv': df_clin,
    'Clind.csv': df_clind
}

for nombre, df in archivos.items():
    ruta = DATA_DIR / nombre
    df.to_csv(ruta, index=False, encoding='latin1')
    print(f"   ✓ {nombre} guardado ({len(df)} registros)")

print(f"\nArchivos guardados en: {DATA_DIR}")