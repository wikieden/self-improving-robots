"""第 14 章 · 总复盘：一个家务机器人自改进系统的预算。

讲义：self-improving-robots/notes/lessons/14-wrap-up.md；运行：uv run python ch14_wrap_up.py
每小时 76 局、每 100 局 6.6 次人工来自第 9 章 FIND 的代表性运行；其他是编的设计参数。
"""


def daily_budget(hours: float, eps_per_hour: float, help_per_100: float) -> tuple[float, float]:
    """一天真机自练能跑多少局、要人来几次。"""
    eps = hours * eps_per_hour
    return eps, eps * help_per_100 / 100


def imagined_multiplier(real_eps: float, imagined_ratio: float) -> float:
    """想象数据占总数据 imagined_ratio 时，总训练局数 = 真机局数 / (1 − ratio)。"""
    return real_eps / (1 - imagined_ratio)


def rounds_needed(p0: float, target: float, a: float) -> int:
    """固定改进器（第 1 章）每轮补剩余差距的 a，从 p0 到 target 要几轮。"""
    p, k = p0, 0
    while p < target:
        p += a * (1 - p)
        k += 1
    return k


def main() -> None:
    print("\n第三步 一天 8 小时真机自练")
    eps, helps = daily_budget(8, 76, 6.6)
    print("局数", eps, "；人工复原", round(helps, 1), "次")
    print("想象数据占 75% 时总训练局数", imagined_multiplier(eps, 0.75))
    print("\n第三步 从 55% 练到 90%，每轮补剩余差距的 20%")
    print("要", rounds_needed(0.55, 0.9, 0.2), "轮")


if __name__ == "__main__":
    main()
