"""
Graphs: Directed/Undirected, Adjacency List vs Matrix representation
"""

class GraphAdjacencyList:
    """Graph implementation using adjacency list"""
    def __init__(self, directed=False):
        self.directed = directed
        self.vertices = {}
    
    def add_vertex(self, vertex):
        """Add a vertex to the graph"""
        if vertex not in self.vertices:
            self.vertices[vertex] = []
            print(f"Added vertex: {vertex}")
    
    def add_edge(self, vertex1, vertex2, weight=1):
        """Add an edge between two vertices"""
        # Ensure both vertices exist
        self.add_vertex(vertex1)
        self.add_vertex(vertex2)
        
        # Add edge
        self.vertices[vertex1].append((vertex2, weight))
        if not self.directed:
            self.vertices[vertex2].append((vertex1, weight))
        
        direction = "directed" if self.directed else "undirected"
        print(f"Added {direction} edge: {vertex1} -> {vertex2} (weight: {weight})")
    
    def display(self):
        """Display the graph"""
        print(f"Graph ({'directed' if self.directed else 'undirected'}):")
        for vertex in self.vertices:
            neighbors = [f"{neighbor}({weight})" for neighbor, weight in self.vertices[vertex]]
            print(f"  {vertex}: {neighbors}")
    
    def get_neighbors(self, vertex):
        """Get neighbors of a vertex"""
        return self.vertices.get(vertex, [])

class GraphAdjacencyMatrix:
    """Graph implementation using adjacency matrix"""
    def __init__(self, vertices, directed=False):
        self.directed = directed
        self.vertices = vertices
        self.vertex_map = {v: i for i, v in enumerate(vertices)}
        self.matrix = [[0] * len(vertices) for _ in range(len(vertices))]
    
    def add_edge(self, vertex1, vertex2, weight=1):
        """Add an edge between two vertices"""
        if vertex1 in self.vertex_map and vertex2 in self.vertex_map:
            i = self.vertex_map[vertex1]
            j = self.vertex_map[vertex2]
            
            self.matrix[i][j] = weight
            if not self.directed:
                self.matrix[j][i] = weight
            
            direction = "directed" if self.directed else "undirected"
            print(f"Added {direction} edge: {vertex1} -> {vertex2} (weight: {weight})")
    
    def display(self):
        """Display the adjacency matrix"""
        print(f"Adjacency Matrix ({'directed' if self.directed else 'undirected'}):")
        
        # Print header
        print("    ", end="")
        for vertex in self.vertices:
            print(f"{vertex:4}", end="")
        print()
        
        # Print matrix with row labels
        for i, vertex in enumerate(self.vertices):
            print(f"{vertex:4}", end="")
            for j in range(len(self.vertices)):
                print(f"{self.matrix[i][j]:4}", end="")
            print()
    
    def get_neighbors(self, vertex):
        """Get neighbors of a vertex"""
        if vertex not in self.vertex_map:
            return []
        
        i = self.vertex_map[vertex]
        neighbors = []
        for j, weight in enumerate(self.matrix[i]):
            if weight > 0:
                neighbors.append((self.vertices[j], weight))
        return neighbors

def demonstrate_graph_types():
    """Demonstrate different types of graphs"""
    print("=== Graph Types ===")
    
    # Undirected, unweighted graph
    print("\n1. Undirected, Unweighted Graph:")
    g1 = GraphAdjacencyList(directed=False)
    g1.add_edge('A', 'B')
    g1.add_edge('B', 'C')
    g1.add_edge('C', 'A')
    g1.display()
    
    # Directed, weighted graph
    print("\n2. Directed, Weighted Graph:")
    g2 = GraphAdjacencyList(directed=True)
    g2.add_edge('X', 'Y', 5)
    g2.add_edge('Y', 'Z', 3)
    g2.add_edge('Z', 'X', 2)
    g2.display()

def compare_representations():
    """Compare adjacency list vs matrix representations"""
    print("\n=== Representation Comparison ===")
    
    vertices = ['A', 'B', 'C', 'D']
    
    # Adjacency List
    print("\nAdjacency List Representation:")
    graph_list = GraphAdjacencyList()
    graph_list.add_edge('A', 'B', 2)
    graph_list.add_edge('A', 'C', 4)
    graph_list.add_edge('B', 'D', 3)
    graph_list.add_edge('C', 'D', 1)
    graph_list.display()
    
    # Adjacency Matrix
    print("\nAdjacency Matrix Representation:")
    graph_matrix = GraphAdjacencyMatrix(vertices)
    graph_matrix.add_edge('A', 'B', 2)
    graph_matrix.add_edge('A', 'C', 4)
    graph_matrix.add_edge('B', 'D', 3)
    graph_matrix.add_edge('C', 'D', 1)
    graph_matrix.display()

if __name__ == "__main__":
    demonstrate_graph_types()
    compare_representations()
    
    print("\n=== Space and Time Complexity ===")
    print("Adjacency List:")
    print("  - Space: O(V + E) where V=vertices, E=edges")
    print("  - Add edge: O(1)")
    print("  - Check edge: O(degree of vertex)")
    print("\nAdjacency Matrix:")
    print("  - Space: O(V²)")
    print("  - Add edge: O(1)")
    print("  - Check edge: O(1)")
    print("\nAdjacency List is better for sparse graphs")
    print("Adjacency Matrix is better for dense graphs")
