import heapq
import matplotlib.pyplot as plt
import networkx as nx

# ==========================
# CAMPUS GRAPH CLASS (Adjacency List)
# ==========================
class CampusGraph:
    def __init__(self, n):
        self.n = n  # Number of buildings/nodes
        self.graph = [[] for _ in range(n)]  # adjacency list: (neighbor, weight)

    def add_edge(self, u, v, w):
        """Add an undirected edge between u and v with weight w"""
        self.graph[u].append((v, w))
        self.graph[v].append((u, w))

    # --------------------------
    # DIJKSTRA'S ALGORITHM
    # --------------------------
    def dijkstra(self, start):
        dist = [float('inf')] * self.n
        dist[start] = 0
        prev = [None] * self.n
        pq = [(0, start)]

        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in self.graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    prev[v] = u
                    heapq.heappush(pq, (dist[v], v))
        return dist, prev

    # --------------------------
    # PRIM'S MINIMUM SPANNING TREE
    # --------------------------
    def prim_mst(self):
        visited = [False] * self.n
        min_heap = [(0, 0, -1)]  # (weight, node, parent)
        total_weight = 0
        edges_in_mst = []

        while min_heap:
            w, u, parent = heapq.heappop(min_heap)
            if visited[u]:
                continue
            visited[u] = True
            total_weight += w
            if parent != -1:
                edges_in_mst.append((parent, u, w))
            for v, weight in self.graph[u]:
                if not visited[v]:
                    heapq.heappush(min_heap, (weight, v, u))

        print("\nEdges in MST:")
        for u, v, w in edges_in_mst:
            print(f"{u} - {v} : {w}")
        print(f"Total weight of MST: {total_weight}")

        # Visualize MST
        highlight_edges = [(u, v) for u, v, w in edges_in_mst]
        self.show_graph(highlight_edges=highlight_edges, title="Minimum Spanning Tree (MST)")

    # --------------------------
    # GRAPH VISUALIZATION
    # --------------------------
    def show_graph(self, highlight_edges=None, title="Campus Graph"):
        G = nx.Graph()
        for u in range(self.n):
            for v, w in self.graph[u]:
                if u < v:  # avoid duplicate edges
                    G.add_edge(u, v, weight=w)

        pos = nx.spring_layout(G)  # positions for nodes
        plt.figure(figsize=(8,6))

        # Draw nodes
        nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue')
        # Draw all edges
        nx.draw_networkx_edges(G, pos, edgelist=G.edges(), width=2)
        # Highlight specific edges
        if highlight_edges:
            nx.draw_networkx_edges(G, pos, edgelist=highlight_edges, width=3, edge_color='red')
        # Draw labels
        nx.draw_networkx_labels(G, pos, font_size=12, font_color='black')
        # Draw edge weights
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

        plt.title(title)
        plt.axis('off')
        plt.show()

# ==========================
# MAIN MENU-DRIVEN PROGRAM
# ==========================
def main():
    print("=== Campus Path Finder ===")
    num_buildings = int(input("Enter number of buildings in campus: "))
    campus = CampusGraph(num_buildings)

    while True:
        print("\n--- Menu ---")
        print("1. Add Road between Buildings")
        print("2. Dijkstra Shortest Path")
        print("3. Minimum Spanning Tree (Prim)")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice=='1':
            u = int(input("Enter building u (0-indexed): "))
            v = int(input("Enter building v (0-indexed): "))
            w = int(input("Enter distance/weight: "))
            campus.add_edge(u, v, w)
            print(f"Edge added between {u} and {v} with weight {w}")
            campus.show_graph(title="Campus Graph")
        
        elif choice=='2':
            start = int(input("Enter start building (0-indexed): "))
            distances, prev = campus.dijkstra(start)
            print(f"\nShortest distances from building {start}:")
            for i, d in enumerate(distances):
                print(f"Building {i} : {d}")

            dest = int(input("Enter destination building to highlight shortest path: "))
            # Reconstruct path
            path_edges = []
            u = dest
            while prev[u] is not None:
                path_edges.append((prev[u], u))
                u = prev[u]
            campus.show_graph(highlight_edges=path_edges, title=f"Shortest Path from {start} to {dest}")
        
        elif choice=='3':
            campus.prim_mst()
        
        elif choice=='4':
            print("Exiting Campus Path Finder.")
            break
        
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
