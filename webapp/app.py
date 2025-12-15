# Importar librerías
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_cors import CORS
import pandas as pd
from pathlib import Path

# Configurar rutas
BASE_DIR = Path(__file__).parent.parent
OUTPUT_DIR = BASE_DIR / 'output'
STOCK_FILE = OUTPUT_DIR / 'Stock.csv'

# Configurar la aplicación Flask
app = Flask(__name__)
app.secret_key = 'secret_key'  
CORS(app)

# Leer el archivo CSV y agregar una columna de estado al DataFrame
df = pd.read_csv(STOCK_FILE, encoding="latin1")
    
def get_status(row):
    # Definir el estado según las condiciones
    if row['Existencia'] < row['Stock Minimo']:
        return 'below-min'
    elif row['Existencia'] > row['Stock Maximo']:
        return 'above-max'
    elif row['Existencia'] < row['Stock de Seguridad']:
        return 'below-security'
    elif row['Stock Minimo'] <= row['Existencia'] <= row['Stock Maximo']:
        return 'optimal'
    else:
        return ''

df['status'] = df.apply(get_status, axis=1)

# Definir usuarios para la autenticación
users = [
    {'username': 'Usuario1', 'password': '1234'},
    {'username': 'Usuario2', 'password': '1234'},
]

# Ruta para manejar el inicio de sesión
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Verificar las credenciales del usuario
        for user in users:
            if user['username'] == username and user['password'] == password:
                session['logged_in'] = True
                return redirect(url_for('index'))

        return render_template('login.html', error='Credenciales incorrectas')

    return render_template('login.html', error=None)

# Función para verificar si el usuario ha iniciado sesión
def is_logged_in():
    return session.get('logged_in')

# Ruta principal
@app.route('/')
def index():
    # Redireccionar al inicio de sesión si no se ha iniciado sesión
    if not is_logged_in():
        return redirect(url_for('login'))

    # Preparar datos para mostrar en la plantilla
    autocomplete_data = df[['Claart', 'Descripción']].to_dict(orient='records')

    df_display = df.copy()
    # Redondear columnas para presentación
    df_display['Existencia'] = df_display['Existencia'].round(2)
    df_display['Stock Minimo'] = df_display['Stock Minimo'].round(2)
    df_display['Stock Maximo'] = df_display['Stock Maximo'].round(2)
    df_display['Stock de Seguridad'] = df_display['Stock de Seguridad'].round(2)
    df_display['Recomendacion'] = df_display['Recomendacion'].round(2)

    # Contar el total de elementos en cada categoría de estado
    total_below_min = df_display[df_display['status'] == 'below-min'].shape[0]
    total_above_max = df_display[df_display['status'] == 'above-max'].shape[0]
    total_below_security = df_display[df_display['status'] == 'below-security'].shape[0]
    total_optimal = df_display[df_display['status'] == 'optimal'].shape[0]

    return render_template('index.html', data=df_display.to_dict(orient='records'),
                       autocomplete_data=autocomplete_data,
                       total_below_min=total_below_min,
                       total_above_max=total_above_max,
                       total_below_security=total_below_security,
                       total_optimal=total_optimal)

# Ruta para manejar la búsqueda de elementos
@app.route('/search', methods=['POST'])
def search():
    # Obtener término de búsqueda y categoría de filtro
    search_term = request.form['search_term']
    filter_category = request.form['filter_category']

    # Redireccionar al inicio si no hay término de búsqueda ni categoría de filtro
    if not search_term and not filter_category:
        return redirect(url_for('index'))

    df_display = df.copy()
    # Redondear columnas para presentación
    df_display['Existencia'] = df_display['Existencia'].round(2)
    df_display['Stock Minimo'] = df_display['Stock Minimo'].round(2)
    df_display['Stock Maximo'] = df_display['Stock Maximo'].round(2)
    df_display['Stock de Seguridad'] = df_display['Stock de Seguridad'].round(2)
    df_display['Recomendacion'] = df_display['Recomendacion'].round(2)

    # Filtrar resultados según término de búsqueda
    filtered_results = df_display[(df_display['Claart'].str.contains(search_term, case=False)) |
                                  (df_display['Descripción'].str.contains(search_term, case=False))]

    # Aplicar filtro adicional si se selecciona una categoría
    if filter_category:
        if filter_category == 'optimal':
            # Filtrar por Stock Óptimo adicionalmente
            filtered_results = filtered_results[(filtered_results['Existencia'] >= filtered_results['Stock Minimo']) &
                                                (filtered_results['Existencia'] <= filtered_results['Stock Maximo'])]
        else:
            # Filtrar por otras categorías
            filtered_results = filtered_results[filtered_results['status'] == filter_category]

    # Contar el total de elementos en cada categoría de estado
    total_below_min = filtered_results[filtered_results['status'] == 'below-min'].shape[0]
    total_above_max = filtered_results[filtered_results['status'] == 'above-max'].shape[0]
    total_below_security = filtered_results[filtered_results['status'] == 'below-security'].shape[0]
    total_optimal = filtered_results[filtered_results['status'] == 'optimal'].shape[0]

    autocomplete_data = df_display[['Claart', 'Descripción']].values.flatten().tolist()
    return render_template('index.html', data=filtered_results.to_dict(orient='records'),
                           autocomplete_data=autocomplete_data, selected_category=filter_category,
                           total_below_min=total_below_min,
                           total_above_max=total_above_max,
                           total_below_security=total_below_security,
                           total_optimal=total_optimal)

# Ruta para proporcionar datos de autocompletar
@app.route('/autocomplete', methods=['GET'])
def autocomplete():
    autocomplete_data = df[['Claart', 'Descripción']].values.flatten().tolist()
    return jsonify(autocomplete_data)

# Punto de entrada principal para ejecutar la aplicación Flask
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)