# Detección de Fraude en Redes de Transacciones Bancarias usando AMLSim

## 1. Introducción

Este proyecto aplica técnicas de aprendizaje automático relacional para detectar cuentas fraudulentas en redes de transacciones bancarias sintéticas generadas por el simulador AMLSim (Anti-Money Laundering Simulator) de IBM.

El lavado de dinero es uno de los delitos financieros más difíciles de detectar debido a la complejidad de los patrones que los criminales utilizan para ocultar el origen ilícito de los fondos. AMLSim genera transacciones bancarias sintéticas que incluyen 8 patrones conocidos de lavado de dinero (fan-in, fan-out, ciclos, bipartitos, scatter-gather, etc.), permitiendo entrenar y evaluar modelos de detección con datos etiquetados.

## 2. Motivación

### 2.1 Contexto Académico
Este proyecto se desarrolla como trabajo final para la asignatura "Tratamiento de Sistemas Complejos y Datos" del Máster en Lógica, Computación e Inteligencia Artificial de la Universidad de Sevilla.

### 2.2 Relevancia Práctica
- **Problema Real**: El lavado de dinero representa 2-5% del PIB mundial (≈$2 trillones anuales)
- **Limitación de Datos**: Los bancos no pueden compartir datos reales por regulaciones de privacidad
- **Datos Sintéticos**: AMLSim provee datos etiquetados para investigación y desarrollo
- **Experiencia Previa**: Trabajo previo del autor en detección AML en República Dominicana

### 2.3 Oportunidad de Investigación
La naturaleza relacional del problema (transacciones entre cuentas forman un grafo) permite aplicar y comparar tres paradigmas de aprendizaje automático:
1. Feature engineering manual + modelos tabulares
2. Embeddings automáticos (Node2Vec) + modelos tabulares  
3. Graph Neural Networks end-to-end

## 3. Objetivos

### 3.1 Objetivo General
Desarrollar y comparar tres aproximaciones de aprendizaje automático relacional para la detección de cuentas fraudulentas en redes de transacciones bancarias.

### 3.2 Objetivos Específicos
1. **Preparación y Exploración**
   - Generar dataset sintético con AMLSim
   - Transformar datos tabulares en representación de grafo
   - Realizar análisis exploratorio de la red de transacciones
   - Identificar características estructurales de patrones fraudulentos

2. **Enfoque Manual (Baseline)**
   - Diseñar features manualmente desde perspectiva de dominio
   - Extraer métricas de centralidad, agregaciones temporales y estadísticas de transacciones
   - Entrenar modelos ML tradicionales (Random Forest, XGBoost, etc.)
   - Establecer baseline de rendimiento

3. **Enfoque con Embeddings**
   - Implementar algoritmos de node embeddings (Node2Vec, DeepWalk)
   - Generar representaciones vectoriales automáticas de cuentas
   - Entrenar modelos ML sobre embeddings
   - Comparar con enfoque manual

4. **Enfoque con GNN**
   - Implementar Graph Neural Networks (GCN, GraphSAGE o GAT)
   - Entrenar modelo end-to-end que aprenda de estructura + features
   - Interpretar predicciones del modelo
   - Evaluar mejora respecto a enfoques anteriores

5. **Análisis Comparativo**
   - Comparar rendimiento (accuracy, precision, recall, F1, AUC-ROC)
   - Analizar complejidad computacional
   - Evaluar interpretabilidad de cada aproximación
   - Extraer conclusiones y recomendaciones

## 4. Marco Teórico

### 4.1 Anti-Money Laundering (AML)
El lavado de dinero consiste en tres etapas:
- **Placement**: Introducir dinero ilícito en el sistema financiero
- **Layering**: Realizar múltiples transacciones para ocultar el origen
- **Integration**: Reintegrar el dinero "limpio" a la economía legítima

### 4.2 Patrones de Lavado en AMLSim
El simulador implementa 8 patrones típicos:
1. **Fan-in**: Múltiples cuentas envían a una cuenta central
2. **Fan-out**: Una cuenta central distribuye a múltiples cuentas
3. **Cycle**: Fondos circulan en ciclo regresando al origen
4. **Bipartite**: Dos grupos de cuentas que transfieren entre grupos
5. **Stack**: Cadena lineal de transferencias
6. **Scatter-Gather**: Combinación de fan-out seguido de fan-in
7. **Gather-Scatter**: Combinación de fan-in seguido de fan-out
8. **Random**: Transacciones aleatorias para ofuscar patrones

