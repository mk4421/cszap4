"""
Greedy Algorithms (貪欲法)
各段階で局所的に最適な選択を行う手法
"""

import heapq
from collections import defaultdict

def dijkstra_shortest_path(graph, start):
    """
    ダイクストラ法 - O((V + E) log V) time complexity
    重み付きグラフの単一始点最短経路
    """
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    
    # 優先度付きキュー（最小ヒープ）
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_distance, current = heapq.heappop(pq)
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for neighbor, weight in graph[current].items():
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current
                heapq.heappush(pq, (distance, neighbor))
    
    return distances, previous

def kruskal_mst(edges, num_vertices):
    """
    クラスカル法 - O(E log E) time complexity
    最小全域木を求める
    """
    class UnionFind:
        def __init__(self, n):
            self.parent = list(range(n))
            self.rank = [0] * n
        
        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]
        
        def union(self, x, y):
            px, py = self.find(x), self.find(y)
            if px == py:
                return False
            if self.rank[px] < self.rank[py]:
                px, py = py, px
            self.parent[py] = px
            if self.rank[px] == self.rank[py]:
                self.rank[px] += 1
            return True
    
    # エッジを重みでソート
    edges.sort(key=lambda x: x[2])
    
    uf = UnionFind(num_vertices)
    mst = []
    total_weight = 0
    
    for u, v, weight in edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight
    
    return mst, total_weight

def fractional_knapsack(items, capacity):
    """
    分数ナップサック問題 - O(n log n) time complexity
    アイテムを分割可能な場合の最適解
    """
    # 価値密度（価値/重量）で降順ソート
    items_with_ratio = [(value/weight, weight, value, i) for i, (weight, value) in enumerate(items)]
    items_with_ratio.sort(reverse=True)
    
    total_value = 0
    remaining_capacity = capacity
    selected_items = []
    
    for ratio, weight, value, original_index in items_with_ratio:
        if remaining_capacity >= weight:
            # アイテム全体を選択
            total_value += value
            remaining_capacity -= weight
            selected_items.append((original_index, 1.0))  # 100%選択
        elif remaining_capacity > 0:
            # アイテムの一部を選択
            fraction = remaining_capacity / weight
            total_value += value * fraction
            selected_items.append((original_index, fraction))
            remaining_capacity = 0
            break
    
    return total_value, selected_items

def activity_selection(activities):
    """
    活動選択問題 - O(n log n) time complexity
    重複しない最大数の活動を選択
    """
    # 終了時刻でソート
    activities.sort(key=lambda x: x[1])
    
    selected = []
    last_finish_time = 0
    
    for start, finish, activity_id in activities:
        if start >= last_finish_time:
            selected.append((start, finish, activity_id))
            last_finish_time = finish
    
    return selected

def huffman_coding(frequencies):
    """
    ハフマン符号 - O(n log n) time complexity
    文字の出現頻度に基づく可変長符号
    """
    class Node:
        def __init__(self, char=None, freq=0, left=None, right=None):
            self.char = char
            self.freq = freq
            self.left = left
            self.right = right
        
        def __lt__(self, other):
            return self.freq < other.freq
    
    # 優先度付きキューに初期ノードを追加
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)
    
    # ハフマン木の構築
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(freq=left.freq + right.freq, left=left, right=right)
        heapq.heappush(heap, merged)
    
    root = heap[0] if heap else None
    
    # 符号の生成
    codes = {}
    
    def generate_codes(node, code=""):
        if node:
            if node.char:
                codes[node.char] = code or "0"  # 単一文字の場合
            else:
                generate_codes(node.left, code + "0")
                generate_codes(node.right, code + "1")
    
    generate_codes(root)
    return codes

def coin_change_greedy(coins, amount):
    """
    貪欲法によるコイン問題 - O(n) time complexity
    注意: 一般的なコインセットでは最適解が保証されない
    """
    coins.sort(reverse=True)  # 大きい順にソート
    result = []
    
    for coin in coins:
        count = amount // coin
        if count > 0:
            result.extend([coin] * count)
            amount -= coin * count
    
    if amount > 0:
        return None  # お釣りを作れない
    
    return result

