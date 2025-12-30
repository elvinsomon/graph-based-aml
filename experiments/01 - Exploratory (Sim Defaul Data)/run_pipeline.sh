#!/bin/bash

# Pipeline completo para el Experimento 01: Manual Feature Engineering
# Ejecuta todos los pasos en secuencia

set -e  # Exit on error

echo "======================================================================"
echo "EXPERIMENTO 01: MANUAL FEATURE ENGINEERING"
echo "======================================================================"
echo ""

# Cambiar al directorio del experimento
cd "$(dirname "$0")"

echo "Directorio de trabajo: $(pwd)"
echo ""

# Paso 1: Construir grafo
echo "======================================================================"
echo "PASO 1: CONSTRUYENDO GRAFO DE TRANSACCIONES"
echo "======================================================================"
python src/build_graph.py
echo ""

# Paso 2: Extraer features
echo "======================================================================"
echo "PASO 2: EXTRAYENDO FEATURES MANUALES"
echo "======================================================================"
python src/extract_features.py
echo ""

# Paso 3: Entrenar modelos
echo "======================================================================"
echo "PASO 3: ENTRENANDO MODELOS BASELINE"
echo "======================================================================"
python src/train_baseline.py
echo ""

# Resumen final
echo "======================================================================"
echo "PIPELINE COMPLETADO EXITOSAMENTE"
echo "======================================================================"
echo ""
echo "Resultados generados:"
echo "  - Grafo: data/graphs/transaction_graph.gpickle"
echo "  - Features: data/processed/features_manual.csv"
echo "  - Modelos: models/baseline/*.pkl"
echo "  - Métricas: results/baseline_metrics.csv"
echo ""
echo "Próximo paso:"
echo "  jupyter notebook notebooks/03_Manual_Features_Analysis.ipynb"
echo ""
