"""
Divide-and-Conquer (分割統治法)
問題を小さな部分問題に分割し、再帰的に解決する手法
"""

def merge_sort(arr):
    """
    マージソート - O(n log n) time complexity
    配列を半分に分割してソート後にマージ
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    """マージソートのマージ処理"""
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

def quick_sort(arr):
    """
    クイックソート - 平均O(n log n), 最悪O(n²) time complexity
    ピボットを基準に分割してソート
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

def binary_search_divide_conquer(arr, target, left=0, right=None):
    """
    二分探索（分割統治版） - O(log n) time complexity
    """
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_divide_conquer(arr, target, mid + 1, right)
    else:
        return binary_search_divide_conquer(arr, target, left, mid - 1)

def strassen_matrix_multiply(A, B):
    """
    Strassenの行列乗算 - O(n^log₂7) ≈ O(n^2.807) time complexity
    通常のO(n³)より高速
    """
    n = len(A)
    
    # ベースケース: 1x1行列
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    
    # 行列を4つの部分行列に分割
    mid = n // 2
    
    A11 = [[A[i][j] for j in range(mid)] for i in range(mid)]
    A12 = [[A[i][j] for j in range(mid, n)] for i in range(mid)]
    A21 = [[A[i][j] for j in range(mid)] for i in range(mid, n)]
    A22 = [[A[i][j] for j in range(mid, n)] for i in range(mid, n)]
    
    B11 = [[B[i][j] for j in range(mid)] for i in range(mid)]
    B12 = [[B[i][j] for j in range(mid, n)] for i in range(mid)]
    B21 = [[B[i][j] for j in range(mid)] for i in range(mid, n)]
    B22 = [[B[i][j] for j in range(mid, n)] for i in range(mid, n)]
    
    # Strassenの7つの積を計算
    M1 = strassen_matrix_multiply(matrix_add(A11, A22), matrix_add(B11, B22))
    M2 = strassen_matrix_multiply(matrix_add(A21, A22), B11)
    M3 = strassen_matrix_multiply(A11, matrix_subtract(B12, B22))
    M4 = strassen_matrix_multiply(A22, matrix_subtract(B21, B11))
    M5 = strassen_matrix_multiply(matrix_add(A11, A12), B22)
    M6 = strassen_matrix_multiply(matrix_subtract(A21, A11), matrix_add(B11, B12))
    M7 = strassen_matrix_multiply(matrix_subtract(A12, A22), matrix_add(B21, B22))
    
    # 結果の計算
    C11 = matrix_subtract(matrix_add(matrix_add(M1, M4), M7), M5)
    C12 = matrix_add(M3, M5)
    C21 = matrix_add(M2, M4)
    C22 = matrix_subtract(matrix_subtract(matrix_add(M1, M3), M2), M6)
    
    # 結果行列を構成
    result = [[0] * n for _ in range(n)]
    for i in range(mid):
        for j in range(mid):
            result[i][j] = C11[i][j]
            result[i][j + mid] = C12[i][j]
            result[i + mid][j] = C21[i][j]
            result[i + mid][j + mid] = C22[i][j]
    
    return result

def matrix_add(A, B):
    """行列の加算"""
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def matrix_subtract(A, B):
    """行列の減算"""
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def closest_pair_of_points(points):
    """
    最近点対問題 - O(n log n) time complexity
    平面上の点群から最も近い2点を見つける
    """
    def distance(p1, p2):
        return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)**0.5
    
    def closest_pair_rec(px, py):
        n = len(px)
        
        # ベースケース: 3点以下は総当たり
        if n <= 3:
            min_dist = float('inf')
            closest = None
            for i in range(n):
                for j in range(i + 1, n):
                    dist = distance(px[i], px[j])
                    if dist < min_dist:
                        min_dist = dist
                        closest = (px[i], px[j])
            return min_dist, closest
        
        # 分割
        mid = n // 2
        midpoint = px[mid]
        
        pyl = [point for point in py if point[0] <= midpoint[0]]
        pyr = [point for point in py if point[0] > midpoint[0]]
        
        # 再帰的に解決
        dl, pair_l = closest_pair_rec(px[:mid], pyl)
        dr, pair_r = closest_pair_rec(px[mid:], pyr)
        
        # 最小距離とペアを選択
        if dl < dr:
            min_dist, closest = dl, pair_l
        else:
            min_dist, closest = dr, pair_r
        
        # 境界近くの点をチェック
        strip = [point for point in py if abs(point[0] - midpoint[0]) < min_dist]
        
        for i in range(len(strip)):
            j = i + 1
            while j < len(strip) and (strip[j][1] - strip[i][1]) < min_dist:
                dist = distance(strip[i], strip[j])
                if dist < min_dist:
                    min_dist = dist
                    closest = (strip[i], strip[j])
                j += 1
        
        return min_dist, closest
    
    # x座標とy座標でソート
    px = sorted(points, key=lambda p: p[0])
    py = sorted(points, key=lambda p: p[1])
    
    return closest_pair_rec(px, py)

