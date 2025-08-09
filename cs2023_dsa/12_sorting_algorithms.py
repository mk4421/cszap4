"""
Sorting Algorithms: O(n²) and O(n log n) complexity
Demonstrates stable vs unstable sorting
"""
import random
import time

def insertion_sort(arr, show_steps=True):
    """
    Insertion Sort - O(n²) complexity, stable
    Builds sorted array one element at a time
    """
    if show_steps:
        print(f"Insertion Sort: {arr}")
    
    arr = arr.copy()  # Don't modify original
    comparisons = 0
    swaps = 0
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        if show_steps:
            print(f"  Step {i}: Insert {key} into sorted portion {arr[:i]}")
        
        # Move elements greater than key one position ahead
        while j >= 0 and arr[j] > key:
            comparisons += 1
            arr[j + 1] = arr[j]
            j -= 1
            swaps += 1
        
        arr[j + 1] = key
        
        if show_steps:
            print(f"    Result: {arr}")
    
    if show_steps:
        print(f"  Comparisons: {comparisons}, Swaps: {swaps}")
    return arr

def selection_sort(arr, show_steps=True):
    """
    Selection Sort - O(n²) complexity, unstable
    Finds minimum element and places it at the beginning
    """
    if show_steps:
        print(f"Selection Sort: {arr}")
    
    arr = arr.copy()  # Don't modify original
    comparisons = 0
    swaps = 0
    
    for i in range(len(arr)):
        # Find minimum element in remaining unsorted array
        min_idx = i
        for j in range(i + 1, len(arr)):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap the found minimum element with first element
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1
        
        if show_steps:
            print(f"  Step {i + 1}: Min in {arr[i:]} is {arr[i]}, array: {arr}")
    
    if show_steps:
        print(f"  Comparisons: {comparisons}, Swaps: {swaps}")
    return arr

def quicksort(arr, show_steps=True, low=0, high=None, depth=0):
    """
    Quick Sort - O(n log n) average, O(n²) worst case, unstable
    Divide-and-conquer algorithm using pivot
    """
    if high is None:
        high = len(arr) - 1
        arr = arr.copy()  # Don't modify original
        if show_steps:
            print(f"Quick Sort: {arr}")
    
    if low < high:
        # Partition the array and get pivot index
        pivot_index = partition(arr, low, high, show_steps, depth)
        
        if show_steps:
            print(f"  Depth {depth}: Pivot {arr[pivot_index]} at index {pivot_index}")
            print(f"    Left subarray: {arr[low:pivot_index] if pivot_index > low else '[]'}")
            print(f"    Right subarray: {arr[pivot_index+1:high+1] if pivot_index < high else '[]'}")
        
        # Recursively sort elements before and after partition
        quicksort(arr, show_steps, low, pivot_index - 1, depth + 1)
        quicksort(arr, show_steps, pivot_index + 1, high, depth + 1)
    
    return arr if high == len(arr) - 1 else None

def partition(arr, low, high, show_steps, depth):
    """Partition function for quicksort"""
    pivot = arr[high]  # Choose last element as pivot
    i = low - 1  # Index of smaller element
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def merge_sort(arr, show_steps=True, depth=0):
    """
    Merge Sort - O(n log n) complexity, stable
    Divide-and-conquer algorithm that merges sorted subarrays
    """
    if len(arr) <= 1:
        return arr
    
    if depth == 0 and show_steps:
        print(f"Merge Sort: {arr}")
    
    # Divide
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    if show_steps:
        print(f"  Depth {depth}: Split {arr} into {left_half} and {right_half}")
    
    # Conquer
    left_sorted = merge_sort(left_half, show_steps, depth + 1)
    right_sorted = merge_sort(right_half, show_steps, depth + 1)
    
    # Merge
    merged = merge(left_sorted, right_sorted, show_steps, depth)
    
    if show_steps:
        print(f"  Depth {depth}: Merged {left_sorted} and {right_sorted} -> {merged}")
    
    return merged

def merge(left, right, show_steps, depth):
    """Merge two sorted arrays"""
    result = []
    i = j = 0
    
    # Merge elements in sorted order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

def timsort_demo(arr):
    """
    Demonstration of Python's built-in Timsort
    Hybrid stable sorting algorithm (merge sort + insertion sort)
    """
    print(f"Timsort (Python's built-in): {arr}")
    arr_copy = arr.copy()
    arr_copy.sort()
    print(f"  Result: {arr_copy}")
    return arr_copy

def demonstrate_stability():
    """Demonstrate stable vs unstable sorting"""
    print("=== Stability Demonstration ===")
    print("Using tuples (value, original_index) to track stability")
    
    # Create array with duplicate values and original indices
    original = [5, 2, 8, 2, 9, 1, 2]
    with_indices = [(val, i) for i, val in enumerate(original)]
    print(f"Original: {with_indices}")
    
    # Stable sort (merge sort)
    stable_sorted = sorted(with_indices, key=lambda x: x[0])  # Python's sort is stable
    print(f"Stable sort: {stable_sorted}")
    print("  Notice: Elements with same value maintain original order")
    
    # For demonstration, we'll show what unstable might look like
    print("  Unstable sort might change relative order of equal elements")

def performance_comparison():
    """Compare performance of different sorting algorithms"""
    print("\n=== Performance Comparison ===")
    
    sizes = [100, 1000]
    
    for size in sizes:
        print(f"\nArray size: {size}")
        test_array = [random.randint(1, 1000) for _ in range(size)]
        
        algorithms = [
            ("Insertion Sort O(n²)", insertion_sort),
            ("Selection Sort O(n²)", selection_sort),
            ("Quick Sort O(n log n)", quicksort),
            ("Merge Sort O(n log n)", merge_sort),
            ("Timsort O(n log n)", timsort_demo)
        ]
        
        for name, func in algorithms:
            start_time = time.time()
            if func == timsort_demo:
                result = func(test_array)
            else:
                result = func(test_array, show_steps=False)
            end_time = time.time()
            
            print(f"  {name}: {end_time - start_time:.4f} seconds")

if __name__ == "__main__":
    sample_array = [64, 34, 25, 12, 22, 11, 90]
    
    print("=== O(n²) Sorting Algorithms ===")
    print("\nInsertion Sort:")
    insertion_sort(sample_array)
    
    print("\nSelection Sort:")
    selection_sort(sample_array)
    
    print("\n" + "="*50)
    print("=== O(n log n) Sorting Algorithms ===")
    print("\nQuick Sort:")
    quicksort(sample_array)
    
    print("\nMerge Sort:")
    merge_sort(sample_array)
    
    print("\nTimsort (Python's built-in):")
    timsort_demo(sample_array)
    
    demonstrate_stability()
    performance_comparison()
    
    print("\n" + "="*50)
    print("=== Algorithm Properties ===")
    print("Insertion Sort: O(n²), Stable, In-place, Adaptive")
    print("Selection Sort: O(n²), Unstable, In-place, Not adaptive")
    print("Quick Sort: O(n log n) avg, O(n²) worst, Unstable, In-place")
    print("Merge Sort: O(n log n), Stable, Not in-place")
    print("Timsort: O(n log n), Stable, Adaptive (Python's default)")
