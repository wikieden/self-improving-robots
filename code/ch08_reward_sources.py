"""第 8 章 · 奖励从哪来：steps-to-go 变奖励和成功检测器、蒙特卡洛回报、RECAP 的优势指示。

讲义：self-improving-robots/notes/lessons/08-reward-sources.md；运行：uv run python ch08_reward_sources.py
steps-to-go 序列、价值都是编的；公式来自 Self-Improving EFM 式 (2) 和 Algorithm 1。
"""

import numpy as np

D = np.array([10, 8, 8, 5, 6, 2, 0], dtype=float)  # 每个时刻模型估计的"还要几步"


def rewards_from_steps_to_go(d: np.ndarray) -> np.ndarray:
    """r_t = d(o_t) − d(o_{t+1})：这一步让"剩余步数"少了多少。"""
    return d[:-1] - d[1:]


def mc_returns(r: np.ndarray, gamma: float) -> np.ndarray:
    """R_t = Σ_{i≥t} γ^{i−t} r_i，从后往前累加。"""
    out, acc = np.zeros_like(r), 0.0
    for t in range(len(r) - 1, -1, -1):
        acc = r[t] + gamma * acc
        out[t] = acc
    return out


def success_detect(d: np.ndarray, threshold: float) -> int:
    """成功检测：第一次 d ≤ threshold 的时刻；没到返回 −1。"""
    hit = np.nonzero(d <= threshold)[0]
    return int(hit[0]) if len(hit) else -1


def recap_indicator(returns: np.ndarray, values: np.ndarray, eps: float) -> np.ndarray:
    """RECAP：优势 A = R − V，大于 eps 记 1（"这段比平常好"），训练时把它当条件喂给策略。"""
    return (returns - values > eps).astype(int)


def main() -> None:
    print("\n第一步 steps-to-go → 奖励")
    r = rewards_from_steps_to_go(D)
    print("d =", D, "\nr =", r, " 总和", r.sum(), "= d_0 − d_T =", D[0] - D[-1])
    print("阈值 1 的成功检测：第", success_detect(D, 1), "个时刻")
    print("\n第二步 回报：γ = 1 和 γ = 0.9")
    print("γ=1  ", mc_returns(r, 1.0))
    print("γ=0.9", mc_returns(r, 0.9).round(3))
    print("\n第三步 RECAP 优势指示（4 段数据，ε = 0）")
    rets, vals = np.array([0.9, 0.4, 0.7, 0.2]), np.array([0.6, 0.6, 0.6, 0.3])
    print("A =", (rets - vals).round(2), " 指示 =", recap_indicator(rets, vals, 0.0))


if __name__ == "__main__":
    main()
