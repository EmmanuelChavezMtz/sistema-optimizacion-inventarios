#!/bin/bash

# Script de Inicio Rápido - Aplicación Web
# =========================================
# Este script ejecuta todo el pipeline y luego inicia la aplicación web

echo "======================================================================"
echo "🚀 INICIO RÁPIDO - SISTEMA DE ANÁLISIS DE INVENTARIO"
echo "======================================================================"
echo ""

# Verificar si estamos en el directorio correcto
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: Ejecuta este script desde la raíz del proyecto"
    exit 1
fi

echo "📦 Paso 1: Verificando dependencias..."
pip install -q -r requirements.txt
echo "✓ Dependencias instaladas"
echo ""

echo "📊 Paso 2: Generando datos de prueba..."
python scripts/generar_datos_ficticios.py > /dev/null 2>&1
python scripts/generar_datos_script2.py > /dev/null 2>&1
echo "✓ Datos generados"
echo ""

echo "⚙️  Paso 3: Ejecutando pipeline de análisis..."
python scripts/01_preparacion_datos.py > /dev/null 2>&1
echo "   ✓ Script 1 completado"
python scripts/02_consolidacion_movimientos.py > /dev/null 2>&1
echo "   ✓ Script 2 completado"
python scripts/03_analisis_stock.py > /dev/null 2>&1
echo "   ✓ Script 3 completado"
echo ""

echo "🌐 Paso 4: Iniciando aplicación web..."
echo ""
echo "======================================================================"
echo "✓ PREPARACIÓN COMPLETA"
echo "======================================================================"
echo ""
echo "La aplicación web se iniciará en unos segundos..."
echo ""
echo "📍 URL: http://localhost:5000"
echo ""
echo "👤 Credenciales de acceso:"
echo "   Usuario: admin    | Password: admin123"
echo "   Usuario: usuario  | Password: usuario123"
echo ""
echo "💡 Presiona Ctrl+C para detener el servidor"
echo "======================================================================"
echo ""

# Iniciar aplicación Flask
cd webapp
python app.py
