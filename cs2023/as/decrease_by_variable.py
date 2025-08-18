"""
Decrease-and-Conquer by Variable Size (可変サイズによる縮小統治法)
問題に応じて縮小サイズが変わる手法
"""

def euclidean_gcd(a, b):
    """
    ユークリッドの互除法 - O(log min(a,b)) time complexity
    最大公約数を求める
    縮小サイズは剰余によって決まる（可変）
    """
    while b != 0:
        remainder = a % b
        a, b = b, remainder
    return a

def euclidean_gcd_recursive(a, b):
    """
    ユークリッドの互除法（再帰版）
    """
    if b == 0:
        return a
    return euclidean_gcd_recursive(b, a % b)

def extended_euclidean_gcd(a, b):
    """
    拡張ユークリッドの互除法 - O(log min(a,b)) time complexity
    ax + by = gcd(a,b) の整数解x, yも求める
    """
    if b == 0:
        return a, 1, 0
    
    gcd, x1, y1 = extended_euclidean_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    
    return gcd, x, y

def selection_by_median_of_medians(arr, k):
    """
    中央値の中央値アルゴリズム - O(n) time complexity
    配列のk番目に小さい要素を線形時間で見つける
    """
    if len(arr) <= 5:
        arr.sort()
        return arr[k-1] if k <= len(arr) else None
    
    # 5個ずつのグループに分割し、各グループの中央値を求める
    medians = []
    for i in range(0, len(arr), 5):
        group = arr[i:i+5]
        group.sort()
        medians.append(group[len(group)//2])
    
    # 中央値の中央値を求める
    median_of_medians = selection_by_median_of_medians(medians, len(medians)//2 + 1)
    
    # 分割
    smaller = [x for x in arr if x < median_of_medians]
    equal = [x for x in arr if x == median_of_medians]
    larger = [x for x in arr if x > median_of_medians]
    
    # k番目の要素がどの部分にあるかを判定
    if k <= len(smaller):
        return selection_by_median_of_medians(smaller, k)
    elif k <= len(smaller) + len(equal):
        return median_of_medians
    else:
        return selection_by_median_of_medians(larger, k - len(smaller) - len(equal))

def josephus_problem(n, k):
    """
    ヨセフス問題 - O(n) time complexity
    n人が円形に座り、k番目ごとに人を除外していく
    """
    def josephus_recursive(n, k):
        if n == 1:
            return 0
        return (josephus_recursive(n-1, k) + k) % n
    
    return josephus_recursive(n, k) + 1  # 1-indexedで返す

def nim_game_optimal_move(piles):
    """
    ニムゲーム - O(n) time complexity
    最適な手を求める（XOR演算を使用）
    """
    xor_sum = 0
    for pile in piles:
        xor_sum ^= pile
    
    if xor_sum == 0:
        return None, "負け状態：どの手も相手に勝機を与える"
    
    # 最適な手を見つける
    for i, pile in enumerate(piles):
        target = pile ^ xor_sum
        if target < pile:
            return i, pile - target
    
    return None, "エラー"

def hanoi_tower(n, source='A', destination='C', auxiliary='B'):
    """
    ハノイの塔 - O(2^n) time complexity
    n個の円盤を移動する手順
    """
    moves = []
    
    def hanoi_recursive(n, src, dest, aux):
        if n == 1:
            moves.append(f"円盤{n}を{src}から{dest}へ移動")
            return
        
        # n-1個の円盤を補助柱に移動
        hanoi_recursive(n-1, src, aux, dest)
        # 最大の円盤を目的地に移動
        moves.append(f"円盤{n}を{src}から{dest}へ移動")
        # n-1個の円盤を目的地に移動
        hanoi_recursive(n-1, aux, dest, src)
    
    hanoi_recursive(n, source, destination, auxiliary)
    return moves

def quickselect(arr, k):
    """
    クイックセレクト - 平均O(n), 最悪O(n²) time complexity
    配列のk番目に小さい要素を見つける
    """
    if len(arr) == 1:
        return arr[0]
    
    # ピボット選択（この例では最初の要素）
    pivot = arr[0]
    
    # 分割
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    larger = [x for x in arr if x > pivot]
    
    # k番目の要素がどの部分にあるかを判定
    if k <= len(smaller):
        return quickselect(smaller, k)
    elif k <= len(smaller) + len(equal):
        return pivot
    else:
        return quickselect(larger, k - len(smaller) - len(equal))

if __name__ == "__main__":
    # ユークリッドの互除法
    print("=== ユークリッドの互除法 ===")
    a, b = 48, 18
    gcd_iter = euclidean_gcd(a, b)
    gcd_rec = euclidean_gcd_recursive(a, b)
    print(f"gcd({a}, {b}) = {gcd_iter} (反復版)")
    print(f"gcd({a}, {b}) = {gcd_rec} (再帰版)")
    print()
    
    # 拡張ユークリッドの互除法
    print("=== 拡張ユークリッドの互除法 ===")
    gcd, x, y = extended_euclidean_gcd(a, b)
    print(f"{a} × {x} + {b} × {y} = {gcd}")
    print(f"検証: {a * x + b * y} = {gcd}")
    print()
    
    # 中央値の中央値アルゴリズム
    print("=== k番目の要素（中央値の中央値） ===")
    arr = [12, 3, 5, 7, 19, 26, 8, 15, 2, 9]
    k = 5
    kth_element = selection_by_median_of_medians(arr.copy(), k)
    print(f"配列: {arr}")
    print(f"{k}番目に小さい要素: {kth_element}")
    print()
    
    # ヨセフス問題
    print("=== ヨセフス問題 ===")
    n, k = 7, 3
    survivor = josephus_problem(n, k)
    print(f"n={n}, k={k}")
    print(f"生き残る人の位置: {survivor}")
    print()
    
    # ニムゲーム
    print("=== ニムゲーム ===")
    piles = [3, 5, 7]
    move_pile, move_count = nim_game_optimal_move(piles)
    print(f"山の状態: {piles}")
    if move_pile is not None:
        print(f"最適な手: 山{move_pile + 1}から{move_count}個取る")
    else:
        print("負け状態です")
    print()
    
    # ハノイの塔
    print("=== ハノイの塔 ===")
    n = 3
    moves = hanoi_tower(n)
    print(f"{n}個の円盤の移動手順:")
    for i, move in enumerate(moves, 1):
        print(f"{i}. {move}")
    print(f"総移動回数: {len(moves)}")
    print()
    
    # クイックセレクト
    print("=== クイックセレクト ===")
    arr = [12, 3, 5, 7, 19, 26, 8, 15, 2, 9]
    k = 5
    kth_element = quickselect(arr.copy(), k)
    print(f"配列: {arr}")
    print(f"{k}番目に小さい要素: {kth_element}")
    print(f"検証（ソート後）: {sorted(arr)[k-1]}")
