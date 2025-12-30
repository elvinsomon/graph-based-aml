# Experimento 01: Manual Feature Engineering (Configuración Default de AMLSim)

## Descripción

Este experimento corresponde a la **Fase 1** del proyecto de detección de fraude en redes bancarias. Utilizamos datos sintéticos generados por AMLSim con configuración por defecto para:

1. Construir un grafo de transacciones bancarias
2. Extraer features manuales basados en teoría de grafos
3. Entrenar modelos de ML tradicionales (Random Forest, XGBoost, LightGBM)
4. Establecer un baseline de performance para comparar con enfoques más avanzados

## Estructura del Directorio

```
.
├── data/
│   ├── raw/                        # Datos originales de AMLSim
│   │   ├── transactions.csv        # Todas las transacciones
│   │   ├── accounts.csv            # Información de cuentas
│   │   ├── alert_accounts.csv      # Cuentas fraudulentas (labels)
│   │   └── alert_transactions.csv  # Transacciones sospechosas
│   ├── processed/
│   │   └── features_manual.csv     # Features extraídos + labels
│   └── graphs/
│       └── transaction_graph.gpickle  # Grafo NetworkX serializado
├── notebooks/
│   ├── 01_EDA.ipynb                # Análisis exploratorio inicial
│   ├── 02_Exploratory_Analysis.ipynb
│   ├── 03_Manual_Features_Analysis.ipynb  # Análisis de features y modelos
│   └── outputs/
│       └── eda_statistics_summary.csv
├── src/
│   ├── build_graph.py              # Construcción del grafo
│   ├── extract_features.py         # Extracción de features manuales
│   └── train_baseline.py           # Entrenamiento de modelos
├── models/
│   └── baseline/
│       ├── random_forest.pkl
│       ├── xgboost.pkl
│       ├── lightgbm.pkl
│       └── scaler.pkl
├── results/
│   ├── baseline_metrics.csv        # Métricas de todos los modelos
│   └── figures/
└── README.md (este archivo)
```

## Pipeline de Ejecución

### Requisitos Previos

```bash
# Asegúrate de tener instaladas las dependencias necesarias
pip install pandas numpy networkx scikit-learn xgboost lightgbm matplotlib seaborn tqdm
```

### Pasos para Reproducir el Experimento

#### 1. Construir el Grafo de Transacciones

```bash
cd "experiments/01 - Exploratory (Sim Defaul Data)"
python src/build_graph.py
```

**Salida:** `data/graphs/transaction_graph.gpickle`

Este script:
- Lee `transactions.csv`
- Construye un grafo dirigido ponderado (DiGraph)
- Nodos = cuentas bancarias
- Aristas = transacciones (dirección: origen → beneficiario)
- Pesos = monto de transacción agregado

#### 2. Extraer Features Manuales

```bash
python src/extract_features.py
```

**Salida:** `data/processed/features_manual.csv`

Features extraídos:
- **De red básicos:** in_degree, out_degree, total_degree
- **Centralidades:** degree_centrality, betweenness_centrality, closeness_centrality, eigenvector_centrality
- **Clustering:** clustering_coefficient
- **Transaccionales:** total_amount_in/out, avg_amount_in/out, max/min_amount, tx_count
- **Labels:** is_fraud (0 = normal, 1 = fraude)

#### 3. Entrenar Modelos Baseline

```bash
python src/train_baseline.py
```

**Salidas:**
- `models/baseline/*.pkl` (modelos entrenados)
- `results/baseline_metrics.csv` (métricas de evaluación)

Modelos entrenados:
- **Random Forest** (class_weight='balanced')
- **XGBoost** (scale_pos_weight ajustado)
- **LightGBM** (class_weight='balanced')

Métricas evaluadas:
- F1 Score
- Precision
- Recall
- ROC AUC
- PR AUC (Precision-Recall AUC)

#### 4. Analizar Resultados

Abre el notebook de análisis:

```bash
jupyter notebook notebooks/03_Manual_Features_Analysis.ipynb
```

Este notebook incluye:
- Distribución de features (normal vs fraude)
- Correlaciones entre features
- Comparación de métricas entre modelos
- Feature importance
- Visualizaciones

## Características del Dataset

- **Transacciones:** ~121,457
- **Cuentas:** ~1,446
- **Transacciones fraudulentas (SAR):** ~65 (0.05%)
- **Cuentas involucradas en fraude:** ~73 (5.05%)
- **Rango temporal:** 2017-01-01 a 2018-12-21
- **Tipos de alertas:** fan_in, fan_out, cycle

**Desbalanceo de clases:** El dataset es altamente desbalanceado (~95% normal, ~5% fraude). Los modelos utilizan técnicas para manejar esto:
- Class weights balanceados
- Métricas apropiadas (F1, PR AUC)

## Resultados Esperados

Según el plan del proyecto, los objetivos de performance para esta fase son:

- **F1 Score:** > 0.70
- **Precision:** Maximizar para minimizar falsos positivos
- **Recall:** Balance entre detectar fraude y falsos positivos

Los resultados específicos se encuentran en:
- `results/baseline_metrics.csv`
- Notebook `03_Manual_Features_Analysis.ipynb`

## Enfoque Metodológico

Este experimento sigue el approach del **Lab01** de clase (`docs/class-samples/Lab01/blogs.ipynb`):

1. Construir grafo desde datos tabulares
2. Extraer métricas de red como features vectoriales
3. Entrenar clasificadores tradicionales con estos features
4. Evaluar con métricas apropiadas para datos desbalanceados

La diferencia principal es el dominio: en lugar de clasificar blogs por orientación política, clasificamos cuentas bancarias por comportamiento fraudulento.

## Limitaciones y Próximos Pasos

### Limitaciones de Features Manuales:
- Requiere conocimiento experto del dominio
- Puede no capturar patrones complejos
- Features independientes (no contexto estructural completo)

### Próximos Experimentos:
- **Fase 2:** Node embeddings (Node2Vec, DeepWalk)
- **Fase 3:** Graph Neural Networks (GCN, GraphSAGE, GAT)

Estos enfoques deberían capturar mejor la estructura del grafo y mejorar la detección de patrones de fraude.

## Referencias

- **AMLSim:** Suzumura et al. (2021) - Anti-Money Laundering Simulator
- **Features de grafos:** Newman (2018) - Networks: An Introduction
- **Class imbalance:** He & Garcia (2009) - Learning from Imbalanced Data
- **Approach metodológico:** Lab01 del curso TSCD

## Autor

Elvin Somón
Master en Lógica, Computación e Inteligencia Artificial
Universidad de Sevilla
Diciembre 2025

---

**Nota:** Este directorio es autocontenido. Todos los datos, código, notebooks y resultados están aquí para facilitar la reproducibilidad del experimento.
