"""
Advanced Graph Algorithms: Transitive Closure and Topological Sort
Warshall's algorithm and topological ordering
"""
from collections import defaultdict, deque

def warshall_transitive_closure(vertices, edges):
    """
    Warshall's algorithm for transitive closure - O(V³)
    Determines reachability between all pairs of vertices
    """
    print("Warshall's Transitive Closure Algorithm")
    print("Determines which vertices can reach which other vertices")
    
    # Initialize reachability matrix
    reach = {}
    for i in vertices:
        reach[i] = {}
        for j in vertices:
            reach[i][j] = False
    
    # Set direct connections
    for u, v in edges:
        reach[u][v] = True
    
    # Set diagonal (vertex can reach itself)
    for v in vertices:
        reach[v][v] = True
    
    print(f"\nInitial reachability matrix:")
    print_matrix(reach, vertices, "Initial")
    
    # Warshall's algorithm: try each vertex as intermediate
    for k in vertices:
        print(f"\nConsidering vertex {k} as intermediate:")
        changes_made = False
        
        for i in vertices:
            for j in vertices:
                # If i can reach k and k can reach j, then i can reach j
                if not reach[i][j] and reach[i][k] and reach[k][j]:
                    reach[i][j] = True
                    changes_made = True
                    print(f"  {i} can now reach {j} via {k}")
        
        if changes_made:
            print_matrix(reach, vertices, f"After considering {k}")
        else:
            print(f"  No new reachable pairs found")
    
    return reach

def print_matrix(matrix, vertices, title):
    """Helper function to print reachability matrix"""
    print(f"  {title}:")
    print("    ", end="")
    for v in sorted(vertices):
        print(f"{v:>3}", end="")
    print()
    
    for i in sorted(vertices):
        print(f"  {i} ", end="")
        for j in sorted(vertices):
            symbol = "1" if matrix[i][j] else "0"
            print(f"{symbol:>3}", end="")
        print()

class DirectedGraph:
    """Directed graph for topological sort"""
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v):
        """Add directed edge from u to v"""
        self.graph[u].append(v)
        self.vertices.add(u)
        self.vertices.add(v)
    
    def get_indegree(self):
        """Calculate in-degree of all vertices"""
        indegree = {v: 0 for v in self.vertices}
        
        for u in self.graph:
            for v in self.graph[u]:
                indegree[v] += 1
        
        return indegree

def topological_sort_kahn(graph):
    """
    Topological sort using Kahn's algorithm - O(V + E)
    Uses in-degree and queue-based approach
    """
    print("Topological Sort using Kahn's Algorithm")
    print("Removes vertices with no incoming edges iteratively")
    
    # Calculate in-degrees
    indegree = graph.get_indegree()
    print(f"\nInitial in-degrees: {dict(sorted(indegree.items()))}")
    
    # Find vertices with no incoming edges
    queue = deque([v for v in indegree if indegree[v] == 0])
    print(f"Initial queue (in-degree 0): {list(queue)}")
    
    topo_order = []
    step = 1
    
    while queue:
        # Remove vertex with no incoming edges
        vertex = queue.popleft()
        topo_order.append(vertex)
        
        print(f"\nStep {step}: Process vertex {vertex}")
        print(f"  Current order: {topo_order}")
        
        # For each neighbor, reduce in-degree
        for neighbor in graph.graph[vertex]:
            indegree[neighbor] -= 1
            print(f"  Reduced in-degree of {neighbor} to {indegree[neighbor]}")
            
            # If in-degree becomes 0, add to queue
            if indegree[neighbor] == 0:
                queue.append(neighbor)
                print(f"  Added {neighbor} to queue (in-degree = 0)")
        
        step += 1
    
    # Check for cycles
    if len(topo_order) != len(graph.vertices):
        print(f"\nCycle detected! Only {len(topo_order)} of {len(graph.vertices)} vertices processed")
        return None
    
    print(f"\nTopological order: {topo_order}")
    return topo_order

