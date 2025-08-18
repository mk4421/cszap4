"""
複雑性解析とNP完全問題の実装例

理論的な概念の実装とデモンストレーション
"""

import time
import random
import math
from typing import List, Set, Dict, Tuple, Optional
import itertools
from collections import defaultdict


class ComplexityAnalysis:
    """複雑性解析の実装とツール"""

    def measure_execution_time(self, func, *args, **kwargs):
        """関数の実行時間を測定"""
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        return result, execution_time

    def compare_algorithms(self, algorithms: Dict[str, callable], test_data, sizes: List[int]):
        """複数のアルゴリズムの性能を比較"""
        results = {}
        
        for name, algorithm in algorithms.items():
            results[name] = []
            
        for size in sizes:
            # テストデータを指定サイズに調整
            if hasattr(test_data, '__len__'):
                current_data = test_data[:size]
            else:
                current_data = test_data(size)
            
            print(f"\n入力サイズ: {size}")
            
            for name, algorithm in algorithms.items():
                try:
                    _, exec_time = self.measure_execution_time(algorithm, current_data)
                    results[name].append((size, exec_time))
                    print(f"  {name}: {exec_time:.6f}秒")
                except Exception as e:
                    print(f"  {name}: エラー ({str(e)})")
                    results[name].append((size, None))
        
        return results

    def estimate_big_o(self, times: List[Tuple[int, float]], complexity_functions: Dict[str, callable]):
        """実行時間から Big-O を推定"""
        best_fit = None
        best_correlation = -1
        
        sizes = [size for size, _ in times if _ is not None]
        execution_times = [time for _, time in times if time is not None]
        
        if len(execution_times) < 2:
            return "データ不足"
        
        for name, func in complexity_functions.items():
            try:
                # 複雑性関数の値を計算
                complexity_values = [func(size) for size in sizes]
                
                # 正規化（最初の値で割る）
                if complexity_values[0] > 0 and execution_times[0] > 0:
                    normalized_complexity = [val / complexity_values[0] for val in complexity_values]
                    normalized_times = [time / execution_times[0] for time in execution_times]
                    
                    # 相関係数を計算
                    correlation = self._calculate_correlation(normalized_complexity, normalized_times)
                    
                    if correlation > best_correlation:
                        best_correlation = correlation
                        best_fit = name
            except:
                continue
        
        return f"{best_fit} (相関係数: {best_correlation:.3f})"

    def _calculate_correlation(self, x: List[float], y: List[float]) -> float:
        """ピアソンの相関係数を計算"""
        n = len(x)
        if n < 2:
            return 0
        
        mean_x = sum(x) / n
        mean_y = sum(y) / n
        
        numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        
        sum_sq_x = sum((x[i] - mean_x) ** 2 for i in range(n))
        sum_sq_y = sum((y[i] - mean_y) ** 2 for i in range(n))
        
        if sum_sq_x == 0 or sum_sq_y == 0:
            return 0
        
        correlation = numerator / (sum_sq_x * sum_sq_y) ** 0.5
        return correlation


