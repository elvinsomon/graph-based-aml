"""
Script para extraer features manuales del grafo de transacciones.

Extrae características basadas en:
1. Métricas de red (grados, centralidades, clustering)
2. Características transaccionales (montos, conteos)
3. Labels de fraude (desde alert_accounts.csv)

Similar al approach del Lab01 de clase (blogs.ipynb).
"""

import pandas as pd
import networkx as nx
import pickle
import numpy as np
from pathlib import Path
import sys
from tqdm import tqdm

def load_graph(graph_path):
    """Carga el grafo serializado."""
    print(f"Cargando grafo desde: {graph_path}")
    with open(graph_path, 'rb') as f:
        G = pickle.load(f)
    print(f"  ✓ Grafo cargado: {G.number_of_nodes():,} nodos, {G.number_of_edges():,} aristas")
    return G


def extract_degree_features(G):
    """Extrae features basados en grados del grafo."""
    print("\n1. Extrayendo features de grado...")

    features = {}
    for node in tqdm(G.nodes(), desc="  Grados"):
        features[node] = {
            'in_degree': G.in_degree(node),
            'out_degree': G.out_degree(node),
            'total_degree': G.in_degree(node) + G.out_degree(node)
        }

    return pd.DataFrame.from_dict(features, orient='index')


def extract_centrality_features(G):
    """Extrae features de centralidad (similar a Lab01)."""
    print("\n2. Extrayendo features de centralidad...")

    print("  - Degree centrality...")
    degree_cent = nx.degree_centrality(G)

    print("  - Betweenness centrality...")
    betweenness_cent = nx.betweenness_centrality(G)

    print("  - Closeness centrality...")
    closeness_cent = nx.closeness_centrality(G)

    print("  - Eigenvector centrality...")
    try:
        eigenvector_cent = nx.eigenvector_centrality(G, max_iter=1000)
    except:
        print("    ⚠ Eigenvector centrality falló, usando valores por defecto")
        eigenvector_cent = {node: 0 for node in G.nodes()}

    features = {}
    for node in G.nodes():
        features[node] = {
            'degree_centrality': degree_cent.get(node, 0),
            'betweenness_centrality': betweenness_cent.get(node, 0),
            'closeness_centrality': closeness_cent.get(node, 0),
            'eigenvector_centrality': eigenvector_cent.get(node, 0)
        }

    return pd.DataFrame.from_dict(features, orient='index')


def extract_clustering_features(G):
    """Extrae clustering coefficient."""
    print("\n3. Extrayendo clustering coefficient...")

    # Para grafos dirigidos, usar clustering sin dirección
    G_undirected = G.to_undirected()
    clustering_coef = nx.clustering(G_undirected)

    features = {}
    for node in G.nodes():
        features[node] = {
            'clustering_coefficient': clustering_coef.get(node, 0)
        }

    return pd.DataFrame.from_dict(features, orient='index')


def extract_transaction_features(G, transactions_df):
    """Extrae features basados en transacciones (montos, conteos)."""
    print("\n4. Extrayendo features transaccionales...")

    features = {}

    for node in tqdm(G.nodes(), desc="  Transacciones"):
        # Transacciones de salida
        out_edges = list(G.out_edges(node, data=True))
        out_amounts = [e[2]['weight'] for e in out_edges]
        out_counts = [e[2]['count'] for e in out_edges]

        # Transacciones de entrada
        in_edges = list(G.in_edges(node, data=True))
        in_amounts = [e[2]['weight'] for e in in_edges]
        in_counts = [e[2]['count'] for e in in_edges]

        features[node] = {
            # Montos
            'total_amount_out': sum(out_amounts) if out_amounts else 0,
            'total_amount_in': sum(in_amounts) if in_amounts else 0,
            'avg_amount_out': np.mean(out_amounts) if out_amounts else 0,
            'avg_amount_in': np.mean(in_amounts) if in_amounts else 0,
            'max_amount_out': max(out_amounts) if out_amounts else 0,
            'max_amount_in': max(in_amounts) if in_amounts else 0,
            'min_amount_out': min(out_amounts) if out_amounts else 0,
            'min_amount_in': min(in_amounts) if in_amounts else 0,

            # Conteos
            'tx_count_out': sum(out_counts) if out_counts else 0,
            'tx_count_in': sum(in_counts) if in_counts else 0,
            'tx_count_total': sum(out_counts) + sum(in_counts) if (out_counts or in_counts) else 0,

            # Ratios
            'amount_ratio_in_out': (sum(in_amounts) / sum(out_amounts)) if (out_amounts and sum(out_amounts) > 0) else 0,
        }

    return pd.DataFrame.from_dict(features, orient='index')


