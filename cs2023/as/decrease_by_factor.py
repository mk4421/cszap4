"""
Decrease-and-Conquer by a Constant Factor (定数倍による縮小統治法)
問題のサイズを定数倍で縮小して解決する手法
"""

def binary_search(arr, target):
    """
    二分探索 - O(log n) time complexity
    ソートされた配列で問題サイズを半分に縮小
    """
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

def binary_search_recursive(arr, target, left=0, right=None):
    """
    再帰版二分探索 - O(log n) time complexity
    """
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

def power_iterative(base, exponent):
    """
    指数計算（反復版） - O(log n) time complexity
    指数を2で割りながら計算
    """
    if exponent == 0:
        return 1
    
    result = 1
    current_base = base
    current_exp = exponent
    
    while current_exp > 0:
        if current_exp % 2 == 1:
            result *= current_base
        current_base *= current_base
        current_exp //= 2
    
    return result

def power_recursive(base, exponent):
    """
    指数計算（再帰版） - O(log n) time complexity
    指数を半分に縮小して計算
    """
    if exponent == 0:
        return 1
    if exponent == 1:
        return base
    
    if exponent % 2 == 0:
        half = power_recursive(base, exponent // 2)
        return half * half
    else:
        return base * power_recursive(base, exponent - 1)

def find_peak_element(arr):
    """
    ピーク要素の探索 - O(log n) time complexity
    配列のピーク要素（隣接要素より大きい要素）を見つける
    """
    left, right = 0, len(arr) - 1
    
    while left < right:
        mid = (left + right) // 2
        
        if arr[mid] > arr[mid + 1]:
            right = mid
        else:
            left = mid + 1
    
    return left

def search_rotated_array(arr, target):
    """
    回転ソート配列の探索 - O(log n) time complexity
    回転した状態のソート配列から要素を探索
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        
        # 左半分がソートされている場合
        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # 右半分がソートされている場合
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1

def find_square_root(number, precision=0.001):
    """
    平方根の計算 - O(log n) time complexity
    二分探索を使用して平方根を近似計算
    """
    if number < 0:
        return None
    if number == 0:
        return 0
    
    left, right = 0, max(1, number)
    
    while right - left > precision:
        mid = (left + right) / 2
        square = mid * mid
        
        if square == number:
            return mid
        elif square < number:
            left = mid
        else:
            right = mid
    
    return (left + right) / 2

def ternary_search(arr, target):
    """
    三分探索 - O(log₃ n) time complexity
    配列を3つに分割して探索
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        
        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2
        
        if target < arr[mid1]:
            right = mid1 - 1
        elif target > arr[mid2]:
            left = mid2 + 1
        else:
            left = mid1 + 1
            right = mid2 - 1
    
    return -1

if __name__ == "__main__":
    # 二分探索の例
    print("=== 二分探索 ===")
    arr = [11, 12, 22, 25, 34, 64, 90]
    target = 22
    result = binary_search(arr, target)
    print(f"配列: {arr}")
    print(f"検索値: {target}")
    print(f"インデックス（反復版）: {result}")
    
    result_recursive = binary_search_recursive(arr, target)
    print(f"インデックス（再帰版）: {result_recursive}")
    print()
    
    # 指数計算の例
    print("=== 指数計算 ===")
    base, exp = 3, 10
    result_iter = power_iterative(base, exp)
    result_rec = power_recursive(base, exp)
    print(f"{base}^{exp} = {result_iter} (反復版)")
    print(f"{base}^{exp} = {result_rec} (再帰版)")
    print()
    
    # ピーク要素の探索
    print("=== ピーク要素の探索 ===")
    arr = [1, 3, 20, 4, 1, 0]
    peak_index = find_peak_element(arr)
    print(f"配列: {arr}")
    print(f"ピーク要素のインデックス: {peak_index}")
    print(f"ピーク要素: {arr[peak_index]}")
    print()
    
    # 回転ソート配列の探索
    print("=== 回転ソート配列の探索 ===")
    arr = [4, 5, 6, 7, 0, 1, 2]
    target = 0
    result = search_rotated_array(arr, target)
    print(f"回転配列: {arr}")
    print(f"検索値: {target}")
    print(f"インデックス: {result}")
    print()
    
    # 平方根の計算
    print("=== 平方根の計算 ===")
    number = 25
    sqrt_result = find_square_root(number)
    print(f"{number}の平方根: {sqrt_result:.6f}")
    print()
    
    # 三分探索の例
    print("=== 三分探索 ===")
    arr = [11, 12, 22, 25, 34, 64, 90]
    target = 25
    result = ternary_search(arr, target)
    print(f"配列: {arr}")
    print(f"検索値: {target}")
    print(f"インデックス: {result}")