class NPCompleteProblems:
    """NP完全問題の実装例"""

    def sat_solver_bruteforce(self, clauses: List[List[int]], num_variables: int) -> Optional[Dict[int, bool]]:
        """
        充足可能性問題（SAT）の総当たり解法
        clauses: リテラルのリスト（正数は正のリテラル、負数は否定リテラル）
        """
        # 全ての変数割り当てを試す
        for assignment_bits in range(2 ** num_variables):
            assignment = {}
            
            # ビットパターンから変数割り当てを生成
            for var in range(1, num_variables + 1):
                assignment[var] = bool(assignment_bits & (1 << (var - 1)))
            
            # この割り当てでSATが満たされるかチェック
            if self._evaluate_sat(clauses, assignment):
                return assignment
        
        return None  # 充足不可能

    def _evaluate_sat(self, clauses: List[List[int]], assignment: Dict[int, bool]) -> bool:
        """SAT式を評価"""
        for clause in clauses:
            clause_satisfied = False
            for literal in clause:
                var = abs(literal)
                value = assignment[var] if literal > 0 else not assignment[var]
                if value:
                    clause_satisfied = True
                    break
            
            if not clause_satisfied:
                return False
        
        return True

    def knapsack_01_dp(self, weights: List[int], values: List[int], capacity: int) -> Tuple[int, List[int]]:
        """
        0-1ナップサック問題の動的プログラミング解法 - O(nW)
        """
        n = len(weights)
        dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
        
        # DPテーブルの構築
        for i in range(1, n + 1):
            for w in range(1, capacity + 1):
                if weights[i-1] <= w:
                    dp[i][w] = max(
                        values[i-1] + dp[i-1][w - weights[i-1]],
                        dp[i-1][w]
                    )
                else:
                    dp[i][w] = dp[i-1][w]
        
        # 解の復元
        selected_items = []
        w = capacity
        for i in range(n, 0, -1):
            if dp[i][w] != dp[i-1][w]:
                selected_items.append(i-1)
                w -= weights[i-1]
        
        return dp[n][capacity], selected_items

    def knapsack_01_bruteforce(self, weights: List[int], values: List[int], capacity: int) -> Tuple[int, List[int]]:
        """
        0-1ナップサック問題の総当たり解法 - O(2^n)
        """
        n = len(weights)
        max_value = 0
        best_selection = []
        
        # 全ての部分集合を試す
        for selection_bits in range(2 ** n):
            current_weight = 0
            current_value = 0
            current_selection = []
            
            for i in range(n):
                if selection_bits & (1 << i):
                    current_weight += weights[i]
                    current_value += values[i]
                    current_selection.append(i)
            
            if current_weight <= capacity and current_value > max_value:
                max_value = current_value
                best_selection = current_selection
        
        return max_value, best_selection

    def tsp_dynamic_programming(self, distances: List[List[int]]) -> Tuple[int, List[int]]:
        """
        巡回セールスマン問題の動的プログラミング解法 - O(n²2^n)
        Held-Karp アルゴリズム
        """
        n = len(distances)
        
        # dp[mask][i] = マスクで表される都市集合を訪問して都市iで終わる最小コスト
        dp = {}
        parent = {}
        
        # 初期化：都市0から各都市への直接パス
        for i in range(1, n):
            dp[(1 << i, i)] = distances[0][i]
            parent[(1 << i, i)] = 0
        
        # 部分集合のサイズを2からn-1まで増やしていく
        for subset_size in range(2, n):
            for mask in range(1, 1 << n):
                if bin(mask).count('1') != subset_size:
                    continue
                
                for i in range(1, n):
                    if not (mask & (1 << i)):
                        continue
                    
                    prev_mask = mask ^ (1 << i)
                    min_cost = float('inf')
                    min_prev = -1
                    
                    for j in range(1, n):
                        if i == j or not (prev_mask & (1 << j)):
                            continue
                        
                        cost = dp.get((prev_mask, j), float('inf')) + distances[j][i]
                        if cost < min_cost:
                            min_cost = cost
                            min_prev = j
                    
                    if min_cost < float('inf'):
                        dp[(mask, i)] = min_cost
                        parent[(mask, i)] = min_prev
        
        # 最終的に都市0に戻る最小コストを計算
        final_mask = (1 << n) - 2  # 都市0以外の全都市
        min_cost = float('inf')
        last_city = -1
        
        for i in range(1, n):
            cost = dp.get((final_mask, i), float('inf')) + distances[i][0]
            if cost < min_cost:
                min_cost = cost
                last_city = i
        
        # パスの復元
        path = [0]
        mask = final_mask
        current = last_city
        
        while current != -1:
            path.append(current)
            prev_mask = mask
            mask ^= (1 << current)
            current = parent.get((prev_mask, current), -1)
        
        path.reverse()
        return min_cost, path

    def graph_coloring_backtrack(self, graph: List[List[int]], num_colors: int) -> Optional[Dict[int, int]]:
        """
        グラフ彩色問題のバックトラック解法
        """
        n = len(graph)
        coloring = {}
        
        def is_safe(vertex, color):
            for neighbor in range(n):
                if graph[vertex][neighbor] == 1 and neighbor in coloring:
                    if coloring[neighbor] == color:
                        return False
            return True
        
        def backtrack(vertex):
            if vertex == n:
                return True
            
            for color in range(num_colors):
                if is_safe(vertex, color):
                    coloring[vertex] = color
                    if backtrack(vertex + 1):
                        return True
                    del coloring[vertex]
            
            return False
        
        if backtrack(0):
            return coloring
        return None


