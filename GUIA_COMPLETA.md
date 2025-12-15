# 🚀 GUÍA COMPLETA - Sistema de Análisis de Inventario

## 📋 Índice
1. [Visión General](#visión-general)
2. [Instalación](#instalación)
3. [Uso Paso a Paso](#uso-paso-a-paso)
4. [Aplicación Web](#aplicación-web)
5. [Estructura del Proyecto](#estructura-del-proyecto)
6. [Preguntas Frecuentes](#preguntas-frecuentes)

---

## 🎯 Visión General

Sistema de Análisis de Inventario de 3 scripts Python + 1 aplicación web para calcular niveles óptimos de inventario.

### ¿Qué hace el sistema?

1. **Analiza movimientos** de inventario de los últimos 30 días
2. **Calcula** consumo promedio por artículo
3. **Determina** stock mínimo, máximo y de seguridad
4. **Genera** recomendaciones automáticas de compra
5. **Visualiza** resultados en una interfaz web interactiva

### Resultados

- 📊 Identifica artículos que necesitan compra urgente
- 📉 Detecta sobrestock para optimizar capital
- ✅ Determina niveles óptimos de inventario
- 🌐 Dashboard web para consultar y filtrar resultados

---

## 💻 Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes)

### Paso 1: Descargar el Proyecto

```bash
# Si descargaste el ZIP
unzip inventario-stock-analysis-COMPLETO.zip
cd inventario-stock-analysis

# O si clonaste desde GitHub
git clone https://github.com/EmmanuelChavezMtz/sistema-optimizacion-inventarios.git
cd inventario-stock-analysis
```

### Paso 2: Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- pandas (análisis de datos)
- numpy (cálculos numéricos)
- flask (aplicación web)
- flask-cors (CORS para API)

---

## 🔄 Uso Paso a Paso

### Opción A: Inicio Rápido (TODO EN UNO) 🚀

#### Linux/Mac:
```bash
./run.sh
```

#### Windows:
```bash
run.bat
```

Este script:
1. ✅ Instala dependencias
2. ✅ Genera datos de prueba
3. ✅ Ejecuta los 3 scripts de análisis
4. ✅ Inicia la aplicación web
5. ✅ Abre http://localhost:5000

---

### Opción B: Paso a Paso Manual

#### 1. Generar Datos de Prueba

```bash
# Datos base (6 archivos)
python scripts/generar_datos_ficticios.py

# Datos adicionales (10 archivos)
python scripts/generar_datos_script2.py
```

**Resultado:** 16 archivos CSV en `data/`

#### 2. Ejecutar Pipeline de Análisis

```bash
# Script 1: Preparar datos
python scripts/01_preparacion_datos.py

# Script 2: Consolidar movimientos
python scripts/02_consolidacion_movimientos.py

# Script 3: Calcular stock óptimo
python scripts/03_analisis_stock.py
```

**Resultado:** Archivo `output/Stock.csv` con recomendaciones

#### 3. Iniciar Aplicación Web

```bash
cd webapp
python app.py
```

**Resultado:** Servidor web en http://localhost:5000

---

## 🌐 Aplicación Web

### Acceso

**URL:** http://localhost:5000

**Credenciales:**
| Usuario | Contraseña |
|---------|------------|
| Usuario1 | 1234 |
| Usuario2 | 1234 |

### Funcionalidades

#### 🔍 Búsqueda
- Por código de artículo (Claart)
- Por descripción del producto
- Autocompletado inteligente

#### 🎨 Filtros
- **Todos**: Vista completa
- **Críticos**: Necesitan compra urgente (🔴)
- **Sobrestock**: Exceso de inventario (🟡)
- **Advertencia**: Por debajo de seguridad (🟣)
- **Óptimo**: Niveles ideales (⚪)

#### 📊 Dashboard
- Tabla interactiva con todos los artículos
- Indicadores visuales de color por estado
- Contadores en tiempo real por categoría
- Información detallada de stock

### Capturas de Pantalla

```
┌─────────────────────────────────────────────────────────┐
│ 🏠 Sistema de Análisis de Inventario                    │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ Indicador de colores:                                   │
│ 🔴 Existencia por debajo del Stock Mínimo               │
│ 🟡 Existencia por encima del Stock Máximo               │
│ 🟣 Existencia por debajo del Stock de Seguridad         │
│ ⚪ Stock Óptimo                                         │
│                                                         │
│ [Buscar...               ] 🔍 🏠                       │
│ [Filtrar por: Todos     ▼]                              │
│                                                         │
│ 🔴 10   🟡 37   🟣 0   ⚪ 15                          │
│                                                         │
├─────────────────────────────────────────────────────────┤
│ Claart   │ Descripción     │ Existencia │ Stock Min  │
├─────────────────────────────────────────────────────────┤
│ ART00001 │ Conector Cobre  │ 106        │ 476.0      │
│ ART00002 │ Llave Hierro    │ 99         │ 504.0      │
│ ...                                                     │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 Estructura del Proyecto

```
inventario-stock-analysis/
│
├── 📄 README.md              # Documentación principal
├── 📄 GUIA_COMPLETA.md       # Este archivo
├── 📄 requirements.txt       # Dependencias Python
├── 🔧 run.sh                 # Script inicio Linux/Mac
├── 🔧 run.bat                # Script inicio Windows
│
├── 📂 data/                  # Datos de entrada (16 CSVs)
│   ├── Articulos.csv
│   ├── Clientes.csv
│   ├── Proveedores.csv
│   ├── Prof.csv + Profd.csv
│   ├── Movinv.csv
│   ├── Clif.csv + Clifd.csv
│   ├── Clir.csv + Clird.csv
│   ├── clie.csv + clied.csv
│   ├── Clifa.csv + Clifad.csv
│   └── Clin.csv + Clind.csv
│
├── 📂 output/                # Resultados (10 archivos)
│   ├── Articulos_procesado.csv
│   ├── Clientes_procesado.csv
│   ├── Proveedores_procesado.csv
│   ├── Mer_*.csv (5 archivos)
│   ├── MerAll.csv
│   └── Stock.csv 🎯         # RESULTADO FINAL
│
├── 📂 scripts/               # Scripts de análisis
│   ├── generar_datos_ficticios.py
│   ├── generar_datos_script2.py
│   ├── 01_preparacion_datos.py
│   ├── 02_consolidacion_movimientos.py
│   └── 03_analisis_stock.py
│
└── 📂 webapp/                # Aplicación Web
    ├── app.py                # Servidor Flask
    ├── README.md             # Docs de la webapp
    ├── static/               # Recursos estáticos
    │   ├── css/
    │   ├── js/
    │   └── logo.png
    └── templates/            # Templates HTML
        ├── index.html
        └── login.html
```

---

## ❓ Preguntas Frecuentes

### ¿Cómo uso mis propios datos?

1. Reemplaza los archivos en `data/` con tus CSVs reales
2. Mantén la misma estructura de columnas
3. Usa formato de fecha DD/MM/YY
4. Usa encoding latin1
5. Ejecuta el pipeline normalmente

### ¿Cómo cambio el periodo de análisis?

Edita `scripts/02_consolidacion_movimientos.py`, línea ~60:
```python
# Cambiar de 30 a X días
fecha_referencia = fecha_reciente - pd.Timedelta(days=30)
```

### ¿Cómo agrego más usuarios a la webapp?

Edita `webapp/app.py`, sección de usuarios:
```python
users = [
    {'username': 'nuevo_usuario', 'password': 'nueva_password'},
]
```

### ¿Puedo exportar los resultados?

Sí, el archivo `output/Stock.csv` se puede:
- Abrir en Excel
- Importar a bases de datos
- Procesar con otros scripts
- Compartir con el equipo

### ¿Funciona en producción?

Para producción:
1. Cambia `debug=False` en `webapp/app.py`
2. Usa un servidor WSGI (Gunicorn)
3. Configura HTTPS con nginx/Apache
4. Usa base de datos para usuarios
5. Implementa autenticación robusta

### ¿Cuántos artículos puede manejar?

El sistema puede manejar:
- ✅ 100-1,000 artículos: Excelente rendimiento
- ✅ 1,000-10,000 artículos: Buen rendimiento
- ⚠️ 10,000+ artículos: Optimizar consultas

### ¿Cómo actualizo los datos?

```bash
# Opción 1: Ejecutar pipeline completo
./run.sh

# Opción 2: Solo actualizar análisis
python scripts/01_preparacion_datos.py
python scripts/02_consolidacion_movimientos.py
python scripts/03_analisis_stock.py

# Luego reiniciar webapp
```

---

## 🎯 Casos de Uso

### 1. Análisis Diario
```bash
# Automatizar con cron (Linux) o Task Scheduler (Windows)
0 6 * * * cd /path/to/proyecto && python scripts/03_analisis_stock.py
```

### 2. Reportes Semanales
```python
# Agregar al final de 03_analisis_stock.py
import smtplib
# Código para enviar email con resultados
```

### 3. Integración con ERP
```python
# Leer datos directamente de base de datos
import mysql.connector
# Conectar y extraer datos
```

---

## 🚀 Roadmap de Mejoras

Posibles expansiones futuras:

- [ ] Dashboard con gráficas (plotly/dash)
- [ ] Exportar reportes a Excel con formato
- [ ] Alertas automáticas por email
- [ ] Integración con sistemas ERP
- [ ] Predicción con Machine Learning
- [ ] App móvil (React Native)
- [ ] Historial de cambios de stock
- [ ] Múltiples almacenes
- [ ] Análisis ABC de inventario
- [ ] Reportes personalizados

---

## 📚 Recursos Adicionales

- **README.md** - Visión general del proyecto
- **webapp/README.md** - Documentación específica de la webapp
- **Comentarios en código** - Cada script está bien documentado
- **Scripts de ejemplo** - run.sh y run.bat

---

## 🏆 Resumen

### Lo que tienes ahora:

✅ **Sistema completo de análisis** de inventario  
✅ **3 scripts Python** profesionales y documentados  
✅ **Aplicación web** con dashboard interactivo  
✅ **Datos ficticios** para pruebas  
✅ **Documentación completa** para usuarios  
✅ **Scripts de inicio** para facilitar uso  
✅ **Código limpio** y mantenible  
✅ **Listo para GitHub** y producción  

---