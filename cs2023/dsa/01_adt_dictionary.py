"""
Abstract Data Type (ADT) and Dictionary Operations
Demonstrates insert, delete, find operations
"""

class Dictionary:
    def __init__(self):
        self.data = {}
    
    def insert(self, key, value):
        """Insert a key-value pair"""
        self.data[key] = value
        print(f"Inserted: {key} -> {value}")
    
    def delete(self, key):
        """Delete a key-value pair"""
        if key in self.data:
            value = self.data.pop(key)
            print(f"Deleted: {key} -> {value}")
            return value
        else:
            print(f"Key '{key}' not found")
            return None
    
    def find(self, key):
        """Find a value by key"""
        if key in self.data:
            value = self.data[key]
            print(f"Found: {key} -> {value}")
            return value
        else:
            print(f"Key '{key}' not found")
            return None

# Example usage
if __name__ == "__main__":
    dictionary = Dictionary()
    
    # Insert operations
    dictionary.insert("name", "Alice")
    dictionary.insert("age", 30)
    dictionary.insert("city", "Tokyo")
    
    # Find operations
    dictionary.find("name")
    dictionary.find("country")  # Not found
    
    # Delete operations
    dictionary.delete("age")
    dictionary.delete("country")  # Not found
    
    print(f"Final dictionary: {dictionary.data}")
