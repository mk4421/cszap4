"""
Hash Tables/Maps with collision resolution
Demonstrates chaining and probing collision resolution techniques
"""

class HashTableChaining:
    """Hash table with chaining for collision resolution"""
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]
    
    def _hash(self, key):
        """Simple hash function"""
        return hash(key) % self.size
    
    def insert(self, key, value):
        """Insert key-value pair"""
        index = self._hash(key)
        bucket = self.table[index]
        
        # Check if key already exists
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # Update existing
                print(f"Updated: {key} -> {value} at index {index}")
                return
        
        # Add new key-value pair
        bucket.append((key, value))
        print(f"Inserted: {key} -> {value} at index {index}")
    
    def get(self, key):
        """Retrieve value by key"""
        index = self._hash(key)
        bucket = self.table[index]
        
        for k, v in bucket:
            if k == key:
                print(f"Found: {key} -> {v} at index {index}")
                return v
        
        print(f"Key '{key}' not found")
        return None
    
    def delete(self, key):
        """Delete key-value pair"""
        index = self._hash(key)
        bucket = self.table[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                print(f"Deleted: {key} from index {index}")
                return v
        
        print(f"Key '{key}' not found")
        return None
    
    def display(self):
        """Display hash table contents"""
        print("Hash Table (Chaining):")
        for i, bucket in enumerate(self.table):
            if bucket:
                print(f"  Index {i}: {bucket}")

class HashTableProbing:
    """Hash table with linear probing for collision resolution"""
    def __init__(self, size=10):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
    
    def _hash(self, key):
        """Simple hash function"""
        return hash(key) % self.size
    
    def insert(self, key, value):
        """Insert key-value pair using linear probing"""
        index = self._hash(key)
        original_index = index
        
        while self.keys[index] is not None:
            if self.keys[index] == key:
                self.values[index] = value  # Update existing
                print(f"Updated: {key} -> {value} at index {index}")
                return
            
            index = (index + 1) % self.size
            if index == original_index:
                print("Hash table is full!")
                return
        
        self.keys[index] = key
        self.values[index] = value
        print(f"Inserted: {key} -> {value} at index {index}")
    
    def get(self, key):
        """Retrieve value by key using linear probing"""
        index = self._hash(key)
        original_index = index
        
        while self.keys[index] is not None:
            if self.keys[index] == key:
                print(f"Found: {key} -> {self.values[index]} at index {index}")
                return self.values[index]
            
            index = (index + 1) % self.size
            if index == original_index:
                break
        
        print(f"Key '{key}' not found")
        return None
    
    def display(self):
        """Display hash table contents"""
        print("Hash Table (Linear Probing):")
        for i in range(self.size):
            if self.keys[i] is not None:
                print(f"  Index {i}: {self.keys[i]} -> {self.values[i]}")

if __name__ == "__main__":
    print("=== Hash Table with Chaining ===")
    ht_chain = HashTableChaining(5)
    
    # Insert some values (some will collide)
    ht_chain.insert("apple", 10)
    ht_chain.insert("banana", 20)
    ht_chain.insert("orange", 30)
    ht_chain.insert("grape", 40)
    ht_chain.insert("kiwi", 50)
    
    ht_chain.display()
    
    # Retrieve values
    ht_chain.get("banana")
    ht_chain.get("mango")  # Not found
    
    # Delete a value
    ht_chain.delete("orange")
    ht_chain.display()
    
    print("\n" + "="*50)
    print("=== Hash Table with Linear Probing ===")
    ht_probe = HashTableProbing(7)
    
    # Insert some values
    ht_probe.insert("red", 100)
    ht_probe.insert("blue", 200)
    ht_probe.insert("green", 300)
    ht_probe.insert("yellow", 400)
    
    ht_probe.display()
    
    # Retrieve values
    ht_probe.get("blue")
    ht_probe.get("purple")  # Not found
    
    print("\n=== Complexity Analysis ===")
    print("Chaining:")
    print("  - Average case: O(1) for insert, search, delete")
    print("  - Worst case: O(n) when all keys hash to same bucket")
    print("\nLinear Probing:")
    print("  - Average case: O(1) for insert, search, delete")
    print("  - Worst case: O(n) when table becomes full or clustered")
