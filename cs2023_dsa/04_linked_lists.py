"""
Linked Lists: Single vs Double, Linear vs Circular
"""

class Node:
    """Node for singly linked list"""
    def __init__(self, data):
        self.data = data
        self.next = None

class DoublyNode:
    """Node for doubly linked list"""
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class SinglyLinkedList:
    """Singly linked list implementation"""
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
    
    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return " -> ".join(map(str, elements))

class DoublyLinkedList:
    """Doubly linked list implementation"""
    def __init__(self):
        self.head = None
        self.tail = None
    
    def append(self, data):
        new_node = DoublyNode(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
    
    def display_forward(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return " <-> ".join(map(str, elements))
    
    def display_backward(self):
        elements = []
        current = self.tail
        while current:
            elements.append(current.data)
            current = current.prev
        return " <-> ".join(map(str, elements))

class CircularLinkedList:
    """Circular linked list implementation"""
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = new_node  # Point to itself
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head
    
    def display(self, max_iterations=10):
        if not self.head:
            return "Empty"
        
        elements = []
        current = self.head
        count = 0
        while count < max_iterations:
            elements.append(current.data)
            current = current.next
            count += 1
            if current == self.head and count > 1:
                elements.append("(back to start)")
                break
        return " -> ".join(map(str, elements))

if __name__ == "__main__":
    print("=== Singly Linked List ===")
    sll = SinglyLinkedList()
    sll.append(1)
    sll.append(2)
    sll.append(3)
    print(f"Singly linked: {sll.display()}")
    
    print("\n=== Doubly Linked List ===")
    dll = DoublyLinkedList()
    dll.append(1)
    dll.append(2)
    dll.append(3)
    print(f"Forward: {dll.display_forward()}")
    print(f"Backward: {dll.display_backward()}")
    
    print("\n=== Circular Linked List ===")
    cll = CircularLinkedList()
    cll.append(1)
    cll.append(2)
    cll.append(3)
    print(f"Circular: {cll.display()}")