### 4.3 Aprendizaje Automático Relacional
Tres paradigmas principales:

**Manual Feature Engineering**: Expertos diseñan features basadas en conocimiento del dominio
- Ventajas: Interpretable, requiere menos datos
- Desventajas: Laborioso, limitado por conocimiento humano

**Node Embeddings**: Representaciones vectoriales que preservan estructura del grafo
- Técnicas: Node2Vec, DeepWalk, LINE, Struc2Vec
- Ventajas: Automático, captura patrones estructurales
- Desventajas: Pérdida de interpretabilidad, dos pasos (embedding → ML)

**Graph Neural Networks**: Redes neuronales que operan directamente sobre grafos
- Arquitecturas: GCN, GraphSAGE, GAT, GIN
- Ventajas: End-to-end, aprende representaciones óptimas para la tarea
- Desventajas: Requiere más datos, computacionalmente intensivo

## 5. Metodología

### 5.1 Dataset
- **Fuente**: AMLSim (IBM/MIT)
- **Tamaño**: ~100K cuentas, ~1M transacciones, 720 timesteps (2 años simulados)
- **Etiquetas**: Cuentas normales vs. SAR (Suspicious Activity Report)
- **Features**: Monto, tipo de transacción, timestamp, cuenta origen/destino

### 5.2 Pipeline del Proyecto

```
┌─────────────────────────────────────────────────────────────────┐
│                    FASE 0: PREPARACIÓN                          │
│  - Generar datos con AMLSim                                     │
│  - Construir grafo de transacciones                             │
│  - Análisis exploratorio (EDA)                                  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                 FASE 1: BASELINE MANUAL                         │
│  - Feature engineering manual                                   │
│  - Train/test split                                             │
│  - Entrenar: RF, XGBoost, LightGBM                             │
│  - Evaluar: Métricas + análisis de features                    │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              FASE 2: NODE EMBEDDINGS                            │
│  - Implementar Node2Vec / DeepWalk                              │
│  - Generar embeddings 128-dim                                   │
│  - Entrenar mismos modelos ML sobre embeddings                  │
│  - Comparar con baseline                                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FASE 3: GRAPH GNN                             │
│  - Implementar GNN (PyTorch Geometric)                          │
│  - Arquitectura: 3 capas GCN/GraphSAGE                         │
│  - Training con early stopping                                  │
│  - Interpretar con GNNExplainer                                │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              FASE 4: ANÁLISIS COMPARATIVO                       │
│  - Tabla comparativa de métricas                                │
│  - Análisis de eficiencia computacional                         │
│  - Análisis de interpretabilidad                                │
│  - Conclusiones y trabajo futuro                                │
└─────────────────────────────────────────────────────────────────┘
```

### 5.3 Métricas de Evaluación
Dado el desbalance de clases (pocas cuentas fraudulentas):
- **Precision**: De las cuentas predichas como fraude, ¿cuántas realmente lo son?
- **Recall**: De las cuentas fraudulentas reales, ¿cuántas detectamos?
- **F1-Score**: Media armónica de precision y recall
- **AUC-ROC**: Área bajo curva ROC
- **AUC-PR**: Área bajo curva Precision-Recall (más adecuada para clases desbalanceadas)

### 5.4 Validación
- **Split temporal**: Entrenar en primeros 500 steps, validar en 100, test en últimos 120
- **Cross-validation**: K-fold stratificado cuando sea apropiado
- **Análisis de robustez**: Evaluar con diferentes semillas aleatorias

## 6. Tecnologías y Herramientas

### 6.1 Generación de Datos
- **AMLSim**: Simulador de transacciones bancarias (Java + Python)

### 6.2 Análisis y Procesamiento
- **Python 3.9+**: Lenguaje principal
- **Pandas**: Manipulación de datos tabulares
- **NumPy**: Operaciones numéricas
- **NetworkX**: Construcción y análisis de grafos

### 6.3 Machine Learning
- **Scikit-learn**: Modelos tradicionales y métricas
- **XGBoost / LightGBM**: Gradient boosting
- **Imbalanced-learn**: Manejo de clases desbalanceadas

### 6.4 Node Embeddings
- **Gensim**: Implementación de Word2Vec para Node2Vec
- **Karate Club** / **Pecanpy**: Librerías especializadas en embeddings

### 6.5 Graph Neural Networks
- **PyTorch**: Framework de deep learning
- **PyTorch Geometric**: Librería especializada en GNNs
- **DGL** (alternativa): Deep Graph Library

