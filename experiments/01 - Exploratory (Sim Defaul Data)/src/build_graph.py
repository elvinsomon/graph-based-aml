"""
Script para construir el grafo de transacciones bancarias a partir de los datos de AMLSim.

Este script:
1. Carga el archivo transactions.csv
2. Construye un grafo dirigido ponderado donde:
   - Nodos = Cuentas bancarias (acct_id)
   - Aristas = Transacciones (dirigidas de orig_acct -> bene_acct)
   - Pesos = Monto de la transacción (base_amt)
3. Guarda el grafo serializado en formato pickle para uso posterior
"""

import pandas as pd
import networkx as nx
import pickle
from pathlib import Path
import sys

def build_transaction_graph(transactions_path, output_path):
    """
    Construye un grafo dirigido ponderado a partir de las transacciones.

    Args:
        transactions_path (str): Ruta al archivo transactions.csv
        output_path (str): Ruta donde guardar el grafo serializado

    Returns:
        nx.DiGraph: Grafo de transacciones construido
    """
    print("="*70)
    print("CONSTRUCCIÓN DEL GRAFO DE TRANSACCIONES")
    print("="*70)

    # Cargar datos de transacciones
    print(f"\n1. Cargando transacciones desde: {transactions_path}")
    transactions = pd.read_csv(transactions_path)
    print(f"   ✓ Transacciones cargadas: {len(transactions):,}")

    # Crear grafo dirigido
    print("\n2. Construyendo grafo dirigido ponderado...")
    G = nx.DiGraph()

    # Agregar aristas con atributos
    for _, row in transactions.iterrows():
        orig = row['orig_acct']
        bene = row['bene_acct']
        amount = row['base_amt']

        # Si ya existe una arista entre estos nodos, agregar el monto
        if G.has_edge(orig, bene):
            G[orig][bene]['weight'] += amount
            G[orig][bene]['count'] += 1
        else:
            G.add_edge(orig, bene, weight=amount, count=1)

    print(f"   ✓ Grafo construido exitosamente")
    print(f"   - Nodos (cuentas): {G.number_of_nodes():,}")
    print(f"   - Aristas (relaciones de transacción): {G.number_of_edges():,}")

    # Estadísticas del grafo
    print("\n3. Estadísticas del grafo:")
    print(f"   - Densidad: {nx.density(G):.6f}")
    print(f"   - Componentes débilmente conexas: {nx.number_weakly_connected_components(G)}")

    # Grados
    in_degrees = [d for n, d in G.in_degree()]
    out_degrees = [d for n, d in G.out_degree()]

    print(f"\n4. Distribución de grados:")
    print(f"   In-degree:")
    print(f"     - Promedio: {sum(in_degrees)/len(in_degrees):.2f}")
    print(f"     - Máximo: {max(in_degrees)}")
    print(f"   Out-degree:")
    print(f"     - Promedio: {sum(out_degrees)/len(out_degrees):.2f}")
    print(f"     - Máximo: {max(out_degrees)}")

    # Guardar grafo
    print(f"\n5. Guardando grafo en: {output_path}")
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'wb') as f:
        pickle.dump(G, f, protocol=pickle.HIGHEST_PROTOCOL)

    print(f"   ✓ Grafo guardado exitosamente")

    print("\n" + "="*70)
    print("CONSTRUCCIÓN COMPLETADA")
    print("="*70)

    return G


if __name__ == "__main__":
    # Rutas relativas al directorio del experimento
    base_dir = Path(__file__).parent.parent

    transactions_path = base_dir / "data/raw/transactions.csv"
    output_path = base_dir / "data/graphs/transaction_graph.gpickle"

    # Verificar que existe el archivo de entrada
    if not transactions_path.exists():
        print(f"ERROR: No se encuentra el archivo {transactions_path}")
        sys.exit(1)

    # Construir grafo
    G = build_transaction_graph(transactions_path, output_path)

    print(f"\nPara cargar el grafo en el futuro:")
    print(f"  import pickle")
    print(f"  with open('{output_path}', 'rb') as f:")
    print(f"      G = pickle.load(f)")