def topological_sort_dfs(graph):
    """
    Topological sort using DFS - O(V + E)
    Uses recursive depth-first search and stack
    """
    print("\nTopological Sort using DFS")
    print("Uses depth-first search and processes vertices in reverse finish order")
    
    visited = set()
    stack = []
    
    def dfs_visit(vertex, path=None):
        if path is None:
            path = []
        
        if vertex in path:
            print(f"  Cycle detected: {' -> '.join(path + [vertex])}")
            return False
        
        if vertex in visited:
            return True
        
        visited.add(vertex)
        path.append(vertex)
        print(f"  Visiting {vertex}, path: {' -> '.join(path)}")
        
        # Visit all neighbors
        for neighbor in graph.graph[vertex]:
            if not dfs_visit(neighbor, path.copy()):
                return False
        
        # Add to stack when done with all neighbors
        stack.append(vertex)
        print(f"  Finished with {vertex}, added to stack")
        return True
    
    # Start DFS from all unvisited vertices
    for vertex in graph.vertices:
        if vertex not in visited:
            print(f"\nStarting DFS from {vertex}")
            if not dfs_visit(vertex):
                return None
    
    # Reverse the stack to get topological order
    topo_order = stack[::-1]
    print(f"\nStack (finish order): {stack}")
    print(f"Topological order (reversed): {topo_order}")
    return topo_order

def demonstrate_applications():
    """Show practical applications of these algorithms"""
    print("\n" + "="*60)
    print("=== Practical Applications ===")
    
    print("\nTransitive Closure Applications:")
    print("- Flight connectivity: Which cities can you reach from any city?")
    print("- Software dependencies: Which modules depend on others?")
    print("- Social networks: Who can influence whom?")
    print("- Access control: What resources can users access?")
    
    print("\nTopological Sort Applications:")
    print("- Course prerequisites: Order courses based on dependencies")
    print("- Build systems: Compile files in dependency order")
    print("- Task scheduling: Schedule tasks with dependencies")
    print("- Spreadsheet formulas: Calculate cells in correct order")

if __name__ == "__main__":
    print("=== Transitive Closure Example ===")
    
    # Create a directed graph for transitive closure
    vertices = ['A', 'B', 'C', 'D']
    edges = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('A', 'C')]
    
    print(f"Graph edges (directed): {edges}")
    reach_matrix = warshall_transitive_closure(vertices, edges)
    
    print(f"\nReachability results:")
    for i in sorted(vertices):
        reachable = [j for j in sorted(vertices) if reach_matrix[i][j] and i != j]
        print(f"  From {i}: can reach {reachable}")
    
    print("\n" + "="*60)
    print("=== Topological Sort Example ===")
    
    # Create DAG for topological sort (course prerequisites)
    dag = DirectedGraph()
    
    # Course dependencies
    prerequisites = [
        ('Math101', 'Math201'),
        ('Math101', 'Physics101'),
        ('Math201', 'Math301'),
        ('Physics101', 'Physics201'),
        ('Math301', 'ComputerScience'),
        ('Physics201', 'ComputerScience')
    ]
    
    print(f"Course prerequisites: {prerequisites}")
    for prereq, course in prerequisites:
        dag.add_edge(prereq, course)
    
    # Try Kahn's algorithm
    kahn_order = topological_sort_kahn(dag)
    
    # Try DFS-based algorithm
    dfs_order = topological_sort_dfs(dag)
    
    if kahn_order and dfs_order:
        print(f"\nKahn's algorithm order: {kahn_order}")
        print(f"DFS algorithm order: {dfs_order}")
        print("Both are valid topological orderings!")
    
    print("\n" + "="*40)
    print("=== Cycle Detection Example ===")
    
    # Create graph with cycle
    cyclic_graph = DirectedGraph()
    cyclic_edges = [('X', 'Y'), ('Y', 'Z'), ('Z', 'X')]  # Cycle: X -> Y -> Z -> X
    
    print(f"Graph with cycle: {cyclic_edges}")
    for u, v in cyclic_edges:
        cyclic_graph.add_edge(u, v)
    
    print("\nTrying topological sort on cyclic graph:")
    result = topological_sort_kahn(cyclic_graph)
    if result is None:
        print("Correctly detected that topological sort is impossible with cycles!")
    
    demonstrate_applications()
    
    print("\n" + "="*60)
    print("=== Algorithm Complexity Summary ===")
    print("Warshall's Transitive Closure: O(V³) time, O(V²) space")
    print("Topological Sort (Kahn's): O(V + E) time, O(V) space")
    print("Topological Sort (DFS): O(V + E) time, O(V) space")
