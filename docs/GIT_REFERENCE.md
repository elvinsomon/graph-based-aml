# Guía de Control de Versiones - Proyecto AML

## Resumen del .gitignore

Este documento explica qué archivos están ignorados en Git y cuáles deben ser versionados.

---

## ✅ Archivos QUE SE VERSIONARÁN

### 📝 Código Fuente (TODO)
```
src/
  ├── data/
  ├── features/
  ├── models/
  └── utils/
scripts/
  ├── *.py
  └── *.sh
experiments/
  └── **/src/*.py
tests/
  └── *.py
```

### 📓 Notebooks Jupyter (CON CUIDADO)
```
notebooks/**/*.ipynb
experiments/**/notebooks/*.ipynb
```
⚠️ **Recomendación**: Limpiar outputs antes de commit para reducir tamaño.

### 📚 Documentación (TODO)
```
docs/
  ├── bitacora.md
  ├── GIT_REFERENCE.md
  └── *.md
README.md
CLAUDE.md
project-overview.md
project-management.md
```

### ⚙️ Configuraciones (TODO)
```
requirements.txt
environment.yml
config/*.json (excepto secrets)
external/AMLSim/conf.json
external/AMLSim/paramFiles/
```

### 🔧 Scripts de Ejecución
```
*.sh
run_pipeline.sh
experiments/**/*.sh
```

---

## ❌ Archivos QUE NO SE VERSIONARÁN

### 💾 Datos (Regenerables)

#### Datos Raw de AMLSim
```
data/raw/**/*.csv          ❌ Ignorado (puede regenerarse con AMLSim)
data/raw/**/*.txt           ❌
data/raw/**/*.json          ❌
```
**Por qué**: Se pueden regenerar ejecutando AMLSim con la misma `conf.json`.

#### Datos Procesados
```
data/processed/**/*.csv     ❌ Ignorado (regenerable con scripts)
data/processed/**/*.parquet ❌
data/graphs/**/*.gpickle    ❌
data/embeddings/**/*.pkl    ❌
```
**Por qué**: Se generan ejecutando `build_graph.py`, `extract_features.py`, etc.

#### Experimentos - Datos
```
experiments/**/data/**/*.csv       ❌
experiments/**/data/**/*.gpickle   ❌
```

### 🤖 Modelos Entrenados (Reproducibles)

```
models/**/*.pkl             ❌ Ignorado (reentrenable)
models/**/*.pt              ❌
models/**/*.pth             ❌
experiments/**/models/**/*  ❌
```

**Por qué**: Los modelos pueden reentrenarse ejecutando los scripts de training con los mismos hiperparámetros (documentados en bitácora).

**Tamaño típico**: 1-50 MB por modelo.

### 📊 Resultados (Resumidos en bitácora)

```
results/**/*.csv            ❌ Ignorado
results/predictions/**/*    ❌
results/metrics/**/*.csv    ❌
experiments/**/results/**/* ❌
```

**Por qué**: Los resultados están documentados en `docs/bitacora.md`. Los CSVs completos pueden regenerarse.

### 🖼️ Visualizaciones (Regenerables)

```
results/visualizations/**/*.png  ❌
reports/figures/**/*.png         ❌
```

**Por qué**: Se generan ejecutando notebooks de análisis.

### 🗂️ Archivos de Sistema y Cache

```
__pycache__/               ❌
*.pyc                      ❌
.ipynb_checkpoints/        ❌
.venv/                     ❌
.DS_Store                  ❌
.idea/                     ❌
```

### 🔨 Outputs de AMLSim

```
external/AMLSim/outputs/   ❌
external/AMLSim/tmp/       ❌
external/AMLSim/target/    ❌
```

---

## 📏 Tamaño Estimado del Repositorio

### Sin .gitignore (TODO incluido):
- **Tamaño**: ~500 MB - 2 GB
- **Problema**: Muy pesado, lento para clonar/push

### Con .gitignore (solo código y docs):
- **Tamaño**: ~5-20 MB
- **Beneficio**: Rápido, fácil de compartir

---

## 🔄 Flujo de Trabajo Recomendado

### 1. Inicializar Git (si no está)
```bash
cd /Users/elvinsomon/Documents/US/TSCD/FinalProject/AMLGraphBased
git init
git add .
git commit -m "Initial commit: Fase 1 completada"
```

### 2. Antes de Cada Commit

**Verificar qué se va a commitear**:
```bash
git status
```

**Limpiar outputs de notebooks** (opcional):
```bash
jupyter nbconvert --clear-output --inplace notebooks/**/*.ipynb
```

**Revisar cambios**:
```bash
git diff
```

### 3. Commits Frecuentes

