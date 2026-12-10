"""第 3 章 · 让大模型当规划器：SayCan 的"有用 × 能做"、Inner Monologue 的闭环重试、Code as Policies 的程序长度。

讲义：self-improving-robots/notes/lessons/03-llm-planner.md；运行：uv run python ch03_llm_planner.py
技能、概率都是编的。
"""

import numpy as np

SKILLS = ["找海绵", "拿起可乐罐", "去厨房", "打开抽屉"]
P_LLM = np.array([0.50, 0.30, 0.15, 0.05])  # 语言模型觉得"这一步有用"的概率
AFFORD = np.array([0.20, 0.90, 0.95, 0.60])  # 价值函数觉得"现在做得成"的概率


def saycan_scores(p_llm: np.ndarray, afford: np.ndarray) -> np.ndarray:
    """SayCan：每个技能的分 = p_LLM × affordance，选最大的。"""
    return p_llm * afford


def open_loop_success(p_step: float, n_steps: int) -> float:
    """开环：每步成功 p，全部做完一次过的概率 p^n。"""
    return p_step**n_steps


def closed_loop_success(p_step: float, n_steps: int, tries: int) -> float:
    """闭环（成功检测准确）：每步最多试 tries 次，单步成功 1 - (1-p)^tries，再连乘 n 步。"""
    return (1 - (1 - p_step) ** tries) ** n_steps


def program_vs_list(n_blocks: int) -> tuple[int, int]:
    """把 n 块积木按颜色叠起来：逐条列动作要 2n 行（拿 + 放），写成循环的程序固定 4 行。"""
    return 2 * n_blocks, 4


def main() -> None:
    print("\n第一步 SayCan：有用 × 能做")
    s = saycan_scores(P_LLM, AFFORD)
    for k, p, a, v in zip(SKILLS, P_LLM, AFFORD, s):
        print(f"  {k}: {p:.2f} × {a:.2f} = {v:.3f}")
    print("只看语言模型选：", SKILLS[int(P_LLM.argmax())], "；乘上 affordance 选：", SKILLS[int(s.argmax())])
    print("\n第二步 开环 vs 闭环（3 步任务，每步 0.7）")
    print("开环", round(open_loop_success(0.7, 3), 3), "；每步最多 3 次", round(closed_loop_success(0.7, 3, 3), 3))
    print("\n第三步 程序 vs 动作清单（10 块积木）")
    print("清单行数, 程序行数 =", program_vs_list(10))


if __name__ == "__main__":
    main()
