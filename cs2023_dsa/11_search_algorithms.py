"""
Search Algorithms: Linear, Binary, and Tree Search
Demonstrates O(n), O(log n) complexity algorithms
"""
import math

def linear_search(arr, target):
    """
    Linear/Sequential search - O(n) complexity
    Searches through array element by element
    """
    print(f"Linear search for {target} in {arr}")
    comparisons = 0
    
    for i in range(len(arr)):
        comparisons += 1
        print(f"  Step {comparisons}: Checking index {i}, value = {arr[i]}")
        
        if arr[i] == target:
            print(f"  Found {target} at index {i} after {comparisons} comparisons")
            return i
    
    print(f"  {target} not found after {comparisons} comparisons")
    return -1

def binary_search(arr, target):
    """
    Binary search - O(log₂ n) complexity
    Requires sorted array, divides search space in half each time
    """
    print(f"Binary search for {target} in {arr}")
    left, right = 0, len(arr) - 1
    comparisons = 0
    
    while left <= right:
        comparisons += 1
        mid = (left + right) // 2
        mid_val = arr[mid]
        
        print(f"  Step {comparisons}: Checking middle index {mid}, value = {mid_val}")
        print(f"    Search range: [{left}...{right}]")
        
        if mid_val == target:
            print(f"  Found {target} at index {mid} after {comparisons} comparisons")
            return mid
        elif mid_val < target:
            print(f"    {mid_val} < {target}, searching right half")
            left = mid + 1
        else:
            print(f"    {mid_val} > {target}, searching left half")
            right = mid - 1
    
    print(f"  {target} not found after {comparisons} comparisons")
    return -1

def binary_search_recursive(arr, target, left=0, right=None, depth=0):
    """
    Recursive binary search implementation
    """
    if right is None:
        right = len(arr) - 1
        print(f"Recursive binary search for {target} in {arr}")
    
    if left > right:
        print(f"  Depth {depth}: Target {target} not found")
        return -1
    
    mid = (left + right) // 2
    mid_val = arr[mid]
    
    print(f"  Depth {depth}: Checking index {mid}, value = {mid_val}, range [{left}...{right}]")
    
    if mid_val == target:
        print(f"  Found {target} at index {mid} at depth {depth}")
        return mid
    elif mid_val < target:
        print(f"    {mid_val} < {target}, searching right half")
        return binary_search_recursive(arr, target, mid + 1, right, depth + 1)
    else:
        print(f"    {mid_val} > {target}, searching left half")
        return binary_search_recursive(arr, target, left, mid - 1, depth + 1)

class TreeNode:
    """Node for binary search tree"""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def depth_first_search(root, target, path=None):
    """
    Depth-first search in binary tree - O(log n) for balanced tree
    """
    if path is None:
        path = []
        print(f"DFS search for {target}")
    
    if root is None:
        return False, path
    
    path.append(root.data)
    print(f"  Visiting node: {root.data}, path: {' -> '.join(map(str, path))}")
    
    if root.data == target:
        print(f"  Found {target}!")
        return True, path
    
    # Search left subtree
    found, final_path = depth_first_search(root.left, target, path.copy())
    if found:
        return True, final_path
    
    # Search right subtree
    found, final_path = depth_first_search(root.right, target, path.copy())
    if found:
        return True, final_path
    
    return False, path

def breadth_first_search(root, target):
    """
    Breadth-first search in binary tree - O(log n) for balanced tree
    """
    if root is None:
        return False
    
    print(f"BFS search for {target}")
    queue = [root]
    level = 0
    
    while queue:
        level_size = len(queue)
        level_nodes = []
        
        print(f"  Level {level}: ", end="")
        
        for _ in range(level_size):
            node = queue.pop(0)
            level_nodes.append(str(node.data))
            
            if node.data == target:
                print(f"Found {target} at level {level}!")
                return True
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        print(" -> ".join(level_nodes))
        level += 1
    
    print(f"  {target} not found in tree")
    return False

def create_sample_tree():
    """Create a sample binary search tree"""
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.right = TreeNode(70)
    root.left.left = TreeNode(20)
    root.left.right = TreeNode(40)
    root.right.left = TreeNode(60)
    root.right.right = TreeNode(80)
    return root

def compare_search_performance():
    """Compare performance of different search algorithms"""
    print("=== Search Performance Comparison ===")
    
    # Test arrays of different sizes
    sizes = [10, 100, 1000]
    
    for size in sizes:
        arr = list(range(1, size + 1))  # Sorted array
        target = size // 2  # Middle element
        
        print(f"\nArray size: {size}, Target: {target}")
        
        # Linear search comparisons (worst case)
        linear_comparisons = size  # In worst case
        print(f"  Linear search (worst case): {linear_comparisons} comparisons")
        
        # Binary search comparisons
        binary_comparisons = math.ceil(math.log2(size))
        print(f"  Binary search: ≤{binary_comparisons} comparisons")
        
        efficiency = linear_comparisons / binary_comparisons if binary_comparisons > 0 else 1
        print(f"  Binary search is ~{efficiency:.1f}x faster")

if __name__ == "__main__":
    print("=== Linear Search (O(n)) ===")
    unsorted_array = [64, 34, 25, 12, 22, 11, 90]
    linear_search(unsorted_array, 22)
    linear_search(unsorted_array, 99)  # Not found
    
    print("\n" + "="*50)
    print("=== Binary Search (O(log₂ n)) ===")
    sorted_array = [11, 12, 22, 25, 34, 64, 90]
    binary_search(sorted_array, 25)
    binary_search(sorted_array, 99)  # Not found
    
    print("\n" + "="*30)
    print("=== Recursive Binary Search ===")
    binary_search_recursive(sorted_array, 34)
    
    print("\n" + "="*50)
    print("=== Tree Search Algorithms ===")
    tree_root = create_sample_tree()
    
    print("\nDepth-First Search (DFS):")
    depth_first_search(tree_root, 40)
    
    print("\nBreadth-First Search (BFS):")
    breadth_first_search(tree_root, 60)
    
    compare_search_performance()
