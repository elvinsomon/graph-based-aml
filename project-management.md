# Gestión del Proyecto - Detección de Fraude AML

## 📋 Información del Proyecto

**Título**: Detección de Fraude en Redes de Transacciones Bancarias usando Aprendizaje Relacional  
**Estudiante**: Elvin Somón Sánchez  
**Institución**: Universidad de Sevilla  
**Programa**: Máster en Lógica, Computación e Inteligencia Artificial  
**Asignatura**: Tratamiento de Sistemas Complejos y Datos  
**Profesor**: Pedro Almagro Blanco  
**Fecha Inicio**: Diciembre 2025  
**Duración Estimada**: 5 semanas (30 días laborables)  

---

## 🎯 Objetivos del Proyecto

### Objetivo General
Desarrollar y comparar tres aproximaciones de aprendizaje automático relacional para la detección de cuentas fraudulentas en redes de transacciones bancarias sintéticas.

### Objetivos Específicos
1. Implementar enfoque baseline con feature engineering manual
2. Desarrollar aproximación con node embeddings automáticos
3. Construir modelo Graph Neural Network end-to-end
4. Realizar análisis comparativo exhaustivo de las tres aproximaciones
5. Generar insights sobre trade-offs entre rendimiento, interpretabilidad y complejidad

---

## 📊 Planificación General

### Cronograma Macro

| Fase | Descripción | Duración | Período | Estado |
|------|-------------|----------|---------|--------|
| **Fase 0** | Preparación y EDA | 3 días | Días 1-3 (Semana 1) | � Completado |
| **Fase 1** | Baseline Manual | 5 días | Días 4-8 (Semanas 1-2) | ⚪ Pendiente |
| **Fase 2** | Node Embeddings | 5 días | Días 9-13 (Semanas 2-3) | ⚪ Pendiente |
| **Fase 3** | Graph GNN | 7 días | Días 14-20 (Semanas 3-4) | ⚪ Pendiente |
| **Fase 4** | Análisis Comparativo | 3 días | Días 21-23 (Semana 4) | ⚪ Pendiente |
| **Fase 5** | Documentación Final | 7 días | Días 24-30 (Semana 5) | ⚪ Pendiente |

**Total**: 5 semanas (30 días laborables)

**Leyenda de Estados**:
- 🟢 Completado
- 🟡 En progreso
- 🔴 Bloqueado
- ⚪ Pendiente

---

## 🔄 Fases Detalladas

## FASE 0: Preparación y Análisis Exploratorio

**Duración**: 3 días (Días 1-3, Semana 1)  
**Estado**: � Completado  
**Prioridad**: 🔴 Alta  

### Objetivos
- Configurar entorno de desarrollo
- Generar dataset con AMLSim
- Realizar análisis exploratorio de datos (EDA)
- Construir representación inicial del grafo
- Documentar características del dataset

### Tareas

#### Día 1: Setup Completo y Generación de Datos
- [x] Crear estructura de directorios del proyecto
- [x] Configurar entorno virtual (conda/venv)
- [ ] Instalar dependencias base (pandas, numpy, networkx)
- [ ] Instalar PyTorch y PyTorch Geometric
- [ ] Clonar e instalar AMLSim
- [ ] Configurar Jupyter notebooks
- [ ] Revisar documentación de AMLSim
- [ ] Configurar `conf.json` para AMLSim
  - Número de cuentas: ~100,000
  - Número de transacciones: ~1,000,000
  - Steps temporales: 720 (2 años simulados)
- [ ] Ejecutar simulación de AMLSim
- [ ] Verificar integridad de outputs

**Entregables Día 1**:
- ✅ Repositorio Git inicializado
- ✅ `requirements.txt` o `environment.yml`
- ⏳ Dataset crudo en `data/raw/`
- ⏳ Configuración AMLSim documentada

---

#### Día 2: EDA y Limpieza de Datos
- [x] Implementar data loader para CSVs de AMLSim
- [x] Validar integridad de datos (tipos, valores faltantes, outliers)
- [x] Limpieza inicial y normalización
- [x] Análisis estadístico descriptivo
  - Distribución de montos de transacciones
  - Frecuencia de tipos de transacciones
  - Distribución temporal de actividad
  - Balance de clases (normal vs. fraude)
