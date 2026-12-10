"""第 2 章 · 最小自改进闭环：生成 → 筛选 → 训练，筛选器准、带噪、有漏洞三种情况。

讲义：self-improving-robots/notes/lessons/02-filter-loop.md；运行：uv run python ch02_filter_loop.py
玩具设定（编的）：4 个动作 A/B/C/D，真实成功率 s；"训练"= 把策略换成筛过的数据分布（完美拟合）。
"""

import numpy as np

S_TRUE = np.array([0.2, 0.5, 0.9, 0.1])  # 4 个动作各自真的能成功的概率
PI0 = np.array([0.4, 0.3, 0.2, 0.1])  # 初始策略选每个动作的概率


def true_success(pi: np.ndarray, s: np.ndarray = S_TRUE) -> float:
    """策略的真实成功率 = Σ π_i s_i。"""
    return float(pi @ s)


def filtered_bc_step(pi: np.ndarray, accept: np.ndarray) -> np.ndarray:
    """一轮闭环：按 π 生成，筛选器以概率 accept_i 留下动作 i，再把策略拟合成留下来的数据分布。"""
    kept = pi * accept
    return kept / kept.sum()


def run_loop(pi0: np.ndarray, accept: np.ndarray, rounds: int) -> list[float]:
    """跑 rounds 轮，返回每轮（含第 0 轮）的真实成功率。"""
    pi, out = pi0.copy(), [true_success(pi0)]
    for _ in range(rounds):
        pi = filtered_bc_step(pi, accept)
        out.append(true_success(pi))
    return out


def noisy_accept(s: np.ndarray, false_pos: float) -> np.ndarray:
    """带噪筛选器：真成功一定留，真失败以 false_pos 的概率被误留。"""
    return s + false_pos * (1 - s)


def main() -> None:
    print("\n第二步 准的筛选器：只留真成功")
    pi1 = filtered_bc_step(PI0, S_TRUE)
    print("第 0 轮成功率", round(true_success(PI0), 3), "；筛过的数据分布", pi1.round(3))
    print("第 1 轮成功率", round(true_success(pi1), 3))
    print("五轮", np.round(run_loop(PI0, S_TRUE, 5), 3))
    print("\n第二步 为什么不会变差：新成功率 = E[s²] / E[s]")
    es, es2 = PI0 @ S_TRUE, PI0 @ S_TRUE**2
    print("E[s] =", round(es, 3), " E[s²] =", round(es2, 4), " E[s²]/E[s] =", round(es2 / es, 3))
    print("\n第三步 带噪筛选器：失败有 30% 被误留")
    print("五轮", np.round(run_loop(PI0, noisy_accept(S_TRUE, 0.3), 5), 3))
    print("\n第三步 有漏洞的筛选器：D 其实只成功 10%，却被判成功 95%")
    loophole = np.array([0.2, 0.5, 0.9, 0.95])
    print("五轮", np.round(run_loop(PI0, loophole, 5), 3))


if __name__ == "__main__":
    main()
