"""
Script para entrenar modelos baseline con features manuales.

Entrena 3 modelos:
1. Random Forest
2. XGBoost
3. LightGBM

Maneja el desbalanceo de clases y evalúa con múltiples métricas.
"""

import pandas as pd
import numpy as np
import pickle
from pathlib import Path
import sys
import warnings
warnings.filterwarnings('ignore')

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    average_precision_score,
    roc_curve,
    precision_recall_curve
)
from sklearn.preprocessing import StandardScaler

try:
    import xgboost as xgb
    XGBOOST_AVAILABLE = True
except ImportError:
    XGBOOST_AVAILABLE = False
    print("⚠ XGBoost no está instalado. Se omitirá este modelo.")

try:
    import lightgbm as lgb
    LIGHTGBM_AVAILABLE = True
except ImportError:
    LIGHTGBM_AVAILABLE = False
    print("⚠ LightGBM no está instalado. Se omitirá este modelo.")


def load_features(features_path):
    """Carga el dataset de features."""
    print(f"Cargando features desde: {features_path}")
    df = pd.read_csv(features_path, index_col='acct_id')
    print(f"  ✓ Features cargados: {len(df)} cuentas, {len(df.columns)} columnas")
    return df


def prepare_data(df, test_size=0.2, val_size=0.1, random_state=42):
    """
    Prepara los datos para entrenamiento.

    Args:
        df: DataFrame con features y labels
        test_size: Proporción para test set
        val_size: Proporción para validation set (del train)
        random_state: Semilla aleatoria
    """
    print("\n" + "="*70)
    print("PREPARACIÓN DE DATOS")
    print("="*70)

    # Separar features y labels
    X = df.drop('is_fraud', axis=1)
    y = df['is_fraud']

    print(f"\nDistribución de clases:")
    print(f"  Clase 0 (Normal): {(y == 0).sum()} ({(y == 0).sum()/len(y)*100:.2f}%)")
    print(f"  Clase 1 (Fraude): {(y == 1).sum()} ({(y == 1).sum()/len(y)*100:.2f}%)")

    # Split train/test
    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )

    # Split train/val
    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val, test_size=val_size, random_state=random_state, stratify=y_train_val
    )

    print(f"\nTamaños de los conjuntos:")
    print(f"  Train: {len(X_train)} ({len(X_train)/len(X)*100:.1f}%)")
    print(f"  Validation: {len(X_val)} ({len(X_val)/len(X)*100:.1f}%)")
    print(f"  Test: {len(X_test)} ({len(X_test)/len(X)*100:.1f}%)")

    # Normalizar features
    print(f"\nNormalizando features con StandardScaler...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_val_scaled = scaler.transform(X_val)
    X_test_scaled = scaler.transform(X_test)

    # Convertir de vuelta a DataFrame para mantener nombres de columnas
    X_train_scaled = pd.DataFrame(X_train_scaled, columns=X_train.columns, index=X_train.index)
    X_val_scaled = pd.DataFrame(X_val_scaled, columns=X_val.columns, index=X_val.index)
    X_test_scaled = pd.DataFrame(X_test_scaled, columns=X_test.columns, index=X_test.index)

    print(f"  ✓ Features normalizados")

    return {
        'X_train': X_train_scaled,
        'X_val': X_val_scaled,
        'X_test': X_test_scaled,
        'y_train': y_train,
        'y_val': y_val,
        'y_test': y_test,
        'scaler': scaler,
        'feature_names': X.columns.tolist()
    }


def train_random_forest(data, class_weight='balanced', random_state=42):
    """Entrena Random Forest."""
    print("\n" + "="*70)
    print("ENTRENAMIENTO: RANDOM FOREST")
    print("="*70)

    clf = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=10,
        min_samples_leaf=5,
        class_weight=class_weight,
        random_state=random_state,
        n_jobs=-1
    )

    print("\nEntrenando...")
    clf.fit(data['X_train'], data['y_train'])
    print("  ✓ Modelo entrenado")

    return clf


def train_xgboost(data, random_state=42):
    """Entrena XGBoost."""
    if not XGBOOST_AVAILABLE:
        return None

    print("\n" + "="*70)
    print("ENTRENAMIENTO: XGBOOST")
    print("="*70)

    # Calcular scale_pos_weight para desbalanceo
    scale_pos_weight = (data['y_train'] == 0).sum() / (data['y_train'] == 1).sum()

    clf = xgb.XGBClassifier(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        scale_pos_weight=scale_pos_weight,
        random_state=random_state,
        n_jobs=-1,
        eval_metric='logloss'
    )

    print("\nEntrenando...")
    clf.fit(data['X_train'], data['y_train'])
    print("  ✓ Modelo entrenado")

    return clf


def train_lightgbm(data, random_state=42):
    """Entrena LightGBM."""
    if not LIGHTGBM_AVAILABLE:
        return None

    print("\n" + "="*70)
    print("ENTRENAMIENTO: LIGHTGBM")
    print("="*70)

    clf = lgb.LGBMClassifier(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        class_weight='balanced',
        random_state=random_state,
        n_jobs=-1,
        verbose=-1
    )

    print("\nEntrenando...")
    clf.fit(data['X_train'], data['y_train'])
    print("  ✓ Modelo entrenado")

    return clf