- [x] Análisis de cuentas y patrones fraudulentos
- [x] Generar visualizaciones clave:
  - Histogramas de montos y frecuencias
  - Series temporales de actividad
  - Distribución de grados (in/out)
  - Heatmaps de correlaciones

**Entregables Día 2**:
- ✅ Script de preprocesamiento en notebook
- ✅ Datos procesados en el notebook
- ✅ Notebook `notebooks/01_Exploracion/EDA.ipynb`
- ✅ Reporte EDA con visualizaciones

---

#### Día 3: Construcción y Análisis del Grafo
- [x] Modelar red de transacciones como grafo dirigido con NetworkX
  - Nodos: Cuentas bancarias
  - Aristas: Transacciones (con pesos y atributos)
- [x] Calcular métricas básicas del grafo
  - Número de nodos y aristas, densidad
  - Componentes conexas
  - Distribución de grados
- [x] Análisis de centralidad
  - Degree, Betweenness, PageRank, Closeness centrality
- [x] Detectar comunidades (Louvain)
- [ ] Serializar grafo para uso posterior
- [x] Visualizaciones de la red
- [x] Documentar hallazgos iniciales

**Entregables Día 3**:
- ⏳ Módulo `src/data/graph_builder.py`
- ⏳ Grafo serializado en `data/graphs/transaction_graph.gpickle`
- ⏳ Reporte de métricas del grafo
- ⏳ Visualizaciones de la red

---

### Criterios de Éxito Fase 0
- ✅ Dataset de ~100K cuentas generado correctamente
- ✅ Datos limpios y validados
- ✅ EDA completo con visualizaciones
- ✅ Grafo construido con métricas calculadas
- ✅ Documentación de hallazgos iniciales

### Riesgos y Mitigaciones
| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| Problemas con instalación de AMLSim | Media | Alto | Usar Docker o máquina virtual |
| Dataset muy grande para memoria | Baja | Medio | Sampling estratégico |
| Grafos demasiado densos | Baja | Medio | Filtrar transacciones de bajo monto |

---

## FASE 1: Baseline con Feature Engineering Manual

**Duración**: 5 días (Días 4-8, Semanas 1-2)  
**Estado**: ⚪ Pendiente  
**Prioridad**: 🔴 Alta  

### Objetivos
- Diseñar features manualmente basadas en conocimiento de dominio
- Implementar y entrenar modelos ML tradicionales
- Establecer baseline de rendimiento
- Analizar importancia de features

### Tareas

#### Día 4: Diseño e Implementación de Features Manuales
- [ ] **Diseñar features de cuenta**
  - Saldo inicial, número total de transacciones (in/out)
  - Monto total y promedio transaccionado
  - Ratio transacciones entrantes/salientes
- [ ] **Diseñar features temporales**
  - Frecuencia de transacciones, patrones estacionales
  - Ráfagas de actividad, tiempo entre transacciones
- [ ] **Diseñar features de red/grafo**
  - Degree centrality (in/out), PageRank
  - Betweenness, clustering coefficient
- [ ] **Diseñar features de comportamiento**
  - Desviación del comportamiento normal
  - Participación en patrones sospechosos
- [ ] Implementar extracción de features
- [ ] Manejar valores faltantes y normalización

**Entregables Día 4**:
- ⏳ Módulo `src/features/manual_features.py`
- ⏳ Dataset con features en `data/processed/features_manual.csv`
- ⏳ Documentación de features

---

#### Días 5-6: Entrenamiento de Modelos Baseline
- [ ] Preparar datos para ML (encoding, scaling, class weights)
- [ ] **Random Forest**: Grid search hiperparámetros
- [ ] **XGBoost**: Grid search hiperparámetros  
- [ ] **LightGBM**: Grid search hiperparámetros
- [ ] **Logistic Regression**: Baseline simple
- [ ] Training con cross-validation
- [ ] Guardar mejores modelos

**Entregables Días 5-6**:
- ⏳ Script `03_train_baseline.py`
- ⏳ Modelos entrenados en `models/baseline/`
- ⏳ Log de experimentos con hiperparámetros

---

