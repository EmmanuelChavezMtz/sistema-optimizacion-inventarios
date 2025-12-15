# 📊 Sistema de Análisis de Inventario - Stock Mínimo/Máximo

Sistema automatizado para calcular niveles óptimos de stock (mínimo, máximo y de seguridad) basado en patrones de consumo histórico y tiempos de entrega de proveedores.

## 🎯 Objetivo

Optimizar la gestión de inventario mediante el cálculo automático de:
- **Stock Mínimo**: Cantidad necesaria para cubrir el tiempo de entrega habitual
- **Stock Máximo**: Cantidad óptima para evitar sobrestock
- **Stock de Seguridad**: Colchón de protección ante retrasos en entregas
- **Recomendación de Compra**: Sugerencias automáticas de reabastecimiento

## 📸 Vista Previa

![Dashboard de Inventario](screenshots/dashboard.png)

*Dashboard interactivo mostrando el estado del inventario*

## 📁 Estructura del Proyecto

```
inventario-stock-analysis/
├── README.md                          # Este archivo
├── requirements.txt                   # Dependencias Python
├── data/                             # Datos de entrada (CSV ficticios)
│   ├── Articulos.csv                 # Catálogo de productos
│   ├── Clientes.csv                  # Catálogo de clientes
│   ├── Proveedores.csv               # Catálogo de proveedores
│   ├── Prof.csv                      # Facturas de proveedores
│   ├── Profd.csv                     # Detalles de facturas
│   └── Movinv.csv                    # Movimientos de inventario
├── output/                           # Archivos procesados
│   ├── Articulos_procesado.csv       # Artículos con fechas descompuestas
│   ├── Clientes_procesado.csv        # Clientes procesados
│   ├── Proveedores_procesado.csv     # Proveedores procesados
│   ├── Mer_Clifd.csv                 # Movimientos consolidados (facturas)
│   ├── Mer_Clird.csv                 # Movimientos consolidados (remisiones)
│   ├── Mer_clied.csv                 # Movimientos consolidados (NC entrega)
│   ├── Mer_Clifad.csv                # Movimientos consolidados (fact. anticipo)
│   ├── Mer_Clind.csv                 # Movimientos consolidados (NC)
│   ├── MerAll.csv                    # Consolidación completa
│   └── Stock.csv                     # 🎯 Resultado final con recomendaciones
└── scripts/                          # Scripts de procesamiento
    ├── generar_datos_ficticios.py    # Generador de datos de prueba
    ├── 01_preparacion_datos.py       # Script 1: Actualizar y descomponer fechas
    ├── 02_consolidacion_movimientos.py  # Script 2: Consolidar movimientos
    └── 03_analisis_stock.py          # Script 3: Calcular stock óptimo
```

## 🚀 Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Paso 1: Clonar el repositorio
```bash
git clone https://github.com/EmmanuelChavezMtz/sistema-optimizacion-inventarios.git
cd inventario-stock-analysis
```

### Paso 2: Instalar dependencias
```bash
pip install -r requirements.txt
```

## 📊 Datos de Entrada

El sistema utiliza datos ficticios generados para demostración. En producción, estos archivos vendrían de tu sistema ERP/base de datos.

### Generar Datos Ficticios
```bash
python scripts/generar_datos_ficticios.py
```

Esto generará:
- 100 artículos
- 50 clientes
- 10 proveedores
- 200 facturas de proveedor
- 500 movimientos de inventario

### Formato de Fechas
- **Formato:** DD/MM/YY (ejemplo: "24/11/23")
- **Encoding:** latin1
- **Delimitador:** coma (,)

## 🔧 Uso

### Ejecución Paso por Paso

#### Script 1: Preparación de Datos
Actualiza fechas faltantes y descompone fechas en día/mes/año.

```bash
python scripts/01_preparacion_datos.py
```

**Procesa:**
- Actualiza FecUltCom (fecha última compra) en Artículos
- Actualiza FecUltven (fecha última venta) en Artículos
- Actualiza fechas en Clientes y Proveedores
- Descompone todas las fechas en columnas: Día, Mes, Año

**Genera:**
- `output/Articulos_procesado.csv`
- `output/Clientes_procesado.csv`
- `output/Proveedores_procesado.csv`

