"""
Arrays: Numeric vs non-numeric, Single vs multidimensional
"""
import numpy as np

# Single-dimensional arrays (vectors)
def demonstrate_vectors():
    print("=== Single-dimensional Arrays (Vectors) ===")
    
    # Numeric array
    numeric_array = [1, 2, 3, 4, 5]
    print(f"Numeric array: {numeric_array}")
    
    # Non-numeric array (strings)
    string_array = ["apple", "banana", "cherry"]
    print(f"String array: {string_array}")
    
    # Character array
    char_array = ['a', 'b', 'c', 'd']
    print(f"Character array: {char_array}")

# Multi-dimensional arrays (matrices)
def demonstrate_matrices():
    print("\n=== Multi-dimensional Arrays (Matrices) ===")
    
    # 2D array using lists
    matrix_2d = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    print("2D Matrix (list of lists):")
    for row in matrix_2d:
        print(row)
    
    # Using NumPy for better matrix operations
    np_matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(f"\nNumPy 2D array:\n{np_matrix}")
    
    # 3D array
    array_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    print(f"\n3D array:\n{array_3d}")
    print(f"Shape: {array_3d.shape}")

# Array operations
def array_operations():
    print("\n=== Array Operations ===")
    
    arr = [1, 2, 3, 4, 5]
    print(f"Original array: {arr}")
    
    # Access elements
    print(f"First element: {arr[0]}")
    print(f"Last element: {arr[-1]}")
    
    # Modify elements
    arr[2] = 10
    print(f"After modification: {arr}")
    
    # Array slicing
    print(f"Slice [1:4]: {arr[1:4]}")

if __name__ == "__main__":
    demonstrate_vectors()
    demonstrate_matrices()
    array_operations()