### 6.6 Visualización
- **Matplotlib / Seaborn**: Gráficos estadísticos
- **Plotly**: Visualizaciones interactivas
- **Pyvis / NetworkX**: Visualización de grafos

### 6.7 Gestión de Experimentos
- **Jupyter Notebooks**: Desarrollo interactivo
- **MLflow** (opcional): Tracking de experimentos
- **Git**: Control de versiones

## 7. Entregables Esperados

### 7.1 Código
- Scripts de generación y preprocesamiento de datos
- Notebooks de análisis exploratorio
- Implementación de los 3 enfoques (manual, embeddings, GNN)
- Scripts de evaluación y comparación

### 7.2 Datos
- Dataset generado con AMLSim (CSV files)
- Grafos procesados (GraphML o formatos compatibles)
- Embeddings generados
- Resultados de modelos (predicciones, métricas)

### 7.3 Documentación
- README del proyecto
- Documentación de código
- Notebooks con comentarios explicativos

### 7.4 Informe Final
- Documento académico (15-25 páginas)
- Introducción y marco teórico
- Metodología detallada
- Resultados experimentales
- Análisis comparativo
- Conclusiones y trabajo futuro

### 7.5 Presentación
- Slides para defensa del proyecto (15-20 slides)
- Demo opcional de visualizaciones interactivas

## 8. Resultados Esperados

### 8.1 Hallazgos Anticipados
- **Baseline Manual**: F1 ~0.70-0.75 (basado en literatura)
- **Node Embeddings**: F1 ~0.75-0.82 (mejora por captura de estructura)
- **GNN**: F1 ~0.82-0.90 (estado del arte)

### 8.2 Insights Esperados
- Features manuales más importantes para detección
- Efectividad de diferentes dimensiones de embeddings
- Interpretabilidad de decisiones del GNN
- Trade-offs entre rendimiento, complejidad e interpretabilidad

### 8.3 Contribuciones
- Comparación sistemática de 3 paradigmas en problema real
- Pipeline reproducible para detección AML con datos sintéticos
- Análisis de transferibilidad a datos reales (discusión)

## 9. Cronograma Estimado

| Fase | Actividad | Duración | Semanas |
|------|-----------|----------|---------|
| 0 | Preparación y EDA | 3 días | Semana 1 (Días 1-3) |
| 1 | Baseline Manual | 5 días | Semana 1-2 (Días 4-8) |
| 2 | Node Embeddings | 5 días | Semana 2-3 (Días 9-13) |
| 3 | Graph GNN | 7 días | Semana 3-4 (Días 14-20) |
| 4 | Análisis Comparativo | 3 días | Semana 4 (Días 21-23) |
| 5 | Documentación y Presentación | 7 días | Semana 5 (Días 24-30) |

**Total**: 5 semanas (30 días laborables)

## 10. Desafíos y Mitigaciones

### 10.1 Desafíos Técnicos
- **Desbalance de clases**: Usar SMOTE, class weights, métricas adecuadas
- **Escalabilidad**: Sampling estratégico, algoritmos eficientes
- **Overfitting en GNN**: Regularización, dropout, early stopping
- **Interpretabilidad de GNN**: GNNExplainer, análisis de atención

### 10.2 Desafíos de Tiempo
- Priorizar implementación básica funcional sobre optimización prematura
- Tener checkpoints claros al final de cada fase
- Mantener documentación continua (no dejar para el final)

## 11. Referencias Principales

1. Suzumura, T., & Kanezashi, H. (2021). AMLSim: Anti-Money Laundering Simulator. IBM Research.
2. Weber, M., et al. (2019). "Scalable Graph Learning for Anti-Money Laundering." CIKM Workshop.
3. Pareja, A., et al. (2019). "EvolveGCN: Evolving Graph Convolutional Networks for Dynamic Graphs." AAAI.
4. Grover, A., & Leskovec, J. (2016). "node2vec: Scalable Feature Learning for Networks." KDD.
5. Kipf, T., & Welling, M. (2017). "Semi-Supervised Classification with Graph Convolutional Networks." ICLR.
6. Hamilton, W., et al. (2017). "Inductive Representation Learning on Large Graphs." NeurIPS.

## 12. Contacto y Asesoría

- **Estudiante**: Elvin Somón Sánchez
- **Institución**: Universidad de Sevilla
- **Programa**: Máster en Lógica, Computación e Inteligencia Artificial
- **Asignatura**: Tratamiento de Sistemas Complejos y Datos
- **Profesor**: Pedro Almagro Blanco