#### Script 2: Consolidación de Movimientos
Consolida ventas de diferentes tipos de documentos (facturas, remisiones, notas).

```bash
python scripts/02_consolidacion_movimientos.py
```

**Procesa:**
- Merge de facturas (Clifd + Clif)
- Merge de remisiones (Clird + Clir)
- Merge de notas de crédito (clied, Clifad, Clind)
- Filtra últimos 30 días
- Resta devoluciones del total vendido
- Obtiene proveedor más reciente de cada artículo

**Genera:**
- `output/Mer_*.csv` (archivos intermedios)
- `output/MerAll.csv` (consolidado final)

#### Script 3: Análisis de Stock
Calcula niveles óptimos de inventario.

```bash
python scripts/03_analisis_stock.py
```

**Calcula:**
```python
Consumo_Promedio = Cantidad_Vendida / Días_Totales
Entrega_Habitual = (Días_Crédito + Días_Zona) / 2
Stock_Mínimo = Entrega_Habitual × Consumo_Promedio
Stock_Máximo = Stock_Mínimo × 2
Stock_Seguridad = (Entrega_Retraso - Entrega_Habitual) × Consumo_Promedio
Recomendación = Diferencia entre Existencia actual y Stock óptimo
```

**Genera:**
- `output/Stock.csv` 🎯 (archivo final con recomendaciones)

### Ejecución Completa
```bash
# Generar datos de prueba
python scripts/generar_datos_ficticios.py

# Ejecutar pipeline completo
python scripts/01_preparacion_datos.py
python scripts/02_consolidacion_movimientos.py
python scripts/03_analisis_stock.py
```

## 📈 Archivo de Salida Final

El archivo `output/Stock.csv` contiene:

| Columna | Descripción |
|---------|-------------|
| `Claart` | Código del artículo |
| `Descripción` | Nombre del producto |
| `Existencia` | Stock actual |
| `Stock Minimo` | Nivel mínimo recomendado |
| `Stock Maximo` | Nivel máximo recomendado |
| `Stock de Seguridad` | Colchón de protección |
| `Recomendacion` | Cantidad a comprar (+ para comprar, - para reducir, 0 para OK) |

### Interpretación de Recomendaciones

- **Valor Positivo (+)**: Comprar esa cantidad (existencia < stock mínimo)
- **Valor Negativo (-)**: Sobrestock, considerar reducir (existencia > stock máximo)
- **Cero (0)**: Stock en niveles óptimos

## 🛠️ Tecnologías Utilizadas

- **Python 3.12**
- **pandas**: Manipulación de datos
- **numpy**: Cálculos numéricos

## 📝 Lógica del Negocio

### Periodo de Análisis
- Se analizan los **últimos 30 días** de movimientos
- Solo se consideran artículos con `especial = 'no'`

### Cálculos Clave

1. **Consumo Promedio Diario**
   ```
   = Cantidad total vendida / Días con movimiento
   ```

2. **Tiempo de Entrega Habitual**
   ```
   = (Días de crédito del proveedor + Días de zona) / 2
   ```

3. **Stock Mínimo**
   ```
   = Consumo promedio × Tiempo de entrega habitual
   ```
   *Cantidad necesaria para cubrir el periodo de reabastecimiento*

4. **Stock Máximo**
   ```
   = Stock mínimo × 2
   ```
   *Evita tener inventario excesivo*

5. **Stock de Seguridad**
   ```
   = (Tiempo máximo de retraso - Tiempo habitual) × Consumo promedio
   ```
   *Protección ante demoras*

## 🎓 Contexto del Proyecto

Este proyecto fue desarrollado como parte de un proyecto de residencias profesionales. Los datos originales provienen de un sistema ERP real pero han sido anonimizados y convertidos a datos ficticios para proteger la información sensible de la empresa.
Los logos, nombres de empresa y datos mostrados son ficticios y se utilizan únicamente con fines demostrativos.

## 📧 Contacto

Para preguntas o sugerencias sobre este proyecto, por favor abre un issue en GitHub.

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

---

**Nota**: Este README asume que ya se han ejecutado los tres scripts. Para el flujo completo de desarrollo, consulta la documentación en cada script.