def maximum_subarray_sum(arr):
    """
    最大部分配列問題 - O(n log n) time complexity (分割統治版)
    連続する部分配列の最大和を求める
    """
    def max_crossing_sum(arr, left, mid, right):
        # 左側の最大和
        left_sum = float('-inf')
        total = 0
        for i in range(mid, left - 1, -1):
            total += arr[i]
            if total > left_sum:
                left_sum = total
        
        # 右側の最大和
        right_sum = float('-inf')
        total = 0
        for i in range(mid + 1, right + 1):
            total += arr[i]
            if total > right_sum:
                right_sum = total
        
        return left_sum + right_sum
    
    def max_subarray_rec(arr, left, right):
        if left == right:
            return arr[left]
        
        mid = (left + right) // 2
        
        left_sum = max_subarray_rec(arr, left, mid)
        right_sum = max_subarray_rec(arr, mid + 1, right)
        cross_sum = max_crossing_sum(arr, left, mid, right)
        
        return max(left_sum, right_sum, cross_sum)
    
    if not arr:
        return 0
    
    return max_subarray_rec(arr, 0, len(arr) - 1)

if __name__ == "__main__":
    # マージソートの例
    print("=== マージソート ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = merge_sort(arr)
    print(f"元の配列: {arr}")
    print(f"ソート後: {sorted_arr}")
    print()
    
    # クイックソートの例
    print("=== クイックソート ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = quick_sort(arr)
    print(f"元の配列: {arr}")
    print(f"ソート後: {sorted_arr}")
    print()
    
    # 二分探索の例
    print("=== 二分探索（分割統治） ===")
    arr = [11, 12, 22, 25, 34, 64, 90]
    target = 22
    result = binary_search_divide_conquer(arr, target)
    print(f"配列: {arr}")
    print(f"検索値: {target}")
    print(f"インデックス: {result}")
    print()
    
    # 最大部分配列問題の例
    print("=== 最大部分配列問題 ===")
    arr = [-2, -3, 4, -1, -2, 1, 5, -3]
    max_sum = maximum_subarray_sum(arr)
    print(f"配列: {arr}")
    print(f"最大部分配列の和: {max_sum}")
    print()
    
    # 最近点対問題の例
    print("=== 最近点対問題 ===")
    points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    min_dist, closest_pair = closest_pair_of_points(points)
    print(f"点群: {points}")
    print(f"最短距離: {min_dist:.3f}")
    print(f"最近点対: {closest_pair}")
    print()
    
    # Strassenの行列乗算の例（小さい例）
    print("=== Strassenの行列乗算 ===")
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    
    # 通常の行列乗算と比較
    def normal_multiply(A, B):
        n = len(A)
        C = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    C[i][j] += A[i][k] * B[k][j]
        return C
    
    result_normal = normal_multiply(A, B)
    result_strassen = strassen_matrix_multiply(A, B)
    
    print("行列A:")
    for row in A:
        print(f"  {row}")
    print("行列B:")
    for row in B:
        print(f"  {row}")
    print("通常の乗算結果:")
    for row in result_normal:
        print(f"  {row}")
    print("Strassenの結果:")
    for row in result_strassen:
        print(f"  {row}")