**Por feature o fase**:
```bash
git add src/features/manual_features.py docs/bitacora.md
git commit -m "Feature: manual feature extraction implementada"
```

**Por experimento**:
```bash
git add experiments/01*/src experiments/01*/notebooks
git commit -m "Experimento 01: Manual Features (F1=0.84)"
```

### 4. Ramas Recomendadas

```bash
main              # Código estable, experimentos completados
├── fase-1        # Desarrollo de Fase 1 (ya completada)
├── fase-2        # Desarrollo de Fase 2 (embeddings)
└── fase-3        # Desarrollo de Fase 3 (GNNs)
```

**Crear rama para Fase 2**:
```bash
git checkout -b fase-2
# ... desarrollar ...
git commit -m "Fase 2: Node2Vec implementado"
git checkout main
git merge fase-2
```

---

## 🔍 Comandos Útiles

### Ver archivos ignorados
```bash
git status --ignored
```

### Ver tamaño del repositorio
```bash
git count-objects -vH
```

### Limpiar archivos no trackeados (⚠️ CUIDADO)
```bash
# Ver qué se borraría
git clean -n -d

# Borrar (irreversible)
git clean -f -d
```

### Ver historial de un archivo
```bash
git log --follow docs/bitacora.md
```

---

## 🚨 Qué Hacer si Commiteaste Archivos Grandes

Si accidentalmente commiteaste archivos grandes (modelos, datos):

### Opción 1: Antes de Push
```bash
# Deshacer último commit (mantiene cambios)
git reset --soft HEAD~1

# Remover archivos grandes del stage
git reset models/baseline/*.pkl

# Volver a commitear solo lo necesario
git add src/ docs/
git commit -m "Código de Fase 1"
```

### Opción 2: Después de Push (Más complicado)
```bash
# Usar BFG Repo Cleaner o git filter-branch
# NO recomendado si ya hay colaboradores
```

**Mejor prevención**: Usar el .gitignore correctamente desde el inicio ✅

---

## 📤 Compartir Trabajo con Colaboradores

### Repositorio Git (Solo código)
```bash
# Clonar
git clone <tu-repo-url>
cd AMLGraphBased
```

### Reproducir Experimento Completo
```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Generar datos con AMLSim
cd external/AMLSim
python3 scripts/transaction_graph_generator.py conf.json
sh scripts/run_AMLSim.sh conf.json
python3 scripts/convert_logs.py conf.json

# 3. Copiar outputs
mv outputs/* ../../data/raw/

# 4. Ejecutar pipeline
cd ../../experiments/01*
./run_pipeline.sh

# 5. Ver resultados
jupyter notebook notebooks/03_Manual_Features_Analysis.ipynb
```

---

## 🎓 Para la Entrega de Tesis

### Opción 1: Repositorio Git + Instrucciones
- ✅ Compartir link de GitHub/GitLab
- ✅ README con instrucciones de reproducción
- ✅ `docs/bitacora.md` con todos los resultados

### Opción 2: Archivo Comprimido Completo
```bash
# Crear ZIP con TODO (datos, modelos, resultados)
# Para esto, temporalmente renombra .gitignore
mv .gitignore .gitignore.bak
zip -r proyecto_completo.zip .
mv .gitignore.bak .gitignore
```

**Recomendación**: Opción 1 para código + Opción 2 solo para modelos/datos finales si lo solicitan.

---

## 🔐 Archivos Sensibles (Si Existen)

Si en el futuro añades API keys, credenciales, etc.:

```bash
# Crear archivo .env (ya ignorado)
echo "API_KEY=tu_clave_secreta" > .env

# NUNCA commitear:
# - .env
# - config/secrets.json
# - config/credentials.json
```

Estos ya están en el .gitignore.

---

## 📝 Checklist Antes de Commit

- [ ] `git status` - verificar qué se commitea
- [ ] `git diff` - revisar cambios
- [ ] Limpiar outputs de notebooks (opcional)
- [ ] Actualizar `docs/bitacora.md` si es un experimento
- [ ] Mensaje de commit descriptivo
- [ ] NO incluir archivos grandes (modelos, datos)

---

## 🆘 Ayuda

Si tienes dudas sobre qué versionar:

**Pregúntate**:
1. ¿Es código fuente? → ✅ Versionar
2. ¿Es documentación? → ✅ Versionar
3. ¿Se puede regenerar? → ❌ No versionar
4. ¿Es mayor a 10 MB? → ❌ Probablemente no versionar

**Excepciones**:
- Configuraciones importantes (aunque grandes) → ✅ Versionar
- Dataset de ejemplo pequeño para tests → ✅ Versionar

---

*Última actualización: 30 de Diciembre, 2024*
