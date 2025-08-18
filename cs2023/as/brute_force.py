"""
Brute-Force Algorithms (総当たり法)
すべての可能な解を試行して最適解を見つける手法
"""

def linear_search(arr, target):
    """
    線形探索 - O(n) time complexity
    配列内の要素を先頭から順番に探索
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def selection_sort(arr):
    """
    選択ソート - O(n²) time complexity
    最小値を見つけて先頭に移動を繰り返す
    """
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

def knapsack_brute_force(weights, values, capacity):
    """
    ナップサック問題（総当たり） - O(2^n) time complexity
    すべての組み合わせを試して最適解を見つける
    """
    n = len(weights)
    max_value = 0
    best_combination = []
    
    # すべての部分集合を生成 (2^n 通り)
    for i in range(2**n):
        current_weight = 0
        current_value = 0
        current_items = []
        
        for j in range(n):
            if i & (1 << j):  # j番目のビットが1の場合
                current_weight += weights[j]
                current_value += values[j]
                current_items.append(j)
        
        if current_weight <= capacity and current_value > max_value:
            max_value = current_value
            best_combination = current_items
    
    return max_value, best_combination

def traveling_salesman_brute_force(distances):
    """
    巡回セールスマン問題（総当たり） - O(n!) time complexity
    すべての経路を試して最短距離を見つける
    """
    from itertools import permutations
    
    n = len(distances)
    cities = list(range(1, n))  # 都市0からスタート
    min_distance = float('inf')
    best_path = None
    
    # すべての順列を試す
    for perm in permutations(cities):
        current_distance = 0
        path = [0] + list(perm) + [0]  # 0から始まって0に戻る
        
        # 経路の距離を計算
        for i in range(len(path) - 1):
            current_distance += distances[path[i]][path[i + 1]]
        
        if current_distance < min_distance:
            min_distance = current_distance
            best_path = path
    
    return min_distance, best_path

def subset_sum_brute_force(numbers, target):
    """
    部分集合和問題（総当たり） - O(2^n) time complexity
    指定した合計になる部分集合を見つける
    """
    n = len(numbers)
    
    for i in range(2**n):
        subset = []
        subset_sum = 0
        
        for j in range(n):
            if i & (1 << j):
                subset.append(numbers[j])
                subset_sum += numbers[j]
        
        if subset_sum == target:
            return subset
    
    return None

if __name__ == "__main__":
    # 線形探索の例
    print("=== 線形探索 ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    target = 22
    result = linear_search(arr, target)
    print(f"配列: {arr}")
    print(f"検索値: {target}")
    print(f"インデックス: {result}")
    print()
    
    # 選択ソートの例
    print("=== 選択ソート ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = selection_sort(arr)
    print(f"元の配列: {arr}")
    print(f"ソート後: {sorted_arr}")
    print()
    
    # ナップサック問題の例
    print("=== ナップサック問題（総当たり） ===")
    weights = [10, 20, 30]
    values = [60, 100, 120]
    capacity = 50
    max_val, items = knapsack_brute_force(weights, values, capacity)
    print(f"重み: {weights}")
    print(f"価値: {values}")
    print(f"容量: {capacity}")
    print(f"最大価値: {max_val}")
    print(f"選択されたアイテム: {items}")
    print()
    
    # 巡回セールスマン問題の例（小さい例）
    print("=== 巡回セールスマン問題（総当たり） ===")
    distances = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    min_dist, path = traveling_salesman_brute_force(distances)
    print(f"距離行列:")
    for row in distances:
        print(f"  {row}")
    print(f"最短距離: {min_dist}")
    print(f"最適経路: {path}")
    print()
    
    # 部分集合和問題の例
    print("=== 部分集合和問題（総当たり） ===")
    numbers = [3, 34, 4, 12, 5, 2]
    target = 9
    result = subset_sum_brute_force(numbers, target)
    print(f"数列: {numbers}")
    print(f"目標値: {target}")
    print(f"解: {result}")
