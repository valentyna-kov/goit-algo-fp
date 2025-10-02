import heapq
import networkx as nx
import matplotlib.pyplot as plt

# Create a graph as an adjacency list: for each vertex - a dictionary {neighbor: weight}
G = {
    "A": {"B": 5, "C": 10},
    "B": {"A": 5, "D": 3, "E": 9},
    "C": {"A": 10, "D": 2},
    "D": {"B": 3, "C": 2, "E": 4},
    "E": {"D": 4, "F": 1},
    "F": {"E": 1}
} 

def dijkstra(graph: dict, start: str) -> tuple[dict, dict]:
    '''
    Finds shortest paths from start vertex to all other vertices in the graph.
        Args:
            graph: dict, adjacency list representation of the graph
            start: starting vertex
        Returns a tuple of two dictionaries:
            dist: dict, shortest distances from start to each vertex
            prev: dict, previous vertex in the shortest path
    '''
    dist = {v: float("inf") for v in graph}
    dist[start] = 0.0
    prev = {v: None for v in graph}
    heap = [(0.0, start)]  # (dist, vertex)

    while heap:
        d_u, u = heapq.heappop(heap)
        if d_u != dist[u]:              # obsolete entry
            continue
        for v, w in graph[u].items():
            if w < 0:
                raise ValueError("Weights must be non-negative for Dijkstra.")
            new_d = d_u + w
            if new_d < dist[v]:
                dist[v] = new_d
                prev[v] = u
                heapq.heappush(heap, (new_d, v))
    return dist, prev

def reconstruct_path(prev: dict, target: str) -> list[str]:
    '''
    Reconstructs the shortest path from the start vertex to the target vertex using the prev dictionary.
        Args:
            prev: dict, previous vertex in the shortest path
            target: target vertex
        Returns a list of vertices representing the path from start to target.
    '''
    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return list(reversed(path))

def draw_graph(graph: dict):
    '''
    Draws the graph using networkx and matplotlib.
        Args:
            graph: dict, adjacency list representation of the graph
        Returns: None
    '''
    G_nx = nx.Graph()
    for u, neighbors in graph.items():
        for v, w in neighbors.items():
            G_nx.add_edge(u, v, weight=w)
    pos = nx.spring_layout(G_nx)
    nx.draw(G_nx, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10)
    labels = nx.get_edge_attributes(G_nx, 'weight')
    nx.draw_networkx_edge_labels(G_nx, pos, edge_labels=labels)
    plt.show()

if __name__ == "__main__":
    start = "A"
    dist, prev = dijkstra(G, start)
    print("-" * 40)
    print(f"Start point: {start}")
    print("Shortest distances:")
    for v in sorted(G):
        d = dist[v]
        print(f"  {v}: {'∞' if d == float('inf') else d}")

    print("\nExamples of paths:")
    for v in sorted(G):
        if dist[v] == float("inf"):
            print(f"  {v}: unreachable")
        else:
            path = reconstruct_path(prev, v)
            print(f"  {v}: {' -> '.join(path)} (cost {dist[v]})")
    draw_graph(G)