class ComplexityClassDemonstration:
    """計算量クラスのデモンストレーション"""

    def demonstrate_p_vs_np(self):
        """P vs NP の概念を実演"""
        print("=== P vs NP クラスの実演 ===\n")
        
        np_problems = NPCompleteProblems()
        
        # SAT問題の例
        print("1. 充足可能性問題 (SAT) - NP完全")
        # (x1 ∨ ¬x2) ∧ (x2 ∨ x3) ∧ (¬x1 ∨ ¬x3)
        clauses = [[1, -2], [2, 3], [-1, -3]]
        
        start_time = time.time()
        solution = np_problems.sat_solver_bruteforce(clauses, 3)
        solve_time = time.time() - start_time
        
        print(f"  問題: (x1 ∨ ¬x2) ∧ (x2 ∨ x3) ∧ (¬x1 ∨ ¬x3)")
        print(f"  解: {solution}")
        print(f"  解を見つける時間: {solve_time:.6f}秒")
        
        if solution:
            # 解の検証（多項式時間）
            start_time = time.time()
            is_valid = np_problems._evaluate_sat(clauses, solution)
            verify_time = time.time() - start_time
            print(f"  解の検証時間: {verify_time:.6f}秒")
            print(f"  解は正しい: {is_valid}")
        
        print("\n2. ナップサック問題 - NP完全")
        weights = [2, 1, 3, 2]
        values = [12, 10, 20, 15]
        capacity = 5
        
        # 総当たり法（指数時間）
        start_time = time.time()
        bf_value, bf_items = np_problems.knapsack_01_bruteforce(weights, values, capacity)
        bf_time = time.time() - start_time
        
        # 動的プログラミング法（疑似多項式時間）
        start_time = time.time()
        dp_value, dp_items = np_problems.knapsack_01_dp(weights, values, capacity)
        dp_time = time.time() - start_time
        
        print(f"  重み: {weights}, 価値: {values}, 容量: {capacity}")
        print(f"  総当たり法: 価値={bf_value}, アイテム={bf_items}, 時間={bf_time:.6f}秒")
        print(f"  DP法: 価値={dp_value}, アイテム={dp_items}, 時間={dp_time:.6f}秒")

    def demonstrate_complexity_growth(self):
        """複雑性の増加率を実演"""
        print("\n=== 複雑性の増加率実演 ===")
        
        import math
        
        sizes = [1, 5, 10, 15, 20]
        
        print("n\tO(1)\tO(log n)\tO(n)\tO(n log n)\tO(n²)\tO(2^n)\tO(n!)")
        print("-" * 80)
        
        for n in sizes:
            constant = 1
            logarithmic = math.log2(n) if n > 0 else 0
            linear = n
            log_linear = n * math.log2(n) if n > 0 else 0
            quadratic = n * n
            exponential = 2 ** n if n <= 20 else "∞"
            factorial = math.factorial(n) if n <= 12 else "∞"
            
            print(f"{n}\t{constant}\t{logarithmic:.2f}\t\t{linear}\t{log_linear:.2f}\t\t{quadratic}\t{exponential}\t{factorial}")


def main():
    """メイン実行関数"""
    analysis = ComplexityAnalysis()
    demo = ComplexityClassDemonstration()
    
    # 複雑性クラスのデモンストレーション
    demo.demonstrate_complexity_growth()
    demo.demonstrate_p_vs_np()
    
    # アルゴリズムの比較例
    from complexity_examples import ComplexityExamples
    examples = ComplexityExamples()
    
    print("\n=== ソートアルゴリズムの比較 ===")
    
    def generate_test_data(size):
        data = list(range(size))
        random.shuffle(data)
        return data
    
    algorithms = {
        "マージソート O(n log n)": examples.merge_sort,
        "選択ソート O(n²)": examples.selection_sort,
        "挿入ソート O(n²)": examples.insertion_sort,
    }
    
    sizes = [100, 200, 500]
    results = analysis.compare_algorithms(algorithms, generate_test_data, sizes)
    
    # 複雑性推定のための関数
    complexity_functions = {
        "O(n log n)": lambda n: n * math.log2(n),
        "O(n²)": lambda n: n * n,
        "O(n³)": lambda n: n * n * n,
    }
    
    print("\n=== 複雑性推定 ===")
    for alg_name, times in results.items():
        if times and all(time is not None for _, time in times):
            estimated = analysis.estimate_big_o(times, complexity_functions)
            print(f"{alg_name}: {estimated}")


if __name__ == "__main__":
    main()
