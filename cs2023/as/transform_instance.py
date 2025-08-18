"""
Transform-and-Conquer: Instance Simplification (インスタンス簡素化)
問題インスタンスを簡素化してから解決する手法
"""

def find_duplicates_presort(arr):
    """
    事前ソートによる重複検出 - O(n log n) time complexity
    配列をソートしてから隣接要素をチェック
    """
    if not arr:
        return []
    
    # 元の配列をソート
    sorted_arr = sorted(arr)
    duplicates = []
    
    # 隣接要素をチェック
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] == sorted_arr[i-1] and sorted_arr[i] not in duplicates:
            duplicates.append(sorted_arr[i])
    
    return duplicates

def mode_by_sorting(arr):
    """
    ソートによる最頻値検出 - O(n log n) time complexity
    配列をソートしてから連続する同じ値の個数を数える
    """
    if not arr:
        return None
    
    sorted_arr = sorted(arr)
    max_count = 1
    current_count = 1
    mode = sorted_arr[0]
    
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] == sorted_arr[i-1]:
            current_count += 1
        else:
            if current_count > max_count:
                max_count = current_count
                mode = sorted_arr[i-1]
            current_count = 1
    
    # 最後の要素群もチェック
    if current_count > max_count:
        mode = sorted_arr[-1]
        max_count = current_count
    
    return mode, max_count

def element_uniqueness_presort(arr):
    """
    要素の一意性チェック - O(n log n) time complexity
    ソート後に隣接要素を比較
    """
    if len(arr) <= 1:
        return True
    
    sorted_arr = sorted(arr)
    
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] == sorted_arr[i-1]:
            return False
    
    return True

def anagram_check_presort(str1, str2):
    """
    アナグラムチェック - O(n log n) time complexity
    両文字列をソートして比較
    """
    if len(str1) != len(str2):
        return False
    
    return sorted(str1.lower()) == sorted(str2.lower())

