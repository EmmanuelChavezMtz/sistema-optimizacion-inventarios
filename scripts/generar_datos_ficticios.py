"""
Generador de Datos Ficticios para Sistema de Análisis de Inventario
====================================================================

Este script genera datos sintéticos que mantienen la estructura exacta
de los archivos originales del sistema de inventario.

Parámetros configurables:
- NUM_ARTICULOS: 100 artículos
- NUM_CLIENTES: 50 clientes
- NUM_PROVEEDORES: 10 proveedores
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
DATA_DIR.mkdir(exist_ok=True)

# Parámetros
NUM_ARTICULOS = 100
NUM_CLIENTES = 50
NUM_PROVEEDORES = 10
FECHA_INICIO = datetime(2024, 1, 1)
FECHA_FIN = datetime(2025, 12, 14)

# FUNCIONES AUXILIARES

def generar_codigo(prefijo, num):
    """Genera códigos únicos con formato específico"""
    return f"{prefijo}{str(num).zfill(5)}"

def fecha_aleatoria(inicio, fin):
    """Genera fecha aleatoria en formato DD/MM/YY"""
    delta = fin - inicio
    random_days = random.randint(0, delta.days)
    fecha = inicio + timedelta(days=random_days)
    return fecha.strftime("%d/%m/%y")

def generar_nombre_articulo():
    """Genera nombres de artículos ficticios"""
    categorias = ['Tornillo', 'Tuerca', 'Perno', 'Clavo', 'Arandela', 
                  'Cable', 'Tubo', 'Conector', 'Válvula', 'Sensor',
                  'Cemento', 'Arena', 'Grava', 'Pintura', 'Barniz',
                  'Martillo', 'Destornillador', 'Llave', 'Alicate', 'Sierra']
    materiales = ['Acero', 'Hierro', 'PVC', 'Cobre', 'Aluminio', 
                  'Plástico', 'Madera', 'Inoxidable']
    medidas = ['1/4"', '1/2"', '3/4"', '1"', '2"', '10mm', '20mm', '50mm',
               '100g', '500g', '1kg', '5kg']
    
    return f"{random.choice(categorias)} {random.choice(materiales)} {random.choice(medidas)}"

def generar_nombre_cliente():
    """Genera nombres de clientes ficticios"""
    nombres = ['Juan', 'María', 'Pedro', 'Ana', 'Luis', 'Carmen', 'José', 'Laura',
               'Carlos', 'Isabel', 'Miguel', 'Rosa', 'Antonio', 'Elena', 'Francisco']
    apellidos = ['García', 'Martínez', 'López', 'Hernández', 'González', 'Pérez',
                 'Rodríguez', 'Sánchez', 'Ramírez', 'Torres', 'Flores', 'Rivera']
    
    return f"{random.choice(nombres)} {random.choice(apellidos)}"

def generar_nombre_proveedor():
    """Genera nombres de proveedores ficticios"""
    prefijos = ['Distribuidora', 'Comercial', 'Importadora', 'Suministros', 'Materiales']
    sufijos = ['S.A.', 'S.R.L.', 'Ltda.', 'Corp.', 'Industrial']
    ciudades = ['Norte', 'Sur', 'Centro', 'Este', 'Oeste', 'Central', 'Nacional']
    
    return f"{random.choice(prefijos)} {random.choice(ciudades)} {random.choice(sufijos)}"

# 1. GENERAR ARTÍCULOS
print("\n[1/6] Generando Artículos...")

articulos_data = []
for i in range(NUM_ARTICULOS):
    claart = generar_codigo("ART", i + 1)
    
    # Generar datos básicos
    costo = round(np.random.uniform(10, 500), 2)
    precio = round(costo * np.random.uniform(1.3, 2.0), 2)
    existencia = np.random.randint(0, 1000)
    stock_min = np.random.randint(10, 100)
    stock_max = stock_min + np.random.randint(50, 200)
    
    # Fechas
    fec_alta = fecha_aleatoria(FECHA_INICIO, FECHA_FIN - timedelta(days=180))
    fec_ult_com = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    fec_ult_ven = fecha_aleatoria(FECHA_INICIO, FECHA_FIN) if np.random.random() > 0.1 else ""
    
    articulo = {
        'Claart': claart,
        'Desart': generar_nombre_articulo(),
        'iva': '16',
        'Costo': costo,
        'CosPro': costo,
        'Ex': existencia,
        'Min': stock_min,
        'Max': stock_max,
        'Clauni': random.choice(['1', '2', '5']),  # Unidad
        'Numcla': '0',
        'Clalin': '0',
        'Clapro': '',  # Se llenará después
        'imp2': '0',
        'Estado': 'yes',
        'DescMax': '0',
        'BarCode': '',
        'FecAltart': fec_alta,
        'FecUltCom': fec_ult_com,
        'FecUltven': fec_ult_ven,
        'AcuMon': '0',
        'Acucan': '0',
        'Peso': '0',
        'Precios': precio,
        'claubi': '0',
        'Equivale': '0',
        'poraum': '0',
        'descuenta': 'yes',
        'presenta': '',
        'obsart': '',
        'depto': 'no',
        'despa': 'no',
        'monfon': '0',
        'poruti': '0',
        'flete': '0',
        'fraccion': 'no',
        'feccam': '',
        'descuento': '0',
        'feccampre': '',
        'Volumen': '0',
        'barcja': '',
        'barpza': '',
        'unitar': '0',
        'barfar': '',
        'negar': 'no',
        'especial': 'no' if np.random.random() > 0.1 else 'yes',  # 90% no especial
        'claalt': '',
        'feccad': '',
        'ubicacion': '',
        'unaen': '',
        'fecbaj': '',
        'frical': 'no',
        'claproser': '',
        'claunidsat': 'H87',
        'clafam': '0',
        'pteorico': '0',
        'numuser': '0',
        'nusermod': '0',
        'objimp': '02'
    }
    
    articulos_data.append(articulo)

df_articulos = pd.DataFrame(articulos_data)
print(f"   ✓ {len(df_articulos)} artículos generados")

# 2. GENERAR PROVEEDORES
print("\n[2/6] Generando Proveedores...")

proveedores_data = []
for i in range(NUM_PROVEEDORES):
    clapro = generar_codigo("PROV", i + 1)
    
    proveedor = {
        'Clapro': clapro,
        'Nompro': generar_nombre_proveedor(),
        'Dompro': f"Calle {np.random.randint(1, 100)} #{np.random.randint(1, 500)}",
        'Telpro': f"{np.random.randint(1000000, 9999999)}",
        'Rfcpro': f"RFC{i:06d}XXX",
        'Fecultcom': fecha_aleatoria(FECHA_INICIO, FECHA_FIN),
        'Limcrepro': np.random.randint(5, 30),  # Días de crédito
        'Clazon': np.random.randint(7, 45),  # Días de zona/retraso
        'Salpro': '0',
        'Abopro': '0',
        'Estado': 'yes',
        'Obspro': '',
        'Email': f"contacto{i}@proveedor.com",
        'Cuenta': '',
        'claban': '',
        'clapais': 'MX',
        'codpos': f"{np.random.randint(10000, 99999)}",
        'numuser': '0'
    }
    
    proveedores_data.append(proveedor)

df_proveedores = pd.DataFrame(proveedores_data)
print(f"   ✓ {len(df_proveedores)} proveedores generados")

# Asignar proveedores a artículos
df_articulos['Clapro'] = np.random.choice(df_proveedores['Clapro'].values, size=len(df_articulos))

# 3. GENERAR CLIENTES
print("\n[3/6] Generando Clientes...")

clientes_data = []
for i in range(NUM_CLIENTES):
    clacli = generar_codigo("CLI", i + 1)
    
    cliente = {
        'Clacli': clacli,
        'Nomcli': generar_nombre_cliente(),
        'Domcli': f"Av. {np.random.randint(1, 50)} #{np.random.randint(100, 999)}",
        'Telcli': f"{np.random.randint(1000000, 9999999)}",
        'Rfccli': f"RFCC{i:05d}XXX",
        'Fecultven': fecha_aleatoria(FECHA_INICIO, FECHA_FIN),
        'Limcre': '0',
        'Salcli': '0',
        'Abocli': '0',
        'Estado': 'yes',
        'Obscli': '',
        'Email': f"cliente{i}@email.com",
        'codpos': f"{np.random.randint(10000, 99999)}",
        'numuser': '0'
    }
    
    clientes_data.append(cliente)

df_clientes = pd.DataFrame(clientes_data)
print(f"   ✓ {len(df_clientes)} clientes generados")

# 4. GENERAR FACTURAS DE PROVEEDOR (Prof y Profd)
print("\n[4/6] Generando Facturas de Proveedores...")

prof_data = []
profd_data = []
numfac_counter = 1

for _ in range(200):  # 200 facturas de proveedor
    numfac = f"FP{numfac_counter:06d}"
    clapro = random.choice(df_proveedores['Clapro'].values)
    fecfac = fecha_aleatoria(FECHA_INICIO, FECHA_FIN)
    
    factura = {
        'Numfac': numfac,
        'Clapro': clapro,
        'Fecfac': fecfac,
        'Total': 0,  # Se calculará después
        'Estado': 'yes',
        'Obs': '',
        'numuser': '0'
    }
    prof_data.append(factura)
    
    # Generar detalles (2-5 artículos por factura)
    num_items = random.randint(2, 5)
    total = 0
    
    for _ in range(num_items):
        claart = random.choice(df_articulos['Claart'].values)
        cant = np.random.randint(5, 50)
        
        # Obtener costo del artículo
        costo = df_articulos.loc[df_articulos['Claart'] == claart, 'Costo'].values[0]
        subtotal = cant * costo
        total += subtotal
        
        detalle = {
            'Numfac': numfac,
            'Claart': claart,
            'Cant': cant,
            'Precio': costo,
            'Subtotal': round(subtotal, 2)
        }
        profd_data.append(detalle)
    
    # Actualizar total en factura
    prof_data[-1]['Total'] = round(total, 2)
    numfac_counter += 1

df_prof = pd.DataFrame(prof_data)
df_profd = pd.DataFrame(profd_data)
print(f"   ✓ {len(df_prof)} facturas de proveedor generadas")
print(f"   ✓ {len(df_profd)} detalles de factura generados")

# 5. GENERAR MOVIMIENTOS DE INVENTARIO (Movinv) - Solo para 1.2
print("\n[5/6] Generando Movimientos de Inventario...")

movinv_data = []
for _ in range(500):  # 500 movimientos
    claart = random.choice(df_articulos['Claart'].values)
    tipmovinv = random.choice([100, 102, 111])  # Tipos de movimiento de venta
    
    movimiento = {
        'Tipmovinv': tipmovinv,
        'Claart': claart,
        'Fecmovinv': fecha_aleatoria(FECHA_INICIO, FECHA_FIN),
        'Costo': round(np.random.uniform(10, 500), 2),
        'Cant': np.random.randint(1, 20),
        'Clipro': random.choice(df_clientes['Clacli'].values),
        'Estado': 'yes',
        'Numdocinv': '1',
        'Nummovinv': str(_),
        'Numfac': '',
        'Ex': np.random.randint(0, 1000),
        'cola': str(np.random.randint(80000, 90000)),
        'Cospro': '0',
        'Numuser': '0',
        'hora': str(np.random.randint(30000, 60000)),
        'numped': '',
        'observa': '',
        'supuesto': '',
        'camion': '',
        'chofer': '',
        'otro': ''
    }
    movinv_data.append(movimiento)

df_movinv = pd.DataFrame(movinv_data)
print(f"   ✓ {len(df_movinv)} movimientos de inventario generados")

# 6. GUARDAR ARCHIVOS CSV
print("\n[6/6] Guardando archivos CSV...")

archivos = {
    'Articulos.csv': df_articulos,
    'Proveedores.csv': df_proveedores,
    'Clientes.csv': df_clientes,
    'Prof.csv': df_prof,
    'Profd.csv': df_profd,
    'Movinv.csv': df_movinv
}

for nombre, df in archivos.items():
    ruta = DATA_DIR / nombre
    df.to_csv(ruta, index=False, encoding='latin1')
    print(f"   ✓ {nombre} guardado ({len(df)} registros)")

print(f"\nArchivos guardados en: {DATA_DIR}")