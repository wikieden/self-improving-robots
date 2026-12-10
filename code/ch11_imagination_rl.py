"""第 11 章 · 在想象里练：想象 rollout 算优势、误差随时域累积、可信度控制想象比例、钻想象的空子。

讲义：self-improving-robots/notes/lessons/11-imagination-rl.md；运行：uv run python ch11_imagination_rl.py
奖励曲线、误差都是编的。
"""

import numpy as np

A_GRID = np.linspace(0, 1, 11)  # 一维动作 0, 0.1, …, 1


def imagined_advantage(values: np.ndarray) -> np.ndarray:
    """RISE 式：对同一状态采几个动作块，在想象里滚到底，价值模型打分；优势 = 分 − 组平均。"""
    return values - values.mean()


def compound_error(e: float, h: int) -> float:
    """每步有 e 的概率预测出错，滚 h 步之后至少错一次的概率 1 − (1−e)^h。"""
    return 1 - (1 - e) ** h


def trust_schedule(reliability: float, max_ratio: float, max_h: int) -> tuple[float, int]:
    """MERL 思路的简化：模拟器越可信，想象数据占比越高、滚得越长。"""
    return reliability * max_ratio, max(1, int(reliability * max_h))


def true_reward(a: np.ndarray) -> np.ndarray:
    """真实奖励：在 a = 0.3 附近最好。"""
    return np.exp(-((a - 0.3) ** 2) / 0.02)


def model_reward(a: np.ndarray, bump: float) -> np.ndarray:
    """世界模型算出的奖励：大体对，但在 a = 0.8（数据少的地方）多出一个假峰。"""
    return true_reward(a) + bump * np.exp(-((a - 0.8) ** 2) / 0.01)


def main() -> None:
    print("\n第一步 想象里 4 个动作块的价值 [0.2, 0.6, 0.5, 0.1] → 优势")
    print(imagined_advantage(np.array([0.2, 0.6, 0.5, 0.1])).round(3))
    print("\n第三步 每步出错 5%，滚 5 / 20 步")
    print(round(compound_error(0.05, 5), 3), round(compound_error(0.05, 20), 3))
    print("可信度 0.3 / 0.9（最多 80% 想象数据、最长 20 步）", trust_schedule(0.3, 0.8, 20), trust_schedule(0.9, 0.8, 20))
    print("\n第四步 钻空子：只看模型奖励选动作")
    m = model_reward(A_GRID, 1.5)
    best = A_GRID[int(m.argmax())]
    print("模型最喜欢 a =", round(float(best), 1), "；它的真实奖励", round(float(true_reward(np.array([best]))[0]), 3))
    print("真正最好的 a = 0.3，真实奖励", round(float(true_reward(np.array([0.3]))[0]), 3))


if __name__ == "__main__":
    main()