#### Días 7-8: Evaluación, Análisis y Documentación
- [ ] Evaluar en test set (Accuracy, Precision, Recall, F1, AUC-ROC, AUC-PR)
- [ ] Matrices de confusión
- [ ] Análisis de feature importance (SHAP, Permutation importance)
- [ ] Análisis de errores (FP, FN, casos difíciles)
- [ ] Comparación entre modelos
- [ ] Generar visualizaciones (ROC, PR curves, feature importance plots)
- [ ] Documentar features, hiperparámetros y resultados
- [ ] Identificar limitaciones del enfoque

**Entregables Días 7-8**:
- ⏳ Notebook `02_manual_features.ipynb`
- ⏳ Reporte de métricas y feature importance
- ⏳ Figuras en `results/visualizations/baseline/`
- ⏳ Documentación para informe

---

### Criterios de Éxito Fase 1
- ✅ Al menos 3 modelos ML entrenados y evaluados
- ✅ F1-score > 0.70 en test set
- ✅ Feature importance analizada y documentada
- ✅ Pipeline reproducible implementado

### Métricas Target
| Métrica | Target | Stretch Goal |
|---------|--------|--------------|
| F1-Score | > 0.70 | > 0.75 |
| Precision | > 0.72 | > 0.78 |
| Recall | > 0.68 | > 0.72 |
| AUC-ROC | > 0.80 | > 0.85 |

---

## FASE 2: Node Embeddings

**Duración**: 5 días (Días 9-13, Semanas 2-3)  
**Estado**: ⚪ Pendiente  
**Prioridad**: 🟠 Media-Alta  

### Objetivos
- Implementar algoritmos de node embeddings
- Generar representaciones vectoriales de cuentas
- Entrenar modelos ML sobre embeddings
- Comparar con baseline manual

### Tareas

#### Días 9-10: Implementación de Node Embeddings
- [ ] **Node2Vec**: Configurar hiperparámetros
  - Dimensiones: [64, 128]
  - Walk length: [20, 30]
  - Number of walks: [100, 200]
  - p (return): [0.5, 1, 2]
  - q (in-out): [0.5, 1, 2]
- [ ] Entrenar Node2Vec sobre el grafo
- [ ] **DeepWalk**: Configurar y entrenar (p=1, q=1)
- [ ] Generar embeddings para todas las cuentas
- [ ] Análisis de calidad de embeddings
  - Visualización con t-SNE/UMAP
  - Separabilidad de clases
  - Silhouette score
- [ ] Análisis de vecinos más cercanos

**Entregables Días 9-10**:
- ⏳ Módulo `src/models/embeddings.py`
- ⏳ Embeddings en `data/embeddings/node2vec_*.npy`
- ⏳ Embeddings DeepWalk
- ⏳ Visualizaciones t-SNE/UMAP

---

#### Días 11-12: Entrenamiento con Embeddings
- [ ] Preparar datasets con embeddings como features
- [ ] Entrenar modelos ML (Random Forest, XGBoost, LightGBM, LogReg)
- [ ] Grid search de hiperparámetros (más limitado que Fase 1)
- [ ] Evaluar en test set
- [ ] Comparar diferentes dimensionalidades de embeddings

**Entregables Días 11-12**:
- ⏳ Script `05_train_embeddings.py`
- ⏳ Modelos entrenados en `models/embeddings/`
- ⏳ Métricas de evaluación

---

#### Día 13: Comparación con Baseline y Documentación
- [ ] Comparar métricas con Fase 1
- [ ] Análisis estadístico de diferencias (tests de significancia)
- [ ] Generar tabla comparativa
- [ ] Identificar ventajas/desventajas de embeddings vs. manual
- [ ] Documentar hallazgos
- [ ] Generar visualizaciones comparativas

**Entregables Día 13**:
- ⏳ Notebook `03_node_embeddings.ipynb`
- ⏳ Tabla comparativa: Manual vs. Embeddings
- ⏳ Visualizaciones en `results/visualizations/embeddings/`
- ⏳ Análisis documentado

---

### Criterios de Éxito Fase 2
- ✅ Embeddings generados exitosamente
- ✅ Visualización muestra separabilidad
- ✅ F1-score > baseline manual
- ✅ Análisis comparativo documentado

