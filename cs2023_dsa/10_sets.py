"""
Sets - Mathematical set operations and implementations
"""

class SetImplementation:
    """Custom set implementation using list"""
    def __init__(self, elements=None):
        self.elements = []
        if elements:
            for element in elements:
                self.add(element)
    
    def add(self, element):
        """Add element to set (no duplicates)"""
        if element not in self.elements:
            self.elements.append(element)
    
    def remove(self, element):
        """Remove element from set"""
        if element in self.elements:
            self.elements.remove(element)
        else:
            raise KeyError(f"Element {element} not in set")
    
    def contains(self, element):
        """Check if element is in set"""
        return element in self.elements
    
    def size(self):
        """Return number of elements"""
        return len(self.elements)
    
    def is_empty(self):
        """Check if set is empty"""
        return len(self.elements) == 0
    
    def union(self, other):
        """Return union of two sets"""
        result = SetImplementation(self.elements)
        for element in other.elements:
            result.add(element)
        return result
    
    def intersection(self, other):
        """Return intersection of two sets"""
        result = SetImplementation()
        for element in self.elements:
            if element in other.elements:
                result.add(element)
        return result
    
    def difference(self, other):
        """Return difference of two sets (elements in self but not in other)"""
        result = SetImplementation()
        for element in self.elements:
            if element not in other.elements:
                result.add(element)
        return result
    
    def is_subset(self, other):
        """Check if this set is a subset of other"""
        for element in self.elements:
            if element not in other.elements:
                return False
        return True
    
    def is_superset(self, other):
        """Check if this set is a superset of other"""
        return other.is_subset(self)
    
    def __str__(self):
        return f"{{{', '.join(map(str, sorted(self.elements)))}}}"
    
    def __repr__(self):
        return self.__str__()

def demonstrate_python_sets():
    """Demonstrate Python's built-in set operations"""
    print("=== Python Built-in Sets ===")
    
    # Creating sets
    set1 = {1, 2, 3, 4, 5}
    set2 = {4, 5, 6, 7, 8}
    set3 = {1, 2, 3}
    
    print(f"Set 1: {set1}")
    print(f"Set 2: {set2}")
    print(f"Set 3: {set3}")
    
    # Set operations
    print(f"\nUnion (set1 ∪ set2): {set1.union(set2)}")
    print(f"Union (alternative): {set1 | set2}")
    
    print(f"\nIntersection (set1 ∩ set2): {set1.intersection(set2)}")
    print(f"Intersection (alternative): {set1 & set2}")
    
    print(f"\nDifference (set1 - set2): {set1.difference(set2)}")
    print(f"Difference (alternative): {set1 - set2}")
    
    print(f"\nSymmetric difference (set1 △ set2): {set1.symmetric_difference(set2)}")
    print(f"Symmetric difference (alternative): {set1 ^ set2}")
    
    # Subset and superset
    print(f"\nset3 ⊆ set1 (subset): {set3.issubset(set1)}")
    print(f"set1 ⊇ set3 (superset): {set1.issuperset(set3)}")
    
    # Membership testing
    print(f"\n3 ∈ set1: {3 in set1}")
    print(f"9 ∈ set1: {9 in set1}")

def demonstrate_custom_sets():
    """Demonstrate custom set implementation"""
    print("\n" + "="*50)
    print("=== Custom Set Implementation ===")
    
    # Creating custom sets
    custom_set1 = SetImplementation([1, 2, 3, 4, 5])
    custom_set2 = SetImplementation([4, 5, 6, 7, 8])
    custom_set3 = SetImplementation([1, 2])
    
    print(f"Custom Set 1: {custom_set1}")
    print(f"Custom Set 2: {custom_set2}")
    print(f"Custom Set 3: {custom_set3}")
    
    # Set operations
    union_result = custom_set1.union(custom_set2)
    print(f"\nUnion: {union_result}")
    
    intersection_result = custom_set1.intersection(custom_set2)
    print(f"Intersection: {intersection_result}")
    
    difference_result = custom_set1.difference(custom_set2)
    print(f"Difference (set1 - set2): {difference_result}")
    
    # Subset testing
    print(f"\nset3 ⊆ set1: {custom_set3.is_subset(custom_set1)}")
    print(f"set1 ⊇ set3: {custom_set1.is_superset(custom_set3)}")
    
    # Adding and removing elements
    print(f"\nAdding 9 to set1...")
    custom_set1.add(9)
    print(f"Updated set1: {custom_set1}")
    
    print(f"Removing 2 from set1...")
    custom_set1.remove(2)
    print(f"Updated set1: {custom_set1}")

def set_applications():
    """Show practical applications of sets"""
    print("\n" + "="*50)
    print("=== Set Applications ===")
    
    # Finding unique elements
    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
    unique_numbers = list(set(numbers))
    print(f"Original list: {numbers}")
    print(f"Unique elements: {unique_numbers}")
    
    # Finding common friends
    alice_friends = {"Bob", "Charlie", "David", "Eve"}
    bob_friends = {"Alice", "Charlie", "Frank", "Grace"}
    common_friends = alice_friends.intersection(bob_friends)
    print(f"\nAlice's friends: {alice_friends}")
    print(f"Bob's friends: {bob_friends}")
    print(f"Common friends: {common_friends}")
    
    # Permission checking
    user_permissions = {"read", "write"}
    required_permissions = {"read", "write", "execute"}
    missing_permissions = required_permissions - user_permissions
    print(f"\nUser permissions: {user_permissions}")
    print(f"Required permissions: {required_permissions}")
    print(f"Missing permissions: {missing_permissions}")

if __name__ == "__main__":
    demonstrate_python_sets()
    demonstrate_custom_sets()
    set_applications()
    
    print("\n" + "="*50)
    print("=== Set Theory Properties ===")
    print("1. No duplicates: Each element appears only once")
    print("2. Unordered: No specific order of elements")
    print("3. Union: A ∪ B = all elements from both sets")
    print("4. Intersection: A ∩ B = common elements")
    print("5. Difference: A - B = elements in A but not in B")
    print("6. Subset: A ⊆ B = all elements of A are in B")
    print("7. Average time complexity for basic operations: O(1)")
