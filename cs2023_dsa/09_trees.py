"""
Trees: Binary, n-ary, search trees, and balanced trees
"""

class TreeNode:
    """Node for binary tree"""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class NaryTreeNode:
    """Node for n-ary tree"""
    def __init__(self, data):
        self.data = data
        self.children = []

class BinarySearchTree:
    """Binary Search Tree implementation"""
    def __init__(self):
        self.root = None
    
    def insert(self, data):
        """Insert a value into the BST"""
        if self.root is None:
            self.root = TreeNode(data)
            print(f"Inserted root: {data}")
        else:
            self._insert_recursive(self.root, data)
    
    def _insert_recursive(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = TreeNode(data)
                print(f"Inserted {data} to left of {node.data}")
            else:
                self._insert_recursive(node.left, data)
        elif data > node.data:
            if node.right is None:
                node.right = TreeNode(data)
                print(f"Inserted {data} to right of {node.data}")
            else:
                self._insert_recursive(node.right, data)
        else:
            print(f"Value {data} already exists")
    
    def search(self, data):
        """Search for a value in the BST"""
        return self._search_recursive(self.root, data)
    
    def _search_recursive(self, node, data):
        if node is None:
            return False
        
        if data == node.data:
            return True
        elif data < node.data:
            return self._search_recursive(node.left, data)
        else:
            return self._search_recursive(node.right, data)
    
    def inorder_traversal(self):
        """In-order traversal (left, root, right)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)
    
    def preorder_traversal(self):
        """Pre-order traversal (root, left, right)"""
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node, result):
        if node:
            result.append(node.data)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def postorder_traversal(self):
        """Post-order traversal (left, right, root)"""
        result = []
        self._postorder_recursive(self.root, result)
        return result
    
    def _postorder_recursive(self, node, result):
        if node:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.data)

class MinHeap:
    """Min-heap implementation (balanced binary tree)"""
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def insert(self, data):
        """Insert element into heap"""
        self.heap.append(data)
        self._heapify_up(len(self.heap) - 1)
        print(f"Inserted {data} into heap")
    
    def _heapify_up(self, i):
        """Maintain heap property upward"""
        while i > 0 and self.heap[self.parent(i)] > self.heap[i]:
            # Swap with parent
            parent_idx = self.parent(i)
            self.heap[i], self.heap[parent_idx] = self.heap[parent_idx], self.heap[i]
            i = parent_idx
    
    def extract_min(self):
        """Remove and return minimum element"""
        if not self.heap:
            return None
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        min_val = self.heap[0]
        self.heap[0] = self.heap.pop()  # Move last element to root
        self._heapify_down(0)
        print(f"Extracted minimum: {min_val}")
        return min_val
    
    def _heapify_down(self, i):
        """Maintain heap property downward"""
        while True:
            smallest = i
            left = self.left_child(i)
            right = self.right_child(i)
            
            if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
                smallest = left
            
            if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
                smallest = right
            
            if smallest != i:
                self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
                i = smallest
            else:
                break
    
    def display(self):
        """Display heap as array"""
        return f"Heap: {self.heap}"

class NaryTree:
    """N-ary tree implementation"""
    def __init__(self, root_data):
        self.root = NaryTreeNode(root_data)
    
    def add_child(self, parent_data, child_data):
        """Add child to a parent node"""
        parent_node = self._find_node(self.root, parent_data)
        if parent_node:
            parent_node.children.append(NaryTreeNode(child_data))
            print(f"Added {child_data} as child of {parent_data}")
        else:
            print(f"Parent {parent_data} not found")
    
    def _find_node(self, node, data):
        """Find a node with given data"""
        if node is None:
            return None
        
        if node.data == data:
            return node
        
        for child in node.children:
            result = self._find_node(child, data)
            if result:
                return result
        
        return None
    
    def display_tree(self, node=None, level=0):
        """Display tree structure"""
        if node is None:
            node = self.root
        
        print("  " * level + str(node.data))
        for child in node.children:
            self.display_tree(child, level + 1)

if __name__ == "__main__":
    print("=== Binary Search Tree ===")
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for value in values:
        bst.insert(value)
    
    print(f"In-order traversal (sorted): {bst.inorder_traversal()}")
    print(f"Pre-order traversal: {bst.preorder_traversal()}")
    print(f"Post-order traversal: {bst.postorder_traversal()}")
    
    print(f"Search 40: {bst.search(40)}")
    print(f"Search 90: {bst.search(90)}")
    
    print("\n=== Min Heap (Balanced Binary Tree) ===")
    heap = MinHeap()
    heap_values = [20, 15, 30, 10, 25, 5, 35]
    for value in heap_values:
        heap.insert(value)
    
    print(heap.display())
    
    print("Extracting elements in sorted order:")
    while heap.heap:
        heap.extract_min()
    
    print("\n=== N-ary Tree ===")
    tree = NaryTree("Root")
    tree.add_child("Root", "Child1")
    tree.add_child("Root", "Child2")
    tree.add_child("Root", "Child3")
    tree.add_child("Child1", "Grandchild1")
    tree.add_child("Child1", "Grandchild2")
    tree.add_child("Child2", "Grandchild3")
    
    print("Tree structure:")
    tree.display_tree()