### Métricas Target
| Métrica | Target | Stretch Goal |
|---------|--------|--------------|
| F1-Score | > 0.75 | > 0.82 |
| Mejora sobre baseline | +5% | +10% |

---

## FASE 3: Graph Neural Networks

**Duración**: 7 días (Días 14-20, Semanas 3-4)  
**Estado**: ⚪ Pendiente  
**Prioridad**: 🔴 Alta  

### Objetivos
- Diseñar e implementar arquitectura GNN
- Entrenar modelo end-to-end
- Interpretar predicciones
- Comparar con enfoques anteriores

### Tareas

#### Días 14-15: Preparación de Datos y Diseño de Arquitectura GNN
- [ ] Convertir NetworkX graph a PyTorch Geometric Data
- [ ] Definir node features (features manuales + features básicas)
- [ ] Definir edge features (monto, tipo, timestamp)
- [ ] Crear DataLoader para mini-batch training
- [ ] Implementar train/val/test splits en el grafo
- [ ] Decidir arquitectura GNN:
  - Tipo: GCN / GraphSAGE / GAT
  - Capas: 2-3
  - Hidden dims: [64, 128]
  - Dropout: 0.3-0.5
- [ ] Implementar modelo en PyTorch

**Entregables Días 14-15**:
- ⏳ Módulo `src/data/gnn_data_loader.py`
- ⏳ Dataset PyG en `data/graphs/pyg_data.pt`
- ⏳ Módulo `src/models/gnn.py`
- ⏳ Arquitectura documentada

---

#### Días 16-18: Entrenamiento del GNN
- [ ] Configurar training loop
  - Loss: Binary Cross-Entropy / Focal Loss
  - Optimizer: Adam (lr=0.001-0.01)
  - Weight decay: 1e-4
  - Epochs: 100-200 con early stopping
- [ ] Implementar logging (TensorBoard o simple)
- [ ] Checkpointing de mejores modelos
- [ ] Grid search básico de hiperparámetros (opcional)
  - Learning rate: [0.001, 0.01]
  - Hidden dims: [64, 128]
  - Dropout: [0.3, 0.5]
- [ ] Entrenar modelo principal

**Entregables Días 16-18**:
- ⏳ Script `06_train_gnn.py`
- ⏳ Modelo entrenado en `models/gnn/best_model.pt`
- ⏳ Training logs

---

#### Días 19-20: Evaluación, Interpretabilidad y Comparación
- [ ] Evaluar en test set (todas las métricas)
- [ ] Análisis de errores
- [ ] Implementar GNNExplainer para interpretabilidad
- [ ] Generar explicaciones para predicciones
- [ ] Visualizar subgrafos importantes
- [ ] Comparar con Fase 1 y 2 (tabla consolidada)
- [ ] Experimentar con variante alternativa si hay tiempo (GCN vs GraphSAGE)
- [ ] Documentar arquitectura, experimentos y resultados

**Entregables Días 19-20**:
- ⏳ Script `07_evaluate_gnn.py`
- ⏳ Notebook `04_graph_neural_networks.ipynb`
- ⏳ Reporte de evaluación
- ⏳ Análisis de interpretabilidad
- ⏳ Tabla comparativa: Manual vs. Embeddings vs. GNN

---

### Criterios de Éxito Fase 3
- ✅ GNN entrenado exitosamente
- ✅ F1-score > enfoques anteriores
- ✅ Interpretabilidad implementada
- ✅ Análisis comparativo completo

### Métricas Target
| Métrica | Target | Stretch Goal |
|---------|--------|--------------|
| F1-Score | > 0.82 | > 0.90 |
| Mejora sobre embeddings | +5% | +10% |
| AUC-ROC | > 0.90 | > 0.95 |

---

## FASE 4: Análisis Comparativo

**Duración**: 3 días (Días 21-23, Semana 4)  
**Estado**: ⚪ Pendiente  
**Prioridad**: 🟠 Media  

### Objetivos
- Consolidar todos los resultados
- Realizar análisis comparativo exhaustivo
- Identificar trade-offs
- Generar insights finales

### Tareas

#### Día 21: Consolidación de Resultados
- [ ] Recopilar todas las métricas de las 3 fases
- [ ] Crear tabla comparativa unificada (F1, Precision, Recall, AUC-ROC, AUC-PR)
- [ ] Análisis estadístico de diferencias
  - Tests de significancia (si aplica)
  - Intervalos de confianza
