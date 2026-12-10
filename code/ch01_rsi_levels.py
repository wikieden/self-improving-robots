"""第 1 章 · 什么是递归自改进：固定改进器 vs 会改进自己的改进器，四个层级怎么判。

讲义：self-improving-robots/notes/lessons/01-rsi-levels.md；运行：uv run python ch01_rsi_levels.py
数字都是编的，只为演示"每轮补上剩余差距的一部分"这个模型。
"""

import numpy as np


def fixed_improver(p0: float, a: float, rounds: int) -> np.ndarray:
    """改进器不变：每轮补上剩余差距 (1 - p) 的固定比例 a。返回第 0..rounds 轮的成功率。"""
    p = [p0]
    for _ in range(rounds):
        p.append(p[-1] + a * (1 - p[-1]))
    return np.array(p)


def meta_improver(p0: float, a0: float, da: float, rounds: int, a_max: float = 0.9) -> np.ndarray:
    """改进器自己也在变好：每轮之后比例 a 再加 da（封顶 a_max）。"""
    p, a = [p0], a0
    for _ in range(rounds):
        p.append(p[-1] + a * (1 - p[-1]))
        a = min(a_max, a + da)
    return np.array(p)


def gains(p: np.ndarray) -> np.ndarray:
    """每一轮的增益 Δ_k = p_{k+1} - p_k。"""
    return np.diff(p)


def rsi_level(feedback_in_episode: bool, persists: bool, next_round_starts_from_it: bool, improves_process: bool) -> int:
    """按四个判断问题给层级：从高往低问，第一个"是"的就是它的层级；全是"否"返回 0。"""
    if improves_process:
        return 4
    if next_round_starts_from_it:
        return 3
    if persists:
        return 2
    if feedback_in_episode:
        return 1
    return 0


def main() -> None:
    print("\n第三步 固定改进器：每轮补上剩余差距的 30%")
    p = fixed_improver(0.4, 0.3, 3)
    print("成功率", p.round(3), "增益", gains(p).round(3))
    print("\n第三步 会改进自己的改进器：a 从 0.3 起每轮 +0.1")
    q = meta_improver(0.4, 0.3, 0.1, 3)
    print("成功率", q.round(3), "增益", gains(q).round(3))
    print("\n第二步 用四个问题判层级")
    examples = {
        "Inner Monologue（看反馈重试）": (True, False, False, False),
        "技能库：成功程序存起来下次用": (True, True, False, False),
        "STaR：筛过的数据训出下一版，再生成": (True, True, True, False),
        "Darwin Gödel Machine：改自己的改进代码": (True, True, True, True),
    }
    for name, ans in examples.items():
        print(f"  {name} → L{rsi_level(*ans)}")


if __name__ == "__main__":
    main()
