# 🌐 Aplicación Web - Dashboard de Inventario

Interfaz web para visualizar y analizar los resultados del sistema de análisis de stock.

## ⚠️ Nota Importante - Prototipo de Demostración

Esta aplicación web es un prototipo de demostración creado únicamente para visualizar los resultados del análisis de inventario de forma interactiva. 
NO está diseñada para uso en producción y carece de características de seguridad esenciales.

### Limitaciones conocidas:
- ❌ No hay validación de entrada en formularios de login
- ❌ Contraseñas sin hash - almacenadas en texto plano
- ❌ Sin protección CSRF en formularios
- ❌ Sin límite de intentos de inicio de sesión
- ❌ Sin manejo robusto de errores en casos extremos
- ❌ Secret key hardcodeada en el código
- ❌ Sin sanitización de búsquedas - vulnerable a inyecciones
- ❌ Sin logging de actividad o auditoría
- ❌ Sin timeouts de sesión configurados
- ❌ Servidor de desarrollo - no apto para tráfico real

## Propósito:
Esta webapp sirve exclusivamente como interfaz visual para:

- Demostrar los resultados del sistema de análisis
- Facilitar la exploración de datos procesados
- Presentar el proyecto en un formato interactivo
- Validar que los cálculos son correctos

## 🎯 Características

- ✅ **Sistema de Login** - Autenticación básica de usuarios
- ✅ **Dashboard Interactivo** - Visualización de todos los artículos
- ✅ **Búsqueda Avanzada** - Por código o descripción con autocompletado
- ✅ **Filtros por Estado** - Críticos, sobrestock, advertencia, óptimo
- ✅ **Indicadores Visuales** - Código de colores según nivel de stock
- ✅ **Estadísticas en Tiempo Real** - Contadores por categoría
- ✅ **API REST** - Endpoint de estadísticas en JSON

## 🚀 Inicio Rápido

### Opción 1: Script Automático

#### Linux/Mac:
```bash
./run.sh
```

#### Windows:
```bash
run.bat
```

### Opción 2: Manual

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Generar datos (si aún no lo hiciste)
python scripts/generar_datos_ficticios.py
python scripts/generar_datos_script2.py

# 3. Ejecutar pipeline de análisis
python scripts/01_preparacion_datos.py
python scripts/02_consolidacion_movimientos.py
python scripts/03_analisis_stock.py

# 4. Iniciar aplicación web
cd webapp
python app.py
```

## 🔐 Acceso

### URL
```
http://localhost:5000
```

### Credenciales de Prueba
| Usuario | Contraseña |
|---------|------------|
| Usuario1 | 1234 |
| Usuario2 | 1234 |

## 📊 Indicadores de Color

La aplicación usa un sistema de colores para identificar rápidamente el estado del stock:

| Color | Estado | Significado |
|-------|--------|-------------|
| 🔴 Rojo | Crítico | Existencia < Stock Mínimo → **COMPRAR** |
| 🟡 Amarillo | Sobrestock | Existencia > Stock Máximo → **REDUCIR** |
| 🟣 Morado | Advertencia | Existencia < Stock Seguridad → **ATENCIÓN** |
| ⚪ Blanco | Óptimo | Stock en nivel ideal → **OK** |

## 🔍 Funcionalidades

### 1. Vista General
- Tabla completa de artículos
- Contadores por estado
- Indicadores visuales

### 2. Búsqueda
- Por código de artículo (Claart)
- Por descripción
- Autocompletado inteligente

### 3. Filtros
- **Todos**: Muestra todos los artículos
- **Stock Crítico**: Solo artículos que necesitan compra urgente
- **Sobrestock**: Artículos con exceso de inventario
- **Advertencia**: Stock por debajo del nivel de seguridad
- **Óptimo**: Stock en niveles ideales

### 4. API REST

#### Obtener Estadísticas
```bash
GET /stats
```

Respuesta JSON:
```json
{
  "total_articulos": 62,
  "criticos": 10,
  "sobrestock": 37,
  "advertencia": 0,
  "optimos": 15,
  "stock_minimo_promedio": 188.94,
  "stock_maximo_promedio": 377.88,
  "existencia_promedio": 498.16
}
```

## 📁 Estructura de Archivos

```
webapp/
├── app.py                    # Aplicación Flask principal
├── static/
│   ├── css/
│   │   ├── style.css        # Estilos principales
│   │   └── styles.css       # Estilos adicionales
│   ├── js/
│   │   └── autocomplete.js  # Funcionalidad de búsqueda
│   └── logo.png             # Logo de la empresa
└── templates/
    ├── index.html           # Dashboard principal
    └── login.html           # Página de login
