# Análisis de AMLSim

## 1. Introducción
**AMLSim** (Anti-Money Laundering Simulator) es un simulador multi-agente desarrollado por IBM para generar datos sintéticos de transacciones bancarias que incluyen patrones conocidos de lavado de dinero (AML). Su objetivo principal es proporcionar un conjunto de datos unificado y realista para que investigadores y científicos de datos puedan diseñar, probar y comparar algoritmos de detección de AML.

El proyecto combina scripts en Python para la generación de la estructura del grafo de transacciones y un núcleo en Java (basado en la librería MASON) para la simulación temporal de las transacciones.

## 2. Estructura del Proyecto

La estructura de directorios del repositorio es la siguiente:

*   **`bin/`**: Directorio para los archivos de clase Java compilados (se crea durante la compilación).
*   **`jars/`**: Contiene las librerías externas necesarias (dependencias) como MASON, Commons-Math, etc.
*   **`outputs/`**: Directorio donde se almacenan los archivos generados (CSV de transacciones, logs, imágenes).
*   **`paramFiles/`**: Contiene los archivos de configuración y parámetros que definen la simulación (cuentas, patrones de alerta, distribuciones).
    *   Ejemplos: `accounts.csv`, `alertPatterns.csv`, `degree.csv`, `transactionType.csv`, `schema.json`.
*   **`scripts/`**: Scripts en Python y Shell para orquestar la simulación.
    *   `transaction_graph_generator.py`: Genera la estructura inicial del grafo.
    *   `build_AMLSim.sh`: Compila el código Java.
    *   `run_AMLSim.sh`: Ejecuta la simulación Java.
    *   `convert_logs.py`: Convierte los logs crudos a formatos finales.
*   **`src/`**: Código fuente en Java.
    *   **`amlsim/`**: Paquete principal.
        *   `AMLSim.java`: Clase principal.
        *   `Account.java`: Define el comportamiento de los agentes (cuentas).
        *   `TransactionRepository.java`: Maneja el registro de transacciones.
        *   **`model/`**: Modelos de transacciones.
            *   `normal/`: Modelos de transacciones normales.
            *   `cash/`: Modelos de transacciones en efectivo (depósitos/retiros).
            *   `aml/`: Tipologías de lavado de dinero (Alertas).
                *   `FanOutTypology.java`, `FanInTypology.java`, `CycleTypology.java`, etc.

## 3. Funcionamiento

El funcionamiento de AMLSim se divide en dos fases principales:

1.  **Generación del Grafo de Transacciones (Python)**:
    *   Utiliza `transaction_graph_generator.py`.
    *   Lee los archivos de parámetros (`paramFiles`) para definir:
        *   Número de cuentas y sus propiedades.
        *   Distribución de grados (cuántas conexiones tiene cada cuenta).
        *   Tipos de transacciones permitidas.
        *   Patrones de fraude/lavado a inyectar (Alertas).
    *   Genera archivos CSV intermedios que representan la estructura estática de la red financiera.

2.  **Simulación de Transacciones (Java - Multi-Agent System)**:
    *   Utiliza el framework **MASON** para simulación basada en agentes.
    *   Cada cuenta bancaria se modela como un agente independiente.
    *   Los agentes ejecutan pasos de simulación (`steps`) donde deciden realizar transacciones basadas en las reglas definidas (e.g., frecuencia, monto, vecinos en el grafo).
    *   Los agentes maliciosos ejecutan comportamientos específicos definidos en las tipologías AML (e.g., recibir dinero de muchas cuentas y enviarlo a una sola -> FanIn).
    *   El resultado es un log crudo de todas las transacciones realizadas en el tiempo.

## 4. Guía de Ejecución

Para ejecutar una simulación completa, se deben seguir los siguientes pasos:

### Prerrequisitos
*   **Java 8**: Instalar JDK 8.
*   **Python 3.7+**: Instalar dependencias con `pip install -r requirements.txt` (numpy, networkx==1.11, etc.).

### Paso 1: Configuración
Editar el archivo `conf.json` para definir los parámetros generales (nombre de simulación, pasos totales, fecha inicio) y las rutas de entrada/salida.

### Paso 2: Generar Grafo de Entrada (Python)
Ejecutar el script para crear la estructura de la red basada en los parámetros:
```bash
python3 scripts/transaction_graph_generator.py conf.json
```

### Paso 3: Compilar y Ejecutar Simulador (Java)
Primero, compilar el código Java (necesario solo la primera vez o tras cambios):
```bash
sh scripts/build_AMLSim.sh
```
Luego, ejecutar la simulación:
```bash
sh scripts/run_AMLSim.sh conf.json
```
Esto generará logs de transacciones en la carpeta de salida definida.

### Paso 4: Post-procesamiento
Convertir los logs crudos a un formato CSV limpio y usable (e.g., `transactions.csv`, `accounts.csv`):
```bash
python3 scripts/convert_logs.py conf.json
```

### Paso 5: Visualización (Opcional)
Se pueden generar gráficas estadísticas de los resultados:
```bash
python3 scripts/visualize/plot_distributions.py conf.json
```

## 5. Salidas (Outputs)
Los archivos principales generados en `outputs/` suelen incluir:
*   `accounts.csv`: Lista de cuentas con sus atributos (ID, saldo inicial, tipo, etc.).
*   `transactions.csv`: Lista de todas las transacciones (ID, origen, destino, monto, fecha, tipo).
*   `alert_transactions.csv`: Subconjunto de transacciones que forman parte de un patrón de lavado (Truth data).
*   `alert_members.csv`: Cuentas involucradas en patrones de lavado.
