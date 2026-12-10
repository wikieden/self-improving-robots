"""第 10 章 · 技能库自己长大：新奇又学得会的任务、进化搜索留优、技能库的复用率和检索噪声。

讲义：self-improving-robots/notes/lessons/10-skill-library.md；运行：uv run python ch10_skill_library.py
"学得会程度"p(1−p) 是讲义用来说明 RATs 思路的简化，不是论文原公式；数字都是编的。
"""

import numpy as np


def learnability(p: np.ndarray) -> np.ndarray:
    """成功率 p 的任务，结果的方差 p(1−p)：0 或 1 时没东西可学，0.5 时最大。"""
    return p * (1 - p)


def evolve_select(scores: list[float], keep: int) -> list[int]:
    """进化搜索的一代：按得分留前 keep 个程序（返回下标），下一代从它们改出来。"""
    return [int(i) for i in np.argsort(scores)[::-1][:keep]]


def reuse_rate(calls_from_library: int, total_calls: int) -> float:
    """技能复用率：新任务的程序里，有多少调用来自库里已有技能。"""
    return calls_from_library / total_calls


def retrieval_precision(relevant: int, library_size: int, k: int) -> float:
    """随机挑 k 条时挑中相关技能的期望比例（库越大、相关越少，越容易检索到噪声）。"""
    return min(relevant, k) / k if library_size <= k else relevant / library_size


def main() -> None:
    print("\n第二步 学得会程度 p(1−p)：成功率 0.05 / 0.5 / 0.95")
    print(learnability(np.array([0.05, 0.5, 0.95])))
    print("\n第三步 进化搜索：6 个候选程序得分，留 2 个")
    scores = [0.2, 0.7, 0.4, 0.9, 0.1, 0.6]
    print("留下", evolve_select(scores, 2))
    print("\n第四步 复用率：新任务 10 次技能调用，7 次来自库", reuse_rate(7, 10))
    print("随机检索的精度：库 20 条、相关 4 条", retrieval_precision(4, 20, 3), "；库 200 条、相关 4 条", retrieval_precision(4, 200, 3))


if __name__ == "__main__":
    main()
