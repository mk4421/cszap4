"""
Decrease-and-Conquer by a Constant (定数による縮小統治法)
問題のサイズを定数だけ縮小して解決する手法
"""

def insertion_sort(arr):
    """
    挿入ソート - O(n²) time complexity
    各要素を適切な位置に挿入していく
    問題サイズを1つずつ縮小
    """
    arr = arr.copy()
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # keyより大きい要素を右に移動
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    
    return arr

def topological_sort_dfs(graph):
    """
    トポロジカルソート（DFS版） - O(V + E) time complexity
    有向非環グラフの頂点を線形順序に並べる
    各訪問で問題サイズを1つ縮小
    """
    visited = set()
    stack = []
    
    def dfs(vertex):
        visited.add(vertex)
        
        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                dfs(neighbor)
        
        stack.append(vertex)
    
    # すべての頂点を訪問
    for vertex in graph:
        if vertex not in visited:
            dfs(vertex)
    
    return stack[::-1]  # 逆順にして返す

def sequential_search_recursive(arr, target, index=0):
    """
    再帰的線形探索 - O(n) time complexity
    配列のサイズを1つずつ縮小しながら探索
    """
    # ベースケース
    if index >= len(arr):
        return -1
    
    if arr[index] == target:
        return index
    
    # 問題サイズを1縮小
    return sequential_search_recursive(arr, target, index + 1)

def factorial_recursive(n):
    """
    階乗計算（再帰版） - O(n) time complexity
    問題サイズを1つずつ縮小
    """
    # ベースケース
    if n <= 1:
        return 1
    
    # 問題サイズを1縮小
    return n * factorial_recursive(n - 1)

def string_matching_brute_force(text, pattern):
    """
    文字列マッチング（総当たり） - O(nm) time complexity
    テキストの各位置から文字列の長さ分チェック
    """
    text_len = len(text)
    pattern_len = len(pattern)
    matches = []
    
    for i in range(text_len - pattern_len + 1):
        match = True
        for j in range(pattern_len):
            if text[i + j] != pattern[j]:
                match = False
                break
        
        if match:
            matches.append(i)
    
    return matches

def bubble_sort(arr):
    """
    バブルソート - O(n²) time complexity
    隣接要素の交換を繰り返す
    各パスで問題サイズを1縮小
    """
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        # 最後のi個の要素は既にソート済み
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr

def find_min_recursive(arr, index=0, current_min=float('inf')):
    """
    再帰的最小値探索 - O(n) time complexity
    配列のサイズを1つずつ縮小
    """
    # ベースケース
    if index >= len(arr):
        return current_min
    
    # 現在の要素と最小値を比較
    current_min = min(current_min, arr[index])
    
    # 問題サイズを1縮小
    return find_min_recursive(arr, index + 1, current_min)

if __name__ == "__main__":
    # 挿入ソートの例
    print("=== 挿入ソート ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = insertion_sort(arr)
    print(f"元の配列: {arr}")
    print(f"ソート後: {sorted_arr}")
    print()
    
    # トポロジカルソートの例
    print("=== トポロジカルソート ===")
    # グラフ表現: 隣接リスト
    graph = {
        'A': ['C'],
        'B': ['C', 'D'],
        'C': ['E'],
        'D': ['F'],
        'E': ['F'],
        'F': []
    }
    topo_order = topological_sort_dfs(graph)
    print(f"グラフ: {graph}")
    print(f"トポロジカル順序: {topo_order}")
    print()
    
    # 再帰的線形探索の例
    print("=== 再帰的線形探索 ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    target = 22
    result = sequential_search_recursive(arr, target)
    print(f"配列: {arr}")
    print(f"検索値: {target}")
    print(f"インデックス: {result}")
    print()
    
    # 階乗計算の例
    print("=== 階乗計算（再帰） ===")
    n = 5
    result = factorial_recursive(n)
    print(f"{n}! = {result}")
    print()
    
    # 文字列マッチングの例
    print("=== 文字列マッチング ===")
    text = "ABABDABACDABABCABCABCABCABC"
    pattern = "ABABCABCABCABC"
    matches = string_matching_brute_force(text, pattern)
    print(f"テキスト: {text}")
    print(f"パターン: {pattern}")
    print(f"マッチした位置: {matches}")
    print()
    
    # バブルソートの例
    print("=== バブルソート ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = bubble_sort(arr)
    print(f"元の配列: {arr}")
    print(f"ソート後: {sorted_arr}")
    print()
    
    # 再帰的最小値探索の例
    print("=== 再帰的最小値探索 ===")
    arr = [64, 34, 25, 12, 22, 11, 90]
    min_val = find_min_recursive(arr)
    print(f"配列: {arr}")
    print(f"最小値: {min_val}")
