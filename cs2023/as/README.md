# AL-Strategies: Algorithmic Strategies

このリポジトリは、アルゴリズムの戦略とパラダイムについての実装例を提供します。

## CS Core

### 1. パラダイム (Paradigms)

#### a. Brute-Force（総当たり法）
- **概要**: すべての可能な解を試行して最適解を見つける手法
- **特徴**: 実装が簡単だが、時間計算量が大きい
- **例**: 線形探索、選択ソート、巡回セールスマン問題、ナップサック問題
- **実装**: `brute_force.py`

#### b. Decrease-and-Conquer（縮小統治法）
問題のサイズを縮小して解決する手法

##### i. By a Constant（定数による縮小）
- **概要**: 問題サイズを定数だけ縮小
- **例**: 挿入ソート、トポロジカルソート
- **実装**: `decrease_by_constant.py`

##### ii. By a Constant Factor（定数倍による縮小）
- **概要**: 問題サイズを定数倍縮小
- **例**: 二分探索
- **実装**: `decrease_by_factor.py`

##### iii. By a Variable Size（可変サイズによる縮小）
- **概要**: 問題に応じて縮小サイズが変わる
- **例**: ユークリッドの互除法
- **実装**: `decrease_by_variable.py`

#### c. Divide-and-Conquer（分割統治法）
- **概要**: 問題を小さな部分問題に分割し、再帰的に解決
- **特徴**: 効率的な解決が可能
- **例**: 二分探索、クイックソート、マージソート、Strassenの行列乗算
- **実装**: `divide_and_conquer.py`

#### d. Greedy（貪欲法）
- **概要**: 各段階で局所的に最適な選択を行う
- **特徴**: 単純だが、必ずしも最適解が得られない
- **例**: ダイクストラ法、クラスカル法、ナップサック問題
- **実装**: `greedy.py`

#### e. Transform-and-Conquer（変換統治法）
問題を変換してから解決する手法

##### i. Instance Simplification（インスタンス簡素化）
- **概要**: 問題インスタンスを簡素化
- **例**: リストの事前ソートによる重複検出
- **実装**: `transform_instance.py`

##### ii. Representation Change（表現変更）
- **概要**: データ構造や表現を変更
- **例**: ヒープソート
- **実装**: `transform_representation.py`

##### iii. Problem Reduction（問題縮約）
- **概要**: 別の既知の問題に変換
- **例**: 最小公倍数、線形プログラミング
- **実装**: `transform_reduction.py`

##### iv. Dynamic Programming（動的プログラミング）
- **概要**: 部分問題の解を記録して再利用
- **例**: Floyd-Warshall法、Bellman-Ford法
- **実装**: `dynamic_programming.py`

#### f. Space vs Time Tradeoffs（空間と時間のトレードオフ）
- **概要**: 空間複雑度と時間複雑度の関係を最適化
- **例**: ハッシュ法
- **実装**: `space_time_tradeoff.py`

### 2. 指数的成長の処理 (Handling Exponential Growth)
- **概要**: 指数的に増大する問題空間の効率的な探索
- **例**: ヒューリスティックA*、分枝限定法、バックトラッキング
- **実装**: `exponential_growth.py`

### 3. 反復 vs 再帰 (Iteration vs Recursion)
- **概要**: 同じ問題を反復と再帰の両方で解決する手法の比較
- **例**: 階乗計算、木探索
- **実装**: `iteration_vs_recursion.py`

## KA Core

### 4. パラダイム (Paradigms)

#### a. Approximation Algorithms（近似アルゴリズム）
- **概要**: 最適解に近い解を効率的に求める
- **特徴**: 計算複雑度を下げて実用的な解を提供
- **実装**: `approximation_algorithms.py`

#### b. Iterative Improvement（反復改善法）
- **概要**: 解を段階的に改善していく手法
- **例**: Ford-Fulkerson法、シンプレックス法
- **実装**: `iterative_improvement.py`

#### c. Randomized/Stochastic Algorithms（確率的アルゴリズム）
- **概要**: 乱数を利用して問題を解決する手法
- **例**: 最大カット問題、ボールとビン問題
- **実装**: `randomized_algorithms.py`

## ファイル構成

```
├── README.md
├── brute_force.py
├── decrease_by_constant.py
├── decrease_by_factor.py
├── decrease_by_variable.py
├── divide_and_conquer.py
├── greedy.py
├── transform_instance.py
├── transform_representation.py
├── transform_reduction.py
├── dynamic_programming.py
├── space_time_tradeoff.py
├── exponential_growth.py
├── iteration_vs_recursion.py
├── approximation_algorithms.py
├── iterative_improvement.py
└── randomized_algorithms.py
```

## 実行方法

各ファイルは独立して実行可能です：

```bash
python brute_force.py
python divide_and_conquer.py
# など
```

## 注意事項

- 各実装は教育目的のため、実際のプロダクションコードとは異なる場合があります
- アルゴリズムの時間計算量と空間計算量についてもコメントで説明しています
- 実装例は理解しやすさを重視しており、最適化されていない場合があります