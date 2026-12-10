"""第 13 章 · 风险与证据：按代理分数挑最大值的诅咒、证据清单打分。

讲义：self-improving-robots/notes/lessons/13-risks-evidence.md；运行：uv run python ch13_risks_evidence.py
候选分数是编的。
"""

import numpy as np

TRUE = np.array([0.5, 0.6, 0.7, 0.4, 0.3])  # 5 个候选的真实质量
PROXY = np.array([0.55, 0.62, 0.68, 0.45, 0.95])  # 代理分数：第 5 个钻了评测的漏洞


def pick_by(score: np.ndarray) -> int:
    """按某个分数挑最高的候选。"""
    return int(np.argmax(score))


def regret(true: np.ndarray, picked: int) -> float:
    """挑错的代价：真实最好的 − 挑中的真实质量。"""
    return float(true.max() - true[picked])


CHECKLIST = [
    "独立评测：打分的不是被训练的那套奖励 / 判官",
    "多轮曲线：不止一轮，看增益是不是一轮轮还在",
    "去掉自改进的对照：同样算力、同样交互次数",
    "留出任务：在没练过的任务上也涨",
    "多个随机种子：给方差",
    "看失败样例：检查有没有钻空子",
]


def evidence_score(answers: list[bool]) -> int:
    """证据清单：满足几条。"""
    return sum(answers)


def main() -> None:
    print("\n第二步 按代理分数挑 vs 按真实质量挑")
    p = pick_by(PROXY)
    print("代理分数挑中第", p + 1, "个，真实质量", TRUE[p], "；遗憾", round(regret(TRUE, p), 2))
    print("真实最好是第", pick_by(TRUE) + 1, "个，真实质量", TRUE.max())
    print("\n第三步 证据清单（六条）")
    for i, c in enumerate(CHECKLIST, 1):
        print(f"  {i}. {c}")
    print("示例论文满足 [是, 是, 是, 否, 否, 是] →", evidence_score([True, True, True, False, False, True]), "/ 6")


if __name__ == "__main__":
    main()
