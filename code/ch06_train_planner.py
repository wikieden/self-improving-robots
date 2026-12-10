"""第 6 章 · 训练规划器本身：留一法优势、全同组没有梯度、一轮能用多少组。

讲义：self-improving-robots/notes/lessons/06-train-planner.md；运行：uv run python ch06_train_planner.py
奖励是编的；64 组 × 6 次 = 384 局来自 AgenticRoboRL 附录 C.2。
"""

import numpy as np


def loo_advantage(rewards: list[float]) -> np.ndarray:
    """留一法（leave-one-out）优势：A_i = R_i − 其余 G−1 次的平均。"""
    r = np.asarray(rewards, dtype=float)
    g = len(r)
    return r - (r.sum() - r) / (g - 1)


def useful_groups(groups: list[list[float]]) -> int:
    """全组奖励相同（全成或全败）时优势全是 0，不产生训练样本。返回有用的组数。"""
    return sum(1 for g in groups if len(set(g)) > 1)


def p_mixed_group(p: float, g: int) -> float:
    """单次成功率 p、每组 g 次时，一组"有成有败"（有梯度）的概率 = 1 − p^g − (1−p)^g。"""
    return 1 - p**g - (1 - p) ** g


def main() -> None:
    print("\n第二步 留一法优势：一组 4 次，奖励 [1, 0, 0, 1]")
    print(loo_advantage([1, 0, 0, 1]).round(3))
    print("和 GRPO 的组均值对比：r − mean =", (np.array([1, 0, 0, 1]) - 0.5).round(3))
    print("\n第二步 哪些组有梯度")
    groups = [[1, 1, 1, 1], [0, 0, 0, 0], [1, 0, 0, 1], [0, 0, 1, 0]]
    print("有用组数", useful_groups(groups), "/", len(groups))
    print("\n第三步 一轮的规模：64 组 × 6 次")
    print("局数", 64 * 6)
    for p in (0.1, 0.5, 0.9):
        print(f"  单次成功率 {p}: 一组有梯度的概率 {p_mixed_group(p, 6):.3f}")


if __name__ == "__main__":
    main()