def add_fraud_labels(features_df, alert_accounts_path):
    """Agrega labels de fraude desde alert_accounts.csv."""
    print("\n5. Agregando labels de fraude...")

    # Cargar cuentas alertadas
    alert_accounts = pd.read_csv(alert_accounts_path)
    print(f"  ✓ Cuentas con alertas: {len(alert_accounts)}")

    # Crear columna is_fraud (1 si está en alert_accounts, 0 si no)
    features_df['is_fraud'] = 0
    features_df.loc[features_df.index.isin(alert_accounts['acct_id']), 'is_fraud'] = 1

    fraud_count = features_df['is_fraud'].sum()
    normal_count = len(features_df) - fraud_count

    print(f"  ✓ Labels agregados:")
    print(f"    - Cuentas fraudulentas: {fraud_count} ({fraud_count/len(features_df)*100:.2f}%)")
    print(f"    - Cuentas normales: {normal_count} ({normal_count/len(features_df)*100:.2f}%)")

    return features_df


def extract_all_features(graph_path, transactions_path, alert_accounts_path, output_path):
    """Pipeline completo de extracción de features."""
    print("="*70)
    print("EXTRACCIÓN DE FEATURES MANUALES")
    print("="*70)

    # Cargar grafo y datos
    G = load_graph(graph_path)
    transactions_df = pd.read_csv(transactions_path)

    # Extraer diferentes tipos de features
    degree_features = extract_degree_features(G)
    centrality_features = extract_centrality_features(G)
    clustering_features = extract_clustering_features(G)
    transaction_features = extract_transaction_features(G, transactions_df)

    # Combinar todos los features
    print("\n6. Combinando features...")
    features_df = pd.concat([
        degree_features,
        centrality_features,
        clustering_features,
        transaction_features
    ], axis=1)

    features_df.index.name = 'acct_id'

    print(f"  ✓ Features combinados: {len(features_df)} cuentas, {len(features_df.columns)} features")

    # Agregar labels
    features_df = add_fraud_labels(features_df, alert_accounts_path)

    # Guardar
    print(f"\n7. Guardando features en: {output_path}")
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    features_df.to_csv(output_path)

    print(f"  ✓ Features guardados exitosamente")

    # Resumen
    print("\n" + "="*70)
    print("RESUMEN DE FEATURES EXTRAÍDOS")
    print("="*70)
    print(f"\nTotal de features: {len(features_df.columns)}")
    print(f"\nColumnas:")
    for col in features_df.columns:
        print(f"  - {col}")

    print("\n" + "="*70)
    print("EXTRACCIÓN COMPLETADA")
    print("="*70)

    return features_df


if __name__ == "__main__":
    # Rutas relativas al directorio del experimento
    base_dir = Path(__file__).parent.parent

    graph_path = base_dir / "data/graphs/transaction_graph.gpickle"
    transactions_path = base_dir / "data/raw/transactions.csv"
    alert_accounts_path = base_dir / "data/raw/alert_accounts.csv"
    output_path = base_dir / "data/processed/features_manual.csv"

    # Verificar archivos de entrada
    for path in [graph_path, transactions_path, alert_accounts_path]:
        if not path.exists():
            print(f"ERROR: No se encuentra el archivo {path}")
            print(f"\nAsegúrate de ejecutar primero build_graph.py")
            sys.exit(1)

    # Extraer features
    features_df = extract_all_features(graph_path, transactions_path, alert_accounts_path, output_path)

    print(f"\nPrimeras filas del dataset de features:")
    print(features_df.head())

    print(f"\nEstadísticas básicas:")
    print(features_df.describe())
