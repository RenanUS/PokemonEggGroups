import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from collections import deque

df = pd.read_csv("pokemon_graph_edges.csv")

G = nx.DiGraph()
for _, row in df.iterrows():
    G.add_edge(row['source'], row['target'], type=row['type'])


# BFS (Busca em Largura)
def bfs_pokemon(grafo, inicio):
    visitado = set()
    fila = deque()

    visitado.add(inicio)
    fila.append(inicio)

    print("BFS:")
    while fila:
        vertice = fila.popleft()
        print(vertice)  # processa o vértice

        for vizinho in grafo.neighbors(vertice):
            if vizinho not in visitado:
                visitado.add(vizinho)
                fila.append(vizinho)


# DFS (Busca em Profundidade) – Recursiva
def dfs_pokemon(grafo, vertice, visitado=None):
    if visitado is None:
        visitado = set()

    visitado.add(vertice)
    print(vertice)  # processa o vértice

    for vizinho in grafo.neighbors(vertice):
        if vizinho not in visitado:
            dfs_pokemon(grafo, vizinho, visitado)


bfs_pokemon(G, 'ditto')
print("\nDFS:")
dfs_pokemon(G, 'ditto')

pos = nx.kamada_kawai_layout(G)

center = pos['ditto']
for k in pos:
    pos[k][0] -= center[0]
    pos[k][1] -= center[1]

edge_colors = {
    "egg_group": "#1f78b4",
    "evolution": "#33a02c",
    "both": "#ff7f00"
}
edge_groups = {k: [] for k in edge_colors}
for u, v, data in G.edges(data=True):
    edge_groups[data["type"]].append((u, v))

node_sizes = [200 + 50 * G.degree(n) for n in G.nodes()]
node_colors = ['#FF3300' if n == 'ditto' else '#FFCC00' for n in G.nodes()]

plt.figure(figsize=(16, 12))
nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, edgecolors='black')

for edge_type, edges in edge_groups.items():
    nx.draw_networkx_edges(
        G, pos,
        edgelist=edges,
        edge_color=edge_colors[edge_type],
        arrows=True,
        arrowstyle='-|>',
        width=1.5,
        connectionstyle='arc3,rad=0.3'
    )

nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold')

legend_handles = [mpatches.Patch(color=c, label=l) for l, c in edge_colors.items()]
plt.legend(handles=legend_handles, loc="upper right")

plt.title("Pokémon - Relações de Evolução e Grupo de Ovo com Ditto no Centro", fontsize=14)
plt.axis("off")
plt.tight_layout()
plt.show()