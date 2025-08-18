"""
アルゴリズムの計算複雑性の具体例

各複雑性クラスの代表的なアルゴリズムの実装例
"""

import time
import random
from typing import List, Tuple
import math

class ComplexityExamples:
    """複雑性クラス別のアルゴリズム例"""

    # ========== O(1) - 定数時間 ==========
    def constant_time_access(self, arr: List[int], index: int) -> int:
        """配列の要素アクセス - O(1)"""
        return arr[index]

    def constant_time_hash_lookup(self, hash_table: dict, key: str):
        """ハッシュテーブルでの検索 - O(1) 平均"""
        return hash_table.get(key)

    # ========== O(log n) - 対数時間 ==========
    def binary_search(self, arr: List[int], target: int) -> int:
        """二分探索 - O(log n)"""
        left, right = 0, len(arr) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def binary_search_recursive(self, arr: List[int], target: int, left: int = 0, right: int = None) -> int:
        """再帰的二分探索 - O(log n)"""
        if right is None:
            right = len(arr) - 1
            
        if left > right:
            return -1
            
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            return self.binary_search_recursive(arr, target, mid + 1, right)
        else:
            return self.binary_search_recursive(arr, target, left, mid - 1)

    # ========== O(n) - 線形時間 ==========
    def linear_search(self, arr: List[int], target: int) -> int:
        """線形探索 - O(n)"""
        for i, value in enumerate(arr):
            if value == target:
                return i
        return -1

    def find_max(self, arr: List[int]) -> int:
        """最大値を見つける - O(n)"""
        if not arr:
            raise ValueError("Empty array")
        
        max_val = arr[0]
        for value in arr[1:]:
            if value > max_val:
                max_val = value
        return max_val

    def array_sum(self, arr: List[int]) -> int:
        """配列の合計 - O(n)"""
        total = 0
        for value in arr:
            total += value
        return total

    # ========== O(n log n) - 線形対数時間 ==========
    def merge_sort(self, arr: List[int]) -> List[int]:
        """マージソート - O(n log n)"""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])
        
        return self._merge(left, right)
    
    def _merge(self, left: List[int], right: List[int]) -> List[int]:
        """マージ操作"""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def heap_sort(self, arr: List[int]) -> List[int]:
        """ヒープソート - O(n log n)"""
        def heapify(arr, n, i):
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2
            
            if left < n and arr[left] > arr[largest]:
                largest = left
            
            if right < n and arr[right] > arr[largest]:
                largest = right
            
            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                heapify(arr, n, largest)
        
        n = len(arr)
        # ヒープ構築
        for i in range(n // 2 - 1, -1, -1):
            heapify(arr, n, i)
        
        # 要素を一つずつ取り出し
        for i in range(n - 1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]
            heapify(arr, i, 0)
        
        return arr

    # ========== O(n²) - 二次時間 ==========
    def bubble_sort(self, arr: List[int]) -> List[int]:
        """バブルソート - O(n²)"""
        arr = arr.copy()
        n = len(arr)
        
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    def selection_sort(self, arr: List[int]) -> List[int]:
        """選択ソート - O(n²)"""
        arr = arr.copy()
        n = len(arr)
        
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr

    def insertion_sort(self, arr: List[int]) -> List[int]:
        """挿入ソート - O(n²)"""
        arr = arr.copy()
        
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    # ========== O(n³) - 三次時間 ==========
    def matrix_multiply_naive(self, A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
        """ナイーブな行列乗算 - O(n³)"""
        n = len(A)
        C = [[0] * n for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    C[i][j] += A[i][k] * B[k][j]
        return C

    def floyd_warshall(self, graph: List[List[int]]) -> List[List[int]]:
        """フロイド・ワーシャル法（全対最短経路） - O(n³)"""
        n = len(graph)
        dist = [row[:] for row in graph]  # グラフのコピー
        
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
        return dist

    # ========== O(2^n) - 指数時間 ==========
    def fibonacci_recursive(self, n: int) -> int:
        """再帰的フィボナッチ数列 - O(2^n)"""
        if n <= 1:
            return n
        return self.fibonacci_recursive(n - 1) + self.fibonacci_recursive(n - 2)

    def knapsack_recursive(self, weights: List[int], values: List[int], capacity: int, n: int) -> int:
        """再帰的ナップサック問題 - O(2^n)"""
        if n == 0 or capacity == 0:
            return 0
        
        if weights[n - 1] > capacity:
            return self.knapsack_recursive(weights, values, capacity, n - 1)
        else:
            include = values[n - 1] + self.knapsack_recursive(weights, values, capacity - weights[n - 1], n - 1)
            exclude = self.knapsack_recursive(weights, values, capacity, n - 1)
            return max(include, exclude)

    def generate_all_subsets(self, arr: List[int]) -> List[List[int]]:
        """全部分集合の生成 - O(2^n)"""
        def backtrack(start, path):
            result.append(path[:])
            
            for i in range(start, len(arr)):
                path.append(arr[i])
                backtrack(i + 1, path)
                path.pop()
        
        result = []
        backtrack(0, [])
        return result

    def tsp_brute_force(self, distances: List[List[int]]) -> Tuple[int, List[int]]:
        """巡回セールスマン問題（総当たり法） - O(n!)"""
        from itertools import permutations
        
        n = len(distances)
        min_cost = float('inf')
        best_path = []
        
        # 都市0から開始する全ての順列を試す
        for perm in permutations(range(1, n)):
            path = [0] + list(perm) + [0]
            cost = sum(distances[path[i]][path[i + 1]] for i in range(len(path) - 1))
            
            if cost < min_cost:
                min_cost = cost
                best_path = path[:-1]  # 最後の0を除く
        
        return min_cost, best_path

    # ========== O(n!) - 階乗時間 ==========
    def generate_all_permutations(self, arr: List[int]) -> List[List[int]]:
        """全順列の生成 - O(n!)"""
        if len(arr) <= 1:
            return [arr]
        
        result = []
        for i, element in enumerate(arr):
            remaining = arr[:i] + arr[i+1:]
            for perm in self.generate_all_permutations(remaining):
                result.append([element] + perm)
        return result

    def hamiltonian_cycle_brute_force(self, graph: List[List[int]]) -> List[int]:
        """ハミルトン閉路問題（総当たり法） - O(n!)"""
        from itertools import permutations
        
        n = len(graph)
        
        # 頂点0から開始する全ての順列を試す
        for perm in permutations(range(1, n)):
            path = [0] + list(perm)
            
            # 経路が存在するかチェック
            valid = True
            for i in range(len(path)):
                next_vertex = path[(i + 1) % len(path)]
                if graph[path[i]][next_vertex] == 0:  # エッジが存在しない
                    valid = False
                    break
            
            if valid:
                return path + [0]  # 閉路にするため開始点を追加
        
        return []  # ハミルトン閉路が見つからない


def demonstrate_complexity():
    """各アルゴリズムの実行時間を測定して複雑性を実証"""
    examples = ComplexityExamples()
    
    print("=== アルゴリズムの計算複雑性実演 ===\n")
    
    # テストデータ生成
    sizes = [100, 200, 500, 1000]
    
    for size in sizes:
        print(f"入力サイズ: {size}")
        test_array = list(range(size))
        random.shuffle(test_array)
        
        # O(n log n) - マージソート
        start_time = time.time()
        examples.merge_sort(test_array)
        merge_time = time.time() - start_time
        
        # O(n²) - バブルソート（小さいサイズのみ）
        if size <= 1000:
            start_time = time.time()
            examples.bubble_sort(test_array)
            bubble_time = time.time() - start_time
            print(f"  マージソート (O(n log n)): {merge_time:.6f}秒")
            print(f"  バブルソート (O(n²)): {bubble_time:.6f}秒")
        else:
            print(f"  マージソート (O(n log n)): {merge_time:.6f}秒")
            print(f"  バブルソート (O(n²)): スキップ（時間がかかりすぎるため）")
        
        print()


if __name__ == "__main__":
    demonstrate_complexity()
    
    # 小規模な例の実演
    examples = ComplexityExamples()
    
    print("=== 小規模例の実演 ===")
    
    # O(2^n)の実演 - フィボナッチ
    print("フィボナッチ数列 (再帰版 - O(2^n)):")
    for i in range(1, 11):
        start = time.time()
        result = examples.fibonacci_recursive(i)
        duration = time.time() - start
        print(f"  F({i}) = {result}, 時間: {duration:.6f}秒")
    
    print("\n全順列生成 (O(n!)):")
    small_array = [1, 2, 3, 4]
    perms = examples.generate_all_permutations(small_array)
    print(f"  {small_array}の全順列数: {len(perms)}")
    print(f"  最初の5つ: {perms[:5]}")
