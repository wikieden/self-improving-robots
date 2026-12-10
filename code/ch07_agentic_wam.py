"""第 7 章 · WAM 与 Agentic WAM：监督信号的量、C → V → A 的块因果 mask、代码 token 逐步揭开、flow matching 插值。

讲义：self-improving-robots/notes/lessons/07-agentic-wam.md；运行：uv run python ch07_agentic_wam.py
尺寸都是编的小数字；消融数字来自 AW-0 论文真机表。
"""

import numpy as np


def supervision_numbers(chunk: int, dof: int, frames: int, h: int, w: int, c: int) -> tuple[int, int]:
    """一个样本里要预测多少个数：动作块 chunk×dof，视频潜变量 frames×h×w×c。"""
    return chunk * dof, frames * h * w * c


def block_causal_mask(sizes: list[int]) -> np.ndarray:
    """块因果 mask：块内互相看，后面的块能看前面的块，前面的看不到后面的。1 = 能看。"""
    n = sum(sizes)
    m = np.zeros((n, n), dtype=int)
    start = np.cumsum([0] + sizes)
    for bi in range(len(sizes)):
        rows = slice(start[bi], start[bi + 1])
        m[rows, : start[bi + 1]] = 1
    return m


def unmask_schedule(n_tokens: int, steps: int) -> list[int]:
    """masked 离散扩散：每一步揭开多少个代码 token（平均分）。"""
    base, extra = divmod(n_tokens, steps)
    return [base + (1 if i < extra else 0) for i in range(steps)]


def flow_point(x0: np.ndarray, x1: np.ndarray, t: float) -> np.ndarray:
    """flow matching 的直线插值：x_t = (1−t)·噪声 + t·数据（AW-0 的 V、A 两个专家都用）。"""
    return (1 - t) * x0 + t * x1


ABLATION = {"C → V → A（完整）": 71.1, "V → C → A（换顺序）": 48.3, "不要代码": 32.9, "代码换成自然语言子目标": 63.6, "代码改成自回归生成": 54.5}


def main() -> None:
    print("\n第一步 监督信号：动作块 16×7 vs 视频潜变量 4×16×16×16")
    a, v = supervision_numbers(16, 7, 4, 16, 16, 16)
    print("动作", a, "个数；视频", v, "个数；倍数", v // a)
    print("\n第二步 C=2、V=3、A=2 个 token 的块因果 mask（行看列）")
    print(block_causal_mask([2, 3, 2]))
    print("\n第三步 8 个代码 token 分 4 步揭开")
    print(unmask_schedule(8, 4))
    print("flow matching：噪声 [1, -1] → 数据 [0.2, 0.6]，t = 0.5 时", flow_point(np.array([1.0, -1.0]), np.array([0.2, 0.6]), 0.5))
    print("\n第四步 AW-0 真机消融（平均成功率 %）")
    for k, v in ABLATION.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
