"""
Graph Algorithms: Shortest Path and Minimum Spanning Tree
Dijkstra's, Floyd's, Prim's, and Kruskal's algorithms
"""
import heapq
from collections import defaultdict

class Graph:
    """Weighted graph for shortest path algorithms"""
    def __init__(self):
        self.vertices = set()
        self.edges = defaultdict(list)
    
    def add_edge(self, u, v, weight):
        """Add weighted edge between vertices"""
        self.vertices.add(u)
        self.vertices.add(v)
        self.edges[u].append((v, weight))
        self.edges[v].append((u, weight))  # Undirected graph
    
    def add_directed_edge(self, u, v, weight):
        """Add directed weighted edge"""
        self.vertices.add(u)
        self.vertices.add(v)
        self.edges[u].append((v, weight))
    
    def get_neighbors(self, vertex):
        """Get neighbors of a vertex"""
        return self.edges[vertex]

def dijkstra(graph, start):
    """
    Dijkstra's shortest path algorithm - O((V + E) log V)
    Finds shortest path from start vertex to all other vertices
    """
    print(f"Dijkstra's algorithm starting from {start}")
    
    # Initialize distances and previous vertices
    distances = {vertex: float('infinity') for vertex in graph.vertices}
    previous = {vertex: None for vertex in graph.vertices}
    distances[start] = 0
    
    # Priority queue: (distance, vertex)
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_dist, current = heapq.heappop(pq)
        
        if current in visited:
            continue
        
        visited.add(current)
        print(f"  Visiting {current} with distance {current_dist}")
        
        # Check all neighbors
        for neighbor, weight in graph.get_neighbors(current):
            if neighbor in visited:
                continue
            
            new_dist = current_dist + weight
            
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))
                print(f"    Updated {neighbor}: distance = {new_dist}, via {current}")
    
    return distances, previous

def floyd_warshall(vertices, edges):
    """
    Floyd-Warshall algorithm - O(V³)
    Finds shortest paths between all pairs of vertices
    """
    print("Floyd-Warshall algorithm (all-pairs shortest path)")
    
    # Initialize distance matrix
    INF = float('infinity')
    dist = {}
    
    # Initialize with infinity
    for i in vertices:
        dist[i] = {}
        for j in vertices:
            if i == j:
                dist[i][j] = 0
            else:
                dist[i][j] = INF
    
    # Set direct edge weights
    for u, v, weight in edges:
        dist[u][v] = weight
        dist[v][u] = weight  # Undirected
    
    # Floyd-Warshall triple loop
    for k in vertices:
        print(f"  Considering vertex {k} as intermediate")
        for i in vertices:
            for j in vertices:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    old_dist = dist[i][j]
                    dist[i][j] = dist[i][k] + dist[k][j]
                    if old_dist == INF:
                        print(f"    Found path {i} -> {j} via {k}: distance = {dist[i][j]}")
                    else:
                        print(f"    Improved path {i} -> {j} via {k}: {old_dist} -> {dist[i][j]}")
    
    return dist

def prim_mst(graph):
    """
    Prim's Minimum Spanning Tree algorithm - O(E log V)
    Builds MST by growing tree from arbitrary start vertex
    """
    print("Prim's Minimum Spanning Tree algorithm")
    
    if not graph.vertices:
        return []
    
    # Start with arbitrary vertex
    start = next(iter(graph.vertices))
    mst_edges = []
    visited = {start}
    total_weight = 0
    
    # Priority queue: (weight, u, v)
    pq = []
    for neighbor, weight in graph.get_neighbors(start):
        heapq.heappush(pq, (weight, start, neighbor))
    
    print(f"  Starting from vertex {start}")
    
    while pq and len(visited) < len(graph.vertices):
        weight, u, v = heapq.heappop(pq)
        
        if v in visited:
            continue
        
        # Add edge to MST
        visited.add(v)
        mst_edges.append((u, v, weight))
        total_weight += weight
        
        print(f"  Added edge {u} -> {v} (weight: {weight})")
        
        # Add new edges to priority queue
        for neighbor, edge_weight in graph.get_neighbors(v):
            if neighbor not in visited:
                heapq.heappush(pq, (edge_weight, v, neighbor))
    
    print(f"  Total MST weight: {total_weight}")
    return mst_edges