```

## ⚙️ Configuración

### Cambiar Puerto
Edita `app.py`, línea final:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Cambia 5000 por tu puerto
```

### Agregar Usuarios
Edita `app.py`, sección de usuarios:
```python
users = [
    {'username': 'nuevo_usuario', 'password': 'nueva_password'},
]
```

⚠️ **Nota de Seguridad**: En producción, usa contraseñas hasheadas y una base de datos real.

### Cambiar Secret Key
Edita `app.py`:
```python
app.secret_key = 'tu_secret_key_segura_aqui'
```

## 🛠️ Personalización

### Modificar Colores
Edita `static/css/style.css`:
```css
.below-min { background-color: #d34240; }    /* Rojo */
.above-max { background-color: #fbc05d; }    /* Amarillo */
.below-security { background-color: #8f6277; } /* Morado */
.optimal { background-color: #fff; }          /* Blanco */
```

### Agregar Nuevas Columnas
1. Actualiza el template `templates/index.html`
2. Modifica el CSS en `static/css/style.css`
3. Ajusta la lógica en `app.py` si es necesario

## 📈 Datos Mostrados

La aplicación muestra las siguientes columnas:

| Columna | Descripción |
|---------|-------------|
| Claart | Código del artículo |
| Descripción | Nombre del producto |
| Existencia | Stock actual en almacén |
| Stock Mínimo | Nivel mínimo recomendado |
| Stock Máximo | Nivel máximo recomendado |
| Stock de Seguridad | Colchón de protección |
| Recomendación | Cantidad a comprar/reducir |

## 🔄 Actualizar Datos

Para actualizar los datos mostrados en la webapp:

```bash
# 1. Ejecuta de nuevo el pipeline
python scripts/01_preparacion_datos.py
python scripts/02_consolidacion_movimientos.py
python scripts/03_analisis_stock.py

# 2. Reinicia la aplicación web
# (Ctrl+C para detener, luego python app.py)
```

O simplemente ejecuta `run.sh` / `run.bat` de nuevo.

## 🐛 Solución de Problemas

### Error: "No se encontró Stock.csv"
**Solución**: Ejecuta primero los scripts de análisis:
```bash
python scripts/01_preparacion_datos.py
python scripts/02_consolidacion_movimientos.py
python scripts/03_analisis_stock.py
```

### Error: "Address already in use"
**Solución**: El puerto 5000 está ocupado. Opciones:
1. Detén la otra aplicación en ese puerto
2. Cambia el puerto en `app.py`

### La búsqueda no funciona
**Solución**: Verifica que jQuery esté cargando correctamente (requiere conexión a internet para CDN)

## 🚀 Producción

Para usar en producción:

1. **Cambia `debug=False`** en `app.py`
2. **Usa un servidor WSGI** como Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```
3. **Configura HTTPS** con un reverse proxy (nginx/Apache)
4. **Usa variables de entorno** para credenciales
5. **Implementa base de datos** para usuarios

## 📝 Notas

- La aplicación carga los datos al inicio y los mantiene en memoria
- Para refrescar datos, reinicia la aplicación
- El autocompletado requiere conexión a internet (jQuery UI CDN)
- Los estilos usan Font Awesome CDN para los íconos

## 🆘 Soporte

Si encuentras problemas:
1. Verifica que todos los archivos estén en su lugar
2. Revisa que los scripts de análisis se hayan ejecutado
3. Consulta los logs de la aplicación
4. Revisa el README principal del proyecto

---