- [ ] Comparar tiempos de entrenamiento e inferencia
- [ ] Comparar uso de recursos (memoria, compute)

**Entregables Día 21**:
- ⏳ Tabla consolidada en formato CSV/Excel
- ⏳ Análisis estadístico preliminar

---

#### Día 22: Análisis de Trade-offs y Visualizaciones
- [ ] Analizar trade-offs clave:
  - Rendimiento vs. Interpretabilidad
  - Complejidad vs. Rendimiento
  - Tiempo de entrenamiento vs. Rendimiento
- [ ] Generar visualizaciones comparativas
  - ROC curves superpuestas
  - PR curves superpuestas
  - Gráficos de radar
  - Heatmaps comparativos
- [ ] Identificar casos de uso por aproximación
- [ ] Preparar demo interactivo (opcional)

**Entregables Día 22**:
- ⏳ Análisis de trade-offs documentado
- ⏳ Visualizaciones en `results/visualizations/comparison/`
- ⏳ Script/notebook demo (opcional)

---

#### Día 23: Generación de Insights y Documentación
- [ ] Sintetizar hallazgos clave del análisis comparativo
- [ ] Identificar limitaciones de cada enfoque
- [ ] Generar recomendaciones por escenario de uso
- [ ] Discusión de implicaciones prácticas
- [ ] Sugerencias para trabajo futuro
- [ ] Consolidar documento de insights para informe

**Entregables Día 23**:
- ⏳ Notebook `05_comparative_analysis.ipynb`
- ⏳ Documento de insights y conclusiones
- ⏳ Sección de discusión para informe final

---

### Criterios de Éxito Fase 4
- ✅ Análisis comparativo completo
- ✅ Trade-offs claramente identificados
- ✅ Visualizaciones de alta calidad
- ✅ Insights documentados

---

## FASE 5: Documentación Final

**Duración**: 7 días (Días 24-30, Semana 5)  
**Estado**: ⚪ Pendiente  
**Prioridad**: 🔴 Alta  

### Objetivos
- Completar informe académico
- Preparar presentación
- Pulir código y documentación
- Preparar entrega final

### Tareas

#### Días 24-27: Redacción del Informe Académico
- [ ] **Día 24: Introducción y Marco Teórico**
  - Introducción (2 páginas): Contexto, motivación, objetivos, contribuciones
  - Marco Teórico parte 1 (2-3 páginas): AML, patrones de lavado
- [ ] **Día 25: Marco Teórico y Metodología**
  - Marco Teórico parte 2 (2-3 páginas): ML relacional, embeddings, GNN
  - Metodología parte 1 (2 páginas): Dataset, AMLSim, pipeline general
- [ ] **Día 26: Metodología y Resultados**
  - Metodología parte 2 (2-3 páginas): Tres enfoques detallados, métricas
  - Resultados parte 1 (2 páginas): Resultados por enfoque
- [ ] **Día 27: Resultados, Discusión y Conclusiones**
  - Resultados parte 2 (2-3 páginas): Análisis comparativo, visualizaciones
  - Discusión (2-3 páginas): Interpretación, trade-offs, limitaciones
  - Conclusiones (1-2 páginas): Hallazgos, cumplimiento objetivos, trabajo futuro
  - Referencias y formato final

**Estructura del Informe** (18-25 páginas):
```
1. Resumen (Abstract) - 200 palabras
2. Introducción - 2 páginas
3. Marco Teórico - 4-5 páginas
4. Metodología - 4-5 páginas
5. Resultados - 4-5 páginas
6. Discusión - 2-3 páginas
7. Conclusiones - 1-2 páginas
8. Referencias
9. Apéndices (opcional)
```

**Entregables Días 24-27**:
- ⏳ Borrador completo del informe
- ⏳ Figuras y tablas integradas
- ⏳ Referencias bibliográficas completas

---

