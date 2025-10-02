import uuid
from heapq import heapify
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


def draw_tree(tree_root: Node, title: str | None = None):
    '''
    Draws the tree using networkx/matplotlib.
        Args:
            tree_root: root node of the tree (Node)
        Returns: None
    '''
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)
    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {n: data["label"] for n, data in tree.nodes(data=True)}
    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2200,
        node_color=colors,
        font_size=10,
        ax=ax,               
    )
    ax.set_axis_off()
    if title:
       fig.suptitle(title, x=0.02, y=0.98, ha="left", fontsize=14)

    plt.show()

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

def visualize_heap(arr: list, as_max_heap: bool = False):
    ''' visaulze a list as a binary heap
        Args:
            arr: input list
            as_max_heap: if True, visualize as max-heap; else min-heap
        Returns: None   
    '''
    if not arr:
        raise ValueError("Input list is empty")

    data = list(arr)  # Do not to modify the original list

    if as_max_heap:
        # Convert to max-heap by negating values
        data = [-x for x in data]
        heapify(data)
        data = [-x for x in data]
        title = "Binary Max-Heap"
    else:
        heapify(data)
        title = "Binary Min-Heap"

    root = heap_to_tree(data)
    draw_tree(root, title=title)


if __name__ == "__main__":
    arr = [23, 10, 7, 9, 3, 2, 5, 6, 1]
    visualize_heap(arr, as_max_heap=False)
    visualize_heap(arr, as_max_heap=True)