class UnionFind:
    """Union-Find (Disjoint Set) data structure for Kruskal's algorithm"""
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}
    
    def find(self, x):
        """Find root with path compression"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        """Union by rank"""
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True

def kruskal_mst(vertices, edges):
    """
    Kruskal's Minimum Spanning Tree algorithm - O(E log E)
    Sorts edges by weight and uses Union-Find to detect cycles
    """
    print("Kruskal's Minimum Spanning Tree algorithm")
    
    # Sort edges by weight
    sorted_edges = sorted(edges, key=lambda x: x[2])
    print(f"  Sorted edges: {sorted_edges}")
    
    uf = UnionFind(vertices)
    mst_edges = []
    total_weight = 0
    
    for u, v, weight in sorted_edges:
        if uf.union(u, v):
            mst_edges.append((u, v, weight))
            total_weight += weight
            print(f"  Added edge {u} -> {v} (weight: {weight})")
        else:
            print(f"  Rejected edge {u} -> {v} (would create cycle)")
    
    print(f"  Total MST weight: {total_weight}")
    return mst_edges

def reconstruct_path(previous, start, end):
    """Reconstruct shortest path from previous array"""
    path = []
    current = end
    
    while current is not None:
        path.insert(0, current)
        current = previous[current]
    
    return path if path[0] == start else None

if __name__ == "__main__":
    print("=== Shortest Path Algorithms ===")
    
    # Create sample graph
    graph = Graph()
    graph.add_edge('A', 'B', 4)
    graph.add_edge('A', 'C', 2)
    graph.add_edge('B', 'C', 1)
    graph.add_edge('B', 'D', 5)
    graph.add_edge('C', 'D', 8)
    graph.add_edge('C', 'E', 10)
    graph.add_edge('D', 'E', 2)
    
    print("\nGraph edges:")
    all_edges = [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5), 
                 ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2)]
    for u, v, w in all_edges:
        print(f"  {u} -- {v} (weight: {w})")
    
    print("\n" + "="*50)
    print("Dijkstra's Algorithm:")
    distances, previous = dijkstra(graph, 'A')
    
    print(f"\nShortest distances from A:")
    for vertex in sorted(distances.keys()):
        if distances[vertex] != float('infinity'):
            path = reconstruct_path(previous, 'A', vertex)
            print(f"  A -> {vertex}: distance = {distances[vertex]}, path = {' -> '.join(path)}")
    
    print("\n" + "="*50)
    print("Floyd-Warshall Algorithm:")
    vertices = ['A', 'B', 'C', 'D', 'E']
    dist_matrix = floyd_warshall(vertices, all_edges)
    
    print(f"\nAll-pairs shortest distances:")
    for i in sorted(vertices):
        for j in sorted(vertices):
            if dist_matrix[i][j] != float('infinity'):
                print(f"  {i} -> {j}: {dist_matrix[i][j]}")
    
    print("\n" + "="*50)
    print("=== Minimum Spanning Tree Algorithms ===")
    
    print("\nPrim's Algorithm:")
    prim_mst_edges = prim_mst(graph)
    
    print("\nKruskal's Algorithm:")
    kruskal_mst_edges = kruskal_mst(vertices, all_edges)
    
    print(f"\nBoth algorithms found MST with same edges:")
    print(f"  Prim's MST: {prim_mst_edges}")
    print(f"  Kruskal's MST: {kruskal_mst_edges}")
    
    print("\n" + "="*50)
    print("=== Algorithm Comparison ===")
    print("Dijkstra's: Single-source shortest path, O((V + E) log V)")
    print("Floyd-Warshall: All-pairs shortest path, O(V³)")
    print("Prim's MST: Grows tree from vertex, O(E log V)")
    print("Kruskal's MST: Sorts edges, uses Union-Find, O(E log E)")
