"""第 9 章 · 真机自练：EAP 自重置能撑多久、FIND 按弱项选任务、PLD 的残差动作。

讲义：self-improving-robots/notes/lessons/09-real-world-practice.md；运行：uv run python ch09_real_world_practice.py
FIND 的权重公式来自论文式 (9)(10)；30% / 60% / 95% 的例子来自它的图 2；其他数字是编的。
"""

import numpy as np


def expected_cycles_before_help(p_reset: float) -> float:
    """每轮都要靠逆向动作把场景复原，复原成功率 p_reset；第一次复原失败（要人来）前平均能跑几轮。"""
    return 1 / (1 - p_reset)


def find_weights(success: np.ndarray, eps: float) -> np.ndarray:
    """FIND 式 (9)：w_i = max(ε, 1 − p̂_i)。"""
    return np.maximum(eps, 1 - success)


def find_probs(success: np.ndarray, feasible: np.ndarray, eps: float) -> np.ndarray:
    """FIND 式 (10)：把当前场景做不了的任务置 0，再归一化。"""
    w = find_weights(success, eps) * feasible
    return w / w.sum()


def residual_action(a_base: np.ndarray, delta: np.ndarray, scale: float) -> np.ndarray:
    """PLD：最终动作 = 冻结的大模型动作 + scale × 小残差网络的修正。"""
    return a_base + scale * delta


def main() -> None:
    print("\n第一步 自重置：复原成功率 0.9 vs 0.98")
    for p in (0.9, 0.98):
        print(f"  {p}: 平均 {expected_cycles_before_help(p):.0f} 轮才要人")
    print("\n第二步 FIND：近期成功率 30% / 60% / 95%，ε = 0.1")
    sr = np.array([0.3, 0.6, 0.95])
    print("权重", find_weights(sr, 0.1), " 概率", find_probs(sr, np.ones(3), 0.1).round(3))
    print("第一个任务在当前场景做不了：", find_probs(sr, np.array([0, 1, 1]), 0.1).round(3))
    print("\n第三步 FIND 的代表性一次运行：456 局、6 小时、30 次人工复原")
    print("每小时局数", round(456 / 6, 1), "；每 100 局人工复原", round(30 / 456 * 100, 1), "次")
    print("\n第四步 PLD 残差：基础动作 [0.30, 0.10]，残差 [0.5, -1.0]，scale 0.1")
    print(residual_action(np.array([0.30, 0.10]), np.array([0.5, -1.0]), 0.1))


if __name__ == "__main__":
    main()
