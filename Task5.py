import uuid
from heapq import heapify
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph: nx.DiGraph, node: Node, pos: dict, x: float = 0.0, y: float = 0.0, layer: int = 1) -> nx.DiGraph:
    '''
    Add edges to the graph and calculate positions
        Args:
            graph: networkx graph
            node: current node (Node)
            pos: dict of positions
            x, y: current position
            layer: current layer in the tree (for spacing)
        Returns: graph with edges added
    '''
    if node is None:
        return graph

    graph.add_node(node.id, color=node.color, label=str(node.val))

    if node.left:
        graph.add_edge(node.id, node.left.id)
        l = x - 1 / (2 ** layer)
        pos[node.left.id] = (l, y - 1)
        add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

    if node.right:
        graph.add_edge(node.id, node.right.id)
        r = x + 1 / (2 ** layer)
        pos[node.right.id] = (r, y - 1)
        add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def heap_to_tree(heap_array: list) -> Node:
    '''
    Makes a binary tree from a heap array.
        Args:
            heap_array: list representing a binary heap
        Returns: root node of the binary tree (Node)
    '''
    if not heap_array:
        raise ValueError("Heap is empty")

    nodes = [Node(val) for val in heap_array]
    n = len(nodes)
    for i in range(n):
        li, ri = 2 * i + 1, 2 * i + 2
        if li < n:
            nodes[i].left = nodes[li]
        if ri < n:
            nodes[i].right = nodes[ri]
    return nodes[0]

def build_graph(root: Node)-> tuple[nx.DiGraph, dict, list, dict]:
    '''
    builds a networkx graph from the binary tree.
        Args:
            root: root node of the tree (Node)
        Returns: tuple (graph, positions, node_ids, labels)
    '''
    G = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(G, root, pos)
    node_ids = list(G.nodes())
    labels = {nid: G.nodes[nid].get("label", "") for nid in node_ids}
    return G, pos, node_ids, labels

def dfs_iterative(root: Node) -> list[Node]:
    '''
    Dfs_iterative stack-based, returns list of Nodes in visit order.
        Args:
            root: root node of the tree (Node)
        Returns: list of nodes in DFS order
    '''
    if root is None:
        return []
    order = []
    stack = [root]
    while stack:
        v = stack.pop()
        order.append(v)
        if v.right: stack.append(v.right)
        if v.left:  stack.append(v.left)
    return order

def bfs_iterative(root: Node) -> list[Node]:
    '''BFS queue-based, returns list of Nodes in visit order.
        Args:
            root: root node of the tree (Node)
        Returns: list of nodes in BFS order
    '''
    if root is None:
        return []
    order = []
    q = deque([root])
    while q:
        v = q.popleft()
        order.append(v)
        if v.left:  q.append(v.left)
        if v.right: q.append(v.right)
    return order

def _hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def _rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    r, g, b = rgb
    return "#{:02X}{:02X}{:02X}".format(r, g, b)

def make_hex_gradient(n: int, start_hex: str = "#0A1F33", end_hex: str = "#A7D3FF") -> list[str]:
    '''
    Generates a list of n hex colors forming a gradient from start_hex to end_hex.
        Args:
            n: number of colors to generate
            start_hex: starting color in hex format
            end_hex: ending color in hex format
        Returns: list of hex color strings
    '''
    if n <= 0:
        return []
    r1, g1, b1 = _hex_to_rgb(start_hex)
    r2, g2, b2 = _hex_to_rgb(end_hex)
    if n == 1:
        return [start_hex]
    out = []
    for i in range(n):
        t = i / (n - 1)
        r = round(r1 + (r2 - r1) * t)
        g = round(g1 + (g2 - g1) * t)
        b = round(b1 + (b2 - b1) * t)
        out.append(_rgb_to_hex((r, g, b)))
    return out

def draw_traversal(root: Node, mode: str = "dfs",
                          start_hex: str = "#274C77", end_hex: str = "#A7D3FF",
                          title_left: bool = True) -> None:
    '''Draws two graphs: DFS and BFS colored by visit order.'''

    G, pos, node_ids, labels = build_graph(root)

    if mode.lower() == "dfs":
        order = dfs_iterative(root)
        title = "DFS — order deep (dark→light)"
    elif mode.lower() == "bfs":
        order = bfs_iterative(root)
        title = "BFS — order wide (dark→light)"
    else:
        raise ValueError("mode must be 'dfs' or 'bfs'")

    palette = make_hex_gradient(len(order), start_hex, end_hex)
    color_by_id = {node.id: palette[i] for i, node in enumerate(order)}
    colors = [color_by_id.get(nid, "#E6E6E6") for nid in node_ids]

    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    nx.draw(
        G, pos=pos, labels=labels, arrows=False,
        node_size=2200, node_color=colors, font_size=10, ax=ax
    )
    ax.set_axis_off()
    fig.suptitle(title, x=0.02 if title_left else 0.5,
                 y=0.98, ha="left" if title_left else "center",
                 fontsize=14)
    plt.show()


def visualize_heap_traversal(arr: list[int], mode: str = "dfs", as_max_heap: bool = False,
                                    start_hex: str = "#274C77", end_hex: str = "#A7D3FF") -> None:
    '''
    Visualizes a binary heap and its traversal (DFS or BFS).
        Args:
            arr: list of integers to form the heap
            mode: "dfs" or "bfs" for traversal type
            as_max_heap: if True, treats arr as a max-heap; else as min-heap
            start_hex: starting color for gradient
            end_hex: ending color for gradient      
        Returns: None    
    '''
    data = list(arr)
    if as_max_heap:
        data = [-x for x in data]; heapify(data); data = [-x for x in data]
        heap_title = "Binary Heap (Max)"
    else:
        heapify(data)
        heap_title = "Binary Heap (Min)" 
    root = heap_to_tree(data)
    print(heap_title, "| mode:", mode.upper())
    draw_traversal(root, mode=mode, start_hex=start_hex, end_hex=end_hex, title_left=True)

if __name__ == "__main__":
    arr = [23, 10, 7, 9, 3, 2, 5, 6, 1]
    visualize_heap_traversal(arr, mode="dfs", as_max_heap=False)
    visualize_heap_traversal(arr, mode="bfs", as_max_heap=False)