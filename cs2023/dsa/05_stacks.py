"""
Stacks - LIFO (Last In, First Out) data structure
"""

class Stack:
    """Stack implementation using list"""
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Add item to top of stack"""
        self.items.append(item)
        print(f"Pushed: {item}")
    
    def pop(self):
        """Remove and return top item"""
        if self.is_empty():
            print("Stack is empty!")
            return None
        item = self.items.pop()
        print(f"Popped: {item}")
        return item
    
    def peek(self):
        """Return top item without removing it"""
        if self.is_empty():
            return None
        return self.items[-1]
    
    def is_empty(self):
        """Check if stack is empty"""
        return len(self.items) == 0
    
    def size(self):
        """Return number of items in stack"""
        return len(self.items)
    
    def display(self):
        """Display stack contents"""
        if self.is_empty():
            return "Stack is empty"
        return f"Stack (top to bottom): {self.items[::-1]}"

def balanced_parentheses(expression):
    """Check if parentheses are balanced using stack"""
    stack = Stack()
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in expression:
        if char in pairs.keys():  # Opening bracket
            stack.push(char)
        elif char in pairs.values():  # Closing bracket
            if stack.is_empty():
                return False
            if pairs[stack.pop()] != char:
                return False
    
    return stack.is_empty()

def reverse_string(text):
    """Reverse a string using stack"""
    stack = Stack()
    
    # Push all characters onto stack
    for char in text:
        stack.push(char)
    
    # Pop all characters to get reversed string
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    
    return reversed_text

if __name__ == "__main__":
    print("=== Stack Operations ===")
    stack = Stack()
    
    # Push operations
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print(f"Current stack: {stack.display()}")
    print(f"Top element: {stack.peek()}")
    print(f"Stack size: {stack.size()}")
    
    # Pop operations
    stack.pop()
    stack.pop()
    print(f"After popping: {stack.display()}")
    
    print("\n=== Stack Applications ===")
    
    # Balanced parentheses
    expressions = ["(())", "([{}])", "(()", "([)]"]
    for expr in expressions:
        result = balanced_parentheses(expr)
        print(f"'{expr}' is balanced: {result}")
    
    # String reversal
    original = "Hello World"
    reversed_str = reverse_string(original)
    print(f"Original: '{original}' -> Reversed: '{reversed_str}'")