def job_scheduling_with_deadline(jobs):
    """
    締切付きジョブスケジューリング - O(n²) time complexity
    利益を最大化するジョブの選択
    """
    # 利益の降順でソート
    jobs.sort(key=lambda x: x[1], reverse=True)
    
    max_deadline = max(job[2] for job in jobs)
    schedule = [None] * max_deadline
    total_profit = 0
    
    for job_id, profit, deadline in jobs:
        # 可能な最も遅い時刻に配置
        for slot in range(min(deadline, max_deadline) - 1, -1, -1):
            if schedule[slot] is None:
                schedule[slot] = job_id
                total_profit += profit
                break
    
    return [job for job in schedule if job is not None], total_profit

def minimum_spanning_tree_prim(graph):
    """
    プリム法 - O((V + E) log V) time complexity
    最小全域木を求める
    """
    if not graph:
        return [], 0
    
    start_vertex = next(iter(graph))
    mst_edges = []
    visited = {start_vertex}
    total_weight = 0
    
    # 隣接エッジをヒープに追加
    edges = []
    for neighbor, weight in graph[start_vertex].items():
        heapq.heappush(edges, (weight, start_vertex, neighbor))
    
    while edges and len(visited) < len(graph):
        weight, u, v = heapq.heappop(edges)
        
        if v in visited:
            continue
        
        # エッジを追加
        mst_edges.append((u, v, weight))
        total_weight += weight
        visited.add(v)
        
        # 新しい頂点の隣接エッジを追加
        for neighbor, edge_weight in graph[v].items():
            if neighbor not in visited:
                heapq.heappush(edges, (edge_weight, v, neighbor))
    
    return mst_edges, total_weight

if __name__ == "__main__":
    # ダイクストラ法の例
    print("=== ダイクストラ法 ===")
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'C': 1, 'D': 5},
        'C': {'D': 8, 'E': 10},
        'D': {'E': 2},
        'E': {}
    }
    distances, previous = dijkstra_shortest_path(graph, 'A')
    print(f"グラフ: {graph}")
    print(f"Aからの最短距離: {distances}")
    print()
    
    # クラスカル法の例
    print("=== クラスカル法（最小全域木） ===")
    edges = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
    mst, total_weight = kruskal_mst(edges, 4)
    print(f"エッジ: {edges}")
    print(f"最小全域木: {mst}")
    print(f"総重み: {total_weight}")
    print()
    
    # 分数ナップサック問題の例
    print("=== 分数ナップサック問題 ===")
    items = [(10, 60), (20, 100), (30, 120)]  # (重量, 価値)
    capacity = 50
    max_value, selected = fractional_knapsack(items, capacity)
    print(f"アイテム（重量, 価値）: {items}")
    print(f"容量: {capacity}")
    print(f"最大価値: {max_value}")
    print(f"選択されたアイテム（インデックス, 割合）: {selected}")
    print()
    
    # 活動選択問題の例
    print("=== 活動選択問題 ===")
    activities = [(1, 4, 'A'), (3, 5, 'B'), (0, 6, 'C'), (5, 7, 'D'), (3, 9, 'E'), (5, 9, 'F'), (6, 10, 'G'), (8, 11, 'H'), (8, 12, 'I'), (2, 14, 'J'), (12, 16, 'K')]
    selected_activities = activity_selection(activities)
    print(f"活動（開始, 終了, ID）: {activities}")
    print(f"選択された活動: {selected_activities}")
    print()
    
    # ハフマン符号の例
    print("=== ハフマン符号 ===")
    frequencies = {'A': 5, 'B': 9, 'C': 12, 'D': 13, 'E': 16, 'F': 45}
    codes = huffman_coding(frequencies)
    print(f"文字頻度: {frequencies}")
    print(f"ハフマン符号: {codes}")
    print()
    
    # コイン問題の例
    print("=== コイン問題（貪欲法） ===")
    coins = [1, 5, 10, 25]
    amount = 67
    result = coin_change_greedy(coins, amount)
    print(f"コインの種類: {coins}")
    print(f"金額: {amount}")
    print(f"使用するコイン: {result}")
    print(f"コイン数: {len(result) if result else 0}")
    print()
    
    # ジョブスケジューリングの例
    print("=== 締切付きジョブスケジューリング ===")
    jobs = [('J1', 20, 2), ('J2', 15, 2), ('J3', 10, 1), ('J4', 5, 3), ('J5', 1, 3)]  # (ID, 利益, 締切)
    schedule, total_profit = job_scheduling_with_deadline(jobs)
    print(f"ジョブ（ID, 利益, 締切）: {jobs}")
    print(f"スケジュール: {schedule}")
    print(f"総利益: {total_profit}")