#### Días 28-29: Presentación y Limpieza de Código
- [ ] **Día 28: Preparación de Presentación**
  - Diseñar slides (15-20 diapositivas)
    - Título y contexto (2 slides)
    - Problema y objetivos (2 slides)
    - Metodología (3 slides)
    - Resultados clave (4-5 slides)
    - Análisis comparativo (2-3 slides)
    - Conclusiones y trabajo futuro (2 slides)
  - Preparar script de presentación
  - Ensayar (~15 minutos)
- [ ] **Día 29: Limpieza de Código y Documentación**
  - Revisar y comentar código
  - Asegurar consistencia de estilo
  - Completar docstrings
  - Eliminar código obsoleto
  - Actualizar README.md
  - Verificar reproducibilidad
  - Crear archivo requirements.txt final

**Entregables Días 28-29**:
- ⏳ Presentación: `reports/presentation.pdf`
- ⏳ Script de presentación
- ⏳ Código limpio y documentado
- ⏳ README actualizado

---

#### Día 30: Revisión Final y Entrega
- [ ] Revisión completa del informe (gramática, formato, referencias)
- [ ] Revisión de presentación
- [ ] Verificación de todos los entregables
- [ ] Empaquetado final del proyecto
- [ ] Preparación de archivos para entrega
- [ ] Backup de todo el proyecto

**Checklist Final**:
- [ ] Informe PDF final
- [ ] Presentación PDF
- [ ] Código fuente completo
- [ ] Datos (o instrucciones para generarlos)
- [ ] Modelos entrenados (checkpoints)
- [ ] README completo
- [ ] Todos los notebooks ejecutables

**Entregables Día 30**:
- ⏳ Informe final: `reports/final_report.pdf`
- ⏳ Presentación final: `reports/presentation.pdf`
- ⏳ Proyecto completo empaquetado
- ⏳ Instrucciones de reproducción

---

### Criterios de Éxito Fase 5
- ✅ Informe académico completo (18-25 páginas)
- ✅ Presentación preparada (15-20 slides)
- ✅ Código limpio y documentado
- ✅ Todos los entregables listos para entrega

---

## 📈 Métricas de Progreso

### Dashboard de Progreso

```
Fase 0 (Días 1-3):   ▓▓▓▓▓▓▓▓░░░░░░░░░░░░ 40% (🟡 En progreso)
Fase 1 (Días 4-8):   ░░░░░░░░░░░░░░░░░░░░  0% (⚪ Pendiente)
Fase 2 (Días 9-13):  ░░░░░░░░░░░░░░░░░░░░  0% (⚪ Pendiente)
Fase 3 (Días 14-20): ░░░░░░░░░░░░░░░░░░░░  0% (⚪ Pendiente)
Fase 4 (Días 21-23): ░░░░░░░░░░░░░░░░░░░░  0% (⚪ Pendiente)
Fase 5 (Días 24-30): ░░░░░░░░░░░░░░░░░░░░  0% (⚪ Pendiente)

Progreso Global: ▓▓▓░░░░░░░░░░░░░░░░░ 10% (Día 3 de 30)
```

### Checklist Global

**Setup y Preparación**
- [x] Estructura de proyecto creada
- [x] Documentación inicial (README, PROJECT_OVERVIEW, PROJECT_MANAGEMENT)
- [ ] Entorno configurado
- [ ] Dataset generado
- [ ] Grafo construido

**Fase 1: Baseline**
- [ ] Features manuales diseñadas
- [ ] Modelos baseline entrenados
- [ ] Evaluación completada
- [ ] Feature importance analizada

**Fase 2: Embeddings**
- [ ] Node2Vec implementado
- [ ] Embeddings generados
- [ ] Modelos entrenados
- [ ] Comparación con baseline

**Fase 3: GNN**
- [ ] Arquitectura GNN diseñada
- [ ] GNN entrenado
- [ ] Interpretabilidad implementada
- [ ] Comparación completa

**Fase 4: Análisis**
- [ ] Resultados consolidados
- [ ] Trade-offs analizados
- [ ] Visualizaciones generadas
- [ ] Insights documentados

**Fase 5: Documentación**
- [ ] Informe redactado
- [ ] Presentación preparada
- [ ] Código limpio
- [ ] Entrega final

---

## 🚨 Gestión de Riesgos

### Matriz de Riesgos

