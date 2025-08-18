"""
Advanced Sorting Algorithms: Heapsort and Linear Time Sorts
O(n log n) heapsort and pseudo O(n) sorting algorithms
"""

class MaxHeap:
    """Max heap implementation for heapsort"""
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def heapify_up(self, i):
        """Maintain heap property upward"""
        while i > 0 and self.heap[self.parent(i)] < self.heap[i]:
            parent_idx = self.parent(i)
            self.heap[i], self.heap[parent_idx] = self.heap[parent_idx], self.heap[i]
            i = parent_idx
    
    def heapify_down(self, i, heap_size=None):
        """Maintain heap property downward"""
        if heap_size is None:
            heap_size = len(self.heap)
        
        while True:
            largest = i
            left = self.left_child(i)
            right = self.right_child(i)
            
            if left < heap_size and self.heap[left] > self.heap[largest]:
                largest = left
            
            if right < heap_size and self.heap[right] > self.heap[largest]:
                largest = right
            
            if largest != i:
                self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
                i = largest
            else:
                break
    
    def build_max_heap(self, arr):
        """Build max heap from array"""
        self.heap = arr.copy()
        for i in range(len(arr) // 2 - 1, -1, -1):
            self.heapify_down(i)
        return self.heap

def heapsort(arr, show_steps=True):
    """
    Heap Sort - O(n log n) complexity, unstable, in-place
    Uses max heap to repeatedly extract maximum element
    """
    if show_steps:
        print(f"Heap Sort: {arr}")
    
    if len(arr) <= 1:
        return arr.copy()
    
    heap = MaxHeap()
    sorted_arr = heap.build_max_heap(arr)
    
    if show_steps:
        print(f"  Built max heap: {sorted_arr}")
    
    # Extract elements from heap one by one
    for i in range(len(sorted_arr) - 1, 0, -1):
        # Move current root (maximum) to end
        sorted_arr[0], sorted_arr[i] = sorted_arr[i], sorted_arr[0]
        
        if show_steps:
            print(f"  Step {len(sorted_arr) - i}: Extracted {sorted_arr[i]}, heap: {sorted_arr[:i]}")
        
        # Restore heap property for reduced heap
        heap.heap = sorted_arr
        heap.heapify_down(0, i)
    
    if show_steps:
        print(f"  Final sorted array: {sorted_arr}")
    
    return sorted_arr

def counting_sort(arr, max_val=None, show_steps=True):
    """
    Counting Sort - O(n + k) where k is range of input, stable
    Works well when range of elements is not significantly larger than number of elements
    """
    if not arr:
        return []
    
    if max_val is None:
        max_val = max(arr)
    
    if show_steps:
        print(f"Counting Sort: {arr}")
        print(f"  Range: 0 to {max_val}")
    
    # Create counting array
    count = [0] * (max_val + 1)
    
    # Count occurrences of each element
    for num in arr:
        count[num] += 1
    
    if show_steps:
        non_zero_counts = [(i, count[i]) for i in range(len(count)) if count[i] > 0]
        print(f"  Counts: {non_zero_counts}")
    
    # Modify count array to store actual positions
    for i in range(1, len(count)):
        count[i] += count[i - 1]
    
    # Build output array
    output = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i]] - 1] = arr[i]
        count[arr[i]] -= 1
    
    if show_steps:
        print(f"  Result: {output}")
    
    return output

def bucket_sort(arr, num_buckets=None, show_steps=True):
    """
    Bucket Sort - O(n + k) average case, O(n²) worst case
    Distributes elements into buckets, then sorts each bucket
    """
    if len(arr) <= 1:
        return arr.copy()
    
    if num_buckets is None:
        num_buckets = len(arr)
    
    if show_steps:
        print(f"Bucket Sort: {arr}")
        print(f"  Using {num_buckets} buckets")
    
    # Find range
    min_val, max_val = min(arr), max(arr)
    bucket_range = (max_val - min_val) / num_buckets
    
    # Create buckets
    buckets = [[] for _ in range(num_buckets)]
    
    # Distribute elements into buckets
    for num in arr:
        if num == max_val:
            bucket_index = num_buckets - 1
        else:
            bucket_index = int((num - min_val) / bucket_range)
        buckets[bucket_index].append(num)
    
    if show_steps:
        for i, bucket in enumerate(buckets):
            if bucket:
                print(f"    Bucket {i}: {bucket}")
    
    # Sort each bucket and concatenate
    sorted_arr = []
    for i, bucket in enumerate(buckets):
        if bucket:
            bucket.sort()  # Use any sorting algorithm
            sorted_arr.extend(bucket)
            if show_steps:
                print(f"    Sorted bucket {i}: {bucket}")
    
    if show_steps:
        print(f"  Result: {sorted_arr}")
    
    return sorted_arr