def evaluate_model(model, data, model_name):
    """Evalúa un modelo y retorna métricas."""
    print(f"\n{'='*70}")
    print(f"EVALUACIÓN: {model_name.upper()}")
    print(f"{'='*70}")

    results = {}

    for split_name, X, y in [
        ('Train', data['X_train'], data['y_train']),
        ('Validation', data['X_val'], data['y_val']),
        ('Test', data['X_test'], data['y_test'])
    ]:
        # Predicciones
        y_pred = model.predict(X)
        y_pred_proba = model.predict_proba(X)[:, 1]

        # Métricas
        f1 = f1_score(y, y_pred)
        precision = precision_score(y, y_pred, zero_division=0)
        recall = recall_score(y, y_pred, zero_division=0)
        roc_auc = roc_auc_score(y, y_pred_proba)
        pr_auc = average_precision_score(y, y_pred_proba)

        results[split_name] = {
            'f1_score': f1,
            'precision': precision,
            'recall': recall,
            'roc_auc': roc_auc,
            'pr_auc': pr_auc,
            'y_true': y,
            'y_pred': y_pred,
            'y_pred_proba': y_pred_proba
        }

        print(f"\n{split_name}:")
        print(f"  F1 Score:    {f1:.4f}")
        print(f"  Precision:   {precision:.4f}")
        print(f"  Recall:      {recall:.4f}")
        print(f"  ROC AUC:     {roc_auc:.4f}")
        print(f"  PR AUC:      {pr_auc:.4f}")

    # Confusion matrix para test
    print(f"\nConfusion Matrix (Test):")
    cm = confusion_matrix(results['Test']['y_true'], results['Test']['y_pred'])
    print(f"  TN: {cm[0,0]:4d}  |  FP: {cm[0,1]:4d}")
    print(f"  FN: {cm[1,0]:4d}  |  TP: {cm[1,1]:4d}")

    return results


def save_model(model, model_name, output_dir):
    """Guarda un modelo entrenado."""
    output_path = output_dir / f"{model_name}.pkl"
    with open(output_path, 'wb') as f:
        pickle.dump(model, f)
    print(f"  ✓ Modelo guardado: {output_path}")


def save_metrics(all_results, output_path):
    """Guarda métricas de todos los modelos en CSV."""
    rows = []

    for model_name, results in all_results.items():
        for split_name, metrics in results.items():
            if split_name in ['Train', 'Validation', 'Test']:
                rows.append({
                    'model': model_name,
                    'split': split_name,
                    'f1_score': metrics['f1_score'],
                    'precision': metrics['precision'],
                    'recall': metrics['recall'],
                    'roc_auc': metrics['roc_auc'],
                    'pr_auc': metrics['pr_auc']
                })

    metrics_df = pd.DataFrame(rows)
    metrics_df.to_csv(output_path, index=False)
    print(f"\n✓ Métricas guardadas en: {output_path}")

    return metrics_df


if __name__ == "__main__":
    # Rutas
    base_dir = Path(__file__).parent.parent
    features_path = base_dir / "data/processed/features_manual.csv"
    models_dir = base_dir / "models/baseline"
    results_dir = base_dir / "results"

    # Crear directorios
    models_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    # Verificar archivo de entrada
    if not features_path.exists():
        print(f"ERROR: No se encuentra {features_path}")
        print("Ejecuta primero extract_features.py")
        sys.exit(1)

    print("="*70)
    print("ENTRENAMIENTO DE MODELOS BASELINE")
    print("="*70)

    # Cargar y preparar datos
    df = load_features(features_path)
    data = prepare_data(df)

    # Entrenar modelos
    models = {}
    all_results = {}

    # Random Forest
    rf_model = train_random_forest(data)
    models['random_forest'] = rf_model
    all_results['random_forest'] = evaluate_model(rf_model, data, 'Random Forest')
    save_model(rf_model, 'random_forest', models_dir)

    # XGBoost
    if XGBOOST_AVAILABLE:
        xgb_model = train_xgboost(data)
        models['xgboost'] = xgb_model
        all_results['xgboost'] = evaluate_model(xgb_model, data, 'XGBoost')
        save_model(xgb_model, 'xgboost', models_dir)

    # LightGBM
    if LIGHTGBM_AVAILABLE:
        lgb_model = train_lightgbm(data)
        models['lightgbm'] = lgb_model
        all_results['lightgbm'] = evaluate_model(lgb_model, data, 'LightGBM')
        save_model(lgb_model, 'lightgbm', models_dir)

    # Guardar métricas
    metrics_df = save_metrics(all_results, results_dir / 'baseline_metrics.csv')

    # Guardar scaler
    scaler_path = models_dir / 'scaler.pkl'
    with open(scaler_path, 'wb') as f:
        pickle.dump(data['scaler'], f)
    print(f"✓ Scaler guardado: {scaler_path}")

    # Resumen final
    print("\n" + "="*70)
    print("RESUMEN DE MÉTRICAS (TEST SET)")
    print("="*70)
    test_metrics = metrics_df[metrics_df['split'] == 'Test'].sort_values('f1_score', ascending=False)
    print("\n", test_metrics.to_string(index=False))

    print("\n" + "="*70)
    print("ENTRENAMIENTO COMPLETADO")
    print("="*70)