def median_by_sorting(arr):
    """
    中央値計算 - O(n log n) time complexity
    配列をソートして中央の要素を取得
    """
    if not arr:
        return None
    
    sorted_arr = sorted(arr)
    n = len(sorted_arr)
    
    if n % 2 == 1:
        return sorted_arr[n // 2]
    else:
        mid1, mid2 = sorted_arr[n//2 - 1], sorted_arr[n//2]
        return (mid1 + mid2) / 2

def closest_pair_1d_presort(points):
    """
    1次元最近点対 - O(n log n) time complexity
    ソート後に隣接点の距離を計算
    """
    if len(points) < 2:
        return None, float('inf')
    
    sorted_points = sorted(points)
    min_distance = float('inf')
    closest_pair = None
    
    for i in range(1, len(sorted_points)):
        distance = abs(sorted_points[i] - sorted_points[i-1])
        if distance < min_distance:
            min_distance = distance
            closest_pair = (sorted_points[i-1], sorted_points[i])
    
    return closest_pair, min_distance

def majority_element_presort(arr):
    """
    過半数要素の検出 - O(n log n) time complexity
    ソート後に連続する要素をカウント
    """
    if not arr:
        return None
    
    sorted_arr = sorted(arr)
    n = len(sorted_arr)
    current_count = 1
    
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] == sorted_arr[i-1]:
            current_count += 1
            if current_count > n // 2:
                return sorted_arr[i]
        else:
            current_count = 1
    
    return None

def intersection_presort(arr1, arr2):
    """
    配列の共通要素 - O(n log n + m log m) time complexity
    両配列をソートしてから二つのポインタで走査
    """
    sorted_arr1 = sorted(set(arr1))  # 重複を除去してソート
    sorted_arr2 = sorted(set(arr2))
    
    intersection = []
    i = j = 0
    
    while i < len(sorted_arr1) and j < len(sorted_arr2):
        if sorted_arr1[i] == sorted_arr2[j]:
            intersection.append(sorted_arr1[i])
            i += 1
            j += 1
        elif sorted_arr1[i] < sorted_arr2[j]:
            i += 1
        else:
            j += 1
    
    return intersection

def k_largest_elements_presort(arr, k):
    """
    k個の最大要素 - O(n log n) time complexity
    配列をソートしてから末尾k個を取得
    """
    if k > len(arr):
        return sorted(arr, reverse=True)
    
    sorted_arr = sorted(arr, reverse=True)
    return sorted_arr[:k]

def search_range_presort(arr, target):
    """
    ソートされた配列でのターゲットの範囲検索 - O(log n) time complexity
    バイナリサーチで最初と最後の出現位置を見つける
    """
    def find_first_occurrence(arr, target):
        left, right = 0, len(arr) - 1
        result = -1
        
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                result = mid
                right = mid - 1  # 左側を続けて検索
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return result
    
    def find_last_occurrence(arr, target):
        left, right = 0, len(arr) - 1
        result = -1
        
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                result = mid
                left = mid + 1  # 右側を続けて検索
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return result
    
    # 配列が既にソートされていることを前提とする
    # そうでなければ先にソートする
    if not all(arr[i] <= arr[i+1] for i in range(len(arr)-1)):
        arr = sorted(arr)
    
    first = find_first_occurrence(arr, target)
    if first == -1:
        return (-1, -1)
    
    last = find_last_occurrence(arr, target)
    return (first, last)

if __name__ == "__main__":
    # 重複検出の例
    print("=== 事前ソートによる重複検出 ===")
    arr = [4, 3, 2, 7, 8, 2, 3, 1]
    duplicates = find_duplicates_presort(arr)
    print(f"配列: {arr}")
    print(f"重複要素: {duplicates}")
    print()
    
    # 最頻値検出の例
    print("=== ソートによる最頻値検出 ===")
    arr = [1, 3, 3, 3, 2, 2, 4, 4, 4, 4]
    mode, count = mode_by_sorting(arr)
    print(f"配列: {arr}")
    print(f"最頻値: {mode} (出現回数: {count})")
    print()
    
    # 要素の一意性チェックの例
    print("=== 要素の一意性チェック ===")
    arr1 = [1, 2, 3, 4, 5]
    arr2 = [1, 2, 3, 3, 5]
    print(f"配列1: {arr1} -> 一意性: {element_uniqueness_presort(arr1)}")
    print(f"配列2: {arr2} -> 一意性: {element_uniqueness_presort(arr2)}")
    print()
    
    # アナグラムチェックの例
    print("=== アナグラムチェック ===")
    str1, str2 = "listen", "silent"
    str3, str4 = "hello", "world"
    print(f"'{str1}'と'{str2}': {anagram_check_presort(str1, str2)}")
    print(f"'{str3}'と'{str4}': {anagram_check_presort(str3, str4)}")
    print()
    
    # 中央値計算の例
    print("=== 中央値計算 ===")
    arr1 = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    arr2 = [1, 2, 3, 4]
    print(f"配列1: {arr1} -> 中央値: {median_by_sorting(arr1)}")
    print(f"配列2: {arr2} -> 中央値: {median_by_sorting(arr2)}")
    print()
    
    # 1次元最近点対の例
    print("=== 1次元最近点対 ===")
    points = [1, 3, 7, 12, 15, 18, 20]
    closest, min_dist = closest_pair_1d_presort(points)
    print(f"点群: {points}")
    print(f"最近点対: {closest}, 距離: {min_dist}")
    print()
    
    # 過半数要素の検出例
    print("=== 過半数要素の検出 ===")
    arr1 = [3, 3, 4, 2, 4, 4, 2, 4, 4]
    arr2 = [3, 2, 3]
    print(f"配列1: {arr1} -> 過半数要素: {majority_element_presort(arr1)}")
    print(f"配列2: {arr2} -> 過半数要素: {majority_element_presort(arr2)}")
    print()
    
    # 配列の共通要素の例
    print("=== 配列の共通要素 ===")
    arr1 = [1, 2, 2, 1]
    arr2 = [2, 2]
    intersection = intersection_presort(arr1, arr2)
    print(f"配列1: {arr1}")
    print(f"配列2: {arr2}")
    print(f"共通要素: {intersection}")
    print()
    
    # k個の最大要素の例
    print("=== k個の最大要素 ===")
    arr = [3, 2, 1, 5, 6, 4]
    k = 3
    largest_k = k_largest_elements_presort(arr, k)
    print(f"配列: {arr}")
    print(f"上位{k}個: {largest_k}")
    print()
    
    # 範囲検索の例
    print("=== 範囲検索 ===")
    arr = [5, 7, 7, 8, 8, 8, 10]
    target = 8
    range_result = search_range_presort(arr, target)
    print(f"配列: {arr}")
    print(f"ターゲット {target} の範囲: {range_result}")
    if range_result[0] != -1:
        print(f"出現回数: {range_result[1] - range_result[0] + 1}")
