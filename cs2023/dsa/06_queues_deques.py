"""
Queues and Deques, Priority Queues
FIFO (First In, First Out) and priority-based data structures
"""
import heapq
from collections import deque

class Queue:
    """Simple queue implementation"""
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Add item to rear of queue"""
        self.items.append(item)
        print(f"Enqueued: {item}")
    
    def dequeue(self):
        """Remove and return front item"""
        if self.is_empty():
            print("Queue is empty!")
            return None
        item = self.items.pop(0)
        print(f"Dequeued: {item}")
        return item
    
    def front(self):
        """Return front item without removing"""
        if self.is_empty():
            return None
        return self.items[0]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    def display(self):
        if self.is_empty():
            return "Queue is empty"
        return f"Queue (front to rear): {self.items}"

class Deque:
    """Double-ended queue implementation"""
    def __init__(self):
        self.items = deque()
    
    def add_front(self, item):
        """Add item to front"""
        self.items.appendleft(item)
        print(f"Added to front: {item}")
    
    def add_rear(self, item):
        """Add item to rear"""
        self.items.append(item)
        print(f"Added to rear: {item}")
    
    def remove_front(self):
        """Remove from front"""
        if self.is_empty():
            print("Deque is empty!")
            return None
        item = self.items.popleft()
        print(f"Removed from front: {item}")
        return item
    
    def remove_rear(self):
        """Remove from rear"""
        if self.is_empty():
            print("Deque is empty!")
            return None
        item = self.items.pop()
        print(f"Removed from rear: {item}")
        return item
    
    def is_empty(self):
        return len(self.items) == 0
    
    def display(self):
        if self.is_empty():
            return "Deque is empty"
        return f"Deque: {list(self.items)}"

class PriorityQueue:
    """Heap-based priority queue implementation"""
    def __init__(self):
        self.heap = []
    
    def enqueue(self, item, priority):
        """Add item with priority (lower number = higher priority)"""
        heapq.heappush(self.heap, (priority, item))
        print(f"Enqueued: {item} with priority {priority}")
    
    def dequeue(self):
        """Remove and return highest priority item"""
        if self.is_empty():
            print("Priority queue is empty!")
            return None
        priority, item = heapq.heappop(self.heap)
        print(f"Dequeued: {item} (priority {priority})")
        return item
    
    def peek(self):
        """Return highest priority item without removing"""
        if self.is_empty():
            return None
        return self.heap[0][1]
    
    def is_empty(self):
        return len(self.heap) == 0
    
    def display(self):
        if self.is_empty():
            return "Priority queue is empty"
        return f"Priority queue: {[(priority, item) for priority, item in self.heap]}"

if __name__ == "__main__":
    print("=== Regular Queue (FIFO) ===")
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)
    print(f"Current queue: {queue.display()}")
    print(f"Front element: {queue.front()}")
    
    queue.dequeue()
    queue.dequeue()
    print(f"After dequeuing: {queue.display()}")
    
    print("\n=== Deque (Double-ended Queue) ===")
    dq = Deque()
    dq.add_rear(1)
    dq.add_front(2)
    dq.add_rear(3)
    dq.add_front(4)
    print(f"Current deque: {dq.display()}")
    
    dq.remove_front()
    dq.remove_rear()
    print(f"After removals: {dq.display()}")
    
    print("\n=== Priority Queue ===")
    pq = PriorityQueue()
    pq.enqueue("Low priority task", 3)
    pq.enqueue("High priority task", 1)
    pq.enqueue("Medium priority task", 2)
    pq.enqueue("Urgent task", 0)
    
    print(f"Current priority queue: {pq.display()}")
    print(f"Highest priority: {pq.peek()}")
    
    print("\nProcessing tasks by priority:")
    while not pq.is_empty():
        pq.dequeue()