| Riesgo | Prob. | Impacto | Severidad | Mitigación | Contingencia |
|--------|-------|---------|-----------|------------|--------------|
| **Problemas con AMLSim** | Media | Alto | 🔴 Alta | Documentación detallada, soporte online | Usar dataset pre-generado de Kaggle |
| **Memoria insuficiente para GNN** | Baja | Medio | 🟡 Media | Usar mini-batch training, GPU | Reducir tamaño del grafo |
| **Overfitting en GNN** | Media | Medio | 🟡 Media | Regularización, early stopping | Más datos, arquitectura más simple |
| **Resultados débiles en baseline** | Baja | Bajo | 🟢 Baja | Feature engineering cuidadoso | Ajustar expectativas |
| **Falta de tiempo** | Media | Alto | 🔴 Alta | Planificación rigurosa, priorización | Reducir alcance de experimentos |
| **Problemas técnicos (GPU, libs)** | Media | Medio | 🟡 Media | Entorno bien configurado, backups | Usar Google Colab, AWS |

### Plan de Contingencia

**Si se retrasa 3-5 días**:
- Reducir experimentos de hiperparámetros en cada fase
- Limitar análisis de interpretabilidad en GNN
- Simplificar visualizaciones comparativas
- Usar configuraciones por defecto más agresivamente

**Si se retrasa 1 semana o más**:
- **Opción 1 (Priorizar calidad sobre cobertura)**:
  - Fusionar Fase 1 y 2: Entrenar solo 2 modelos (RF + XGBoost) con features manuales Y embeddings
  - Simplificar GNN: Una sola arquitectura (GCN), menos epochs
  - Reducir análisis comparativo a 1-2 días
  - Informe más conciso (15 páginas mínimo)
  
- **Opción 2 (Priorizar cobertura sobre profundidad)**:
  - Mantener las 3 fases pero con menos experimentos por fase
  - Baseline: Solo 2 modelos, sin grid search extenso
  - Embeddings: Solo Node2Vec con 1 configuración
  - GNN: Arquitectura simple, 50-100 epochs
  - Análisis comparativo básico (1 día)

**Priorización de tareas críticas** (en orden):
1. ✅ Dataset generado y limpio
2. ✅ Baseline funcional con 1-2 modelos
3. ✅ Node embeddings generados y evaluados
4. ✅ GNN básico entrenado
5. 🔶 Análisis comparativo mínimo
6. 🔶 Interpretabilidad (GNNExplainer)
7. 🔶 Visualizaciones elaboradas
8. 🔶 Experimentos adicionales

---

## 📝 Registro de Cambios

### Versión 1.0 - 2025-12-23
- ✅ Creación del documento de gestión
- ✅ Definición de 5 fases del proyecto
- ✅ Planificación detallada por tarea
- ✅ Establecimiento de métricas y criterios de éxito
- ✅ Identificación de riesgos y mitigaciones

---

## 📞 Puntos de Contacto y Revisión

### Reuniones con Profesor
- **Frecuencia**: Quincenal o según necesidad
- **Próxima reunión**: A definir

### Hitos de Revisión
- **Fin de Fase 0**: Revisión de EDA y grafo
- **Fin de Fase 1**: Revisión de baseline y features
- **Fin de Fase 3**: Revisión de resultados GNN
- **Semana 8**: Pre-revisión de informe

---

## 🎓 Criterios de Evaluación (Esperados)

Basado en rúbricas típicas de trabajos de maestría:

| Criterio | Peso | Descripción |
|----------|------|-------------|
| **Calidad Técnica** | 40% | Corrección de implementaciones, rigurosidad metodológica |
| **Resultados** | 25% | Calidad de resultados, análisis comparativo |
| **Informe Escrito** | 20% | Claridad, estructura, profundidad |
| **Presentación** | 10% | Comunicación efectiva, dominio del tema |
| **Reproducibilidad** | 5% | Código documentado, instrucciones claras |

### Para Obtener Máxima Calificación
- ✅ Implementaciones correctas de los 3 enfoques
- ✅ Análisis comparativo profundo y riguroso
- ✅ Informe bien estructurado con contribuciones claras
- ✅ Código limpio, documentado y reproducible
- ✅ Presentación clara y profesional

---

**Última actualización**: 2025-12-23  
**Mantenedor**: Elvin Somón Sánchez  
**Versión**: 1.0