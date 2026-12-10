"""第 12 章 · 世界模型自己变好：逆向比前向好验证、EVO-WAM 的两道筛子、R²-WAM 的拒绝门槛。

讲义：self-improving-robots/notes/lessons/12-self-improving-wm.md；运行：uv run python ch12_self_improving_wm.py
维度、概率都是编的；26.9% → 68.0% 来自 EVO-WAM 摘要。
"""

import numpy as np


def cycle_consistent(a_given: np.ndarray, a_inferred: np.ndarray, tol: float) -> bool:
    """循环一致：前向模型用动作 a 预测出下一状态，逆模型从（状态, 下一状态）反推动作，两者差在 tol 以内才信。"""
    return bool(np.max(np.abs(a_given - a_inferred)) <= tol)


def two_filter_keep(p_task_done: float, p_consistent: float) -> float:
    """EVO-WAM：自己生成的 rollout 要同时过"VLM 认为任务做完了"和"逆动力学认为视频和动作对得上"。"""
    return p_task_done * p_consistent


def r2_reject(sample_progress: np.ndarray, demo_progress: float, margin: float) -> np.ndarray:
    """R²-WAM 拒绝阶段：预测进度比示范低出 margin 以上的动作样本，拿来做负向微调。返回 1 = 拒绝。"""
    return (sample_progress < demo_progress - margin).astype(int)


def main() -> None:
    print("\n第一步 状态 100 维，和动作有关的只有 5 维")
    print("前向要预测 100 个数，逆向只要看 5 维 → 比例", 5 / 100)
    print("循环一致：给的 [0.2, -0.1]，反推 [0.25, -0.05]，容差 0.1 →", cycle_consistent(np.array([0.2, -0.1]), np.array([0.25, -0.05]), 0.1))
    print("\n第二步 EVO-WAM：40% 的 rollout 被判做完，其中 60% 动作对得上")
    print("留下比例", two_filter_keep(0.4, 0.6))
    print("论文：Cosmos3 在 7 个新任务上 26.9% → 68.0%，倍数", round(68.0 / 26.9, 2))
    print("\n第三步 R²-WAM：示范进度 0.8，margin 0.1，4 个样本进度 [0.85, 0.72, 0.65, 0.5]")
    print("拒绝", r2_reject(np.array([0.85, 0.72, 0.65, 0.5]), 0.8, 0.1))


if __name__ == "__main__":
    main()