def radix_sort(arr, show_steps=True):
    """
    Radix Sort - O(d * (n + k)) where d is number of digits
    Sorts by individual digits using counting sort as subroutine
    """
    if not arr:
        return []
    
    if show_steps:
        print(f"Radix Sort: {arr}")
    
    # Find maximum number to know number of digits
    max_num = max(arr)
    num_digits = len(str(max_num))
    
    if show_steps:
        print(f"  Maximum number: {max_num} ({num_digits} digits)")
    
    # Sort by each digit
    exp = 1
    result = arr.copy()
    
    for digit in range(num_digits):
        if show_steps:
            print(f"  Sorting by digit at position {digit + 1} (from right)")
        
        result = counting_sort_for_radix(result, exp, show_steps)
        exp *= 10
    
    return result

def counting_sort_for_radix(arr, exp, show_steps):
    """Modified counting sort for radix sort"""
    count = [0] * 10  # 10 digits (0-9)
    
    # Count occurrences of each digit
    for num in arr:
        digit = (num // exp) % 10
        count[digit] += 1
    
    # Modify count array
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    # Build output array
    output = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1
    
    if show_steps:
        digits_shown = [(arr[i] // exp) % 10 for i in range(len(arr))]
        print(f"    Digits being sorted: {digits_shown}")
        print(f"    Result: {output}")
    
    return output

def compare_sorting_performance():
    """Compare performance characteristics of different sorting algorithms"""
    print("=== Sorting Algorithm Comparison ===")
    
    algorithms = [
        ("Heapsort", "O(n log n)", "O(n log n)", "O(1)", "Unstable"),
        ("Counting Sort", "O(n + k)", "O(n + k)", "O(k)", "Stable"),
        ("Bucket Sort", "O(n + k)", "O(n²)", "O(n)", "Stable"),
        ("Radix Sort", "O(d(n + k))", "O(d(n + k))", "O(n + k)", "Stable")
    ]
    
    print(f"{'Algorithm':<15} {'Best':<12} {'Worst':<12} {'Space':<8} {'Stable'}")
    print("-" * 60)
    for name, best, worst, space, stable in algorithms:
        print(f"{name:<15} {best:<12} {worst:<12} {space:<8} {stable}")

if __name__ == "__main__":
    sample_array = [64, 34, 25, 12, 22, 11, 90, 5]
    
    print("=== Heapsort O(n log n) ===")
    heapsort(sample_array)
    
    print("\n" + "="*50)
    print("=== Linear Time Sorting Algorithms ===")
    
    # Counting sort works well with small range
    small_range_array = [4, 2, 2, 8, 3, 3, 1]
    print("\nCounting Sort:")
    counting_sort(small_range_array)
    
    # Bucket sort for floating point or distributed data
    print("\nBucket Sort:")
    bucket_sort([0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68])
    
    # Radix sort for integers
    print("\nRadix Sort:")
    radix_array = [170, 45, 75, 90, 2, 802, 24, 66]
    radix_sort(radix_array)
    
    compare_sorting_performance()
    
    print("\n=== When to Use Each Algorithm ===")
    print("Heapsort: Guaranteed O(n log n), good worst-case performance")
    print("Counting Sort: Small range of integers, very fast when k << n²") 
    print("Bucket Sort: Uniformly distributed data, floating-point numbers")
    print("Radix Sort: Fixed-width integers, can be faster than comparison sorts")
