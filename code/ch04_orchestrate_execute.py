"""第 4 章 · 编排 + 执行：快慢两层的调用次数、成功率拆账、共享记忆下的多机调度。

讲义：self-improving-robots/notes/lessons/04-orchestrate-execute.md；运行：uv run python ch04_orchestrate_execute.py
频率、时长、成功率都是编的。
"""

import numpy as np


def calls_per_subtask(subtask_s: float, brain_period_s: float, vla_hz: float) -> tuple[int, int]:
    """一个子任务 subtask_s 秒内：大脑每 brain_period_s 秒想一次，VLA 每秒出 vla_hz 次动作。"""
    return int(subtask_s // brain_period_s), int(subtask_s * vla_hz)


def chain_success(p_plan: float, p_exec: list[float]) -> float:
    """整件事成功 = 计划对 × 每个子任务都执行成功。"""
    return p_plan * float(np.prod(p_exec))


def greedy_schedule(durations: list[float], n_robots: int) -> tuple[float, list[list[int]]]:
    """共享记忆：谁空下来谁领下一个没人做的子任务。返回总完工时间和每台机器人做了哪些。"""
    free = [0.0] * n_robots
    jobs: list[list[int]] = [[] for _ in range(n_robots)]
    for i, d in enumerate(durations):
        r = int(np.argmin(free))
        free[r] += d
        jobs[r].append(i)
    return max(free), jobs


def no_memory_makespan(durations: list[float], n_robots: int, duplicated: list[int]) -> float:
    """没有共享记忆：两台都以为 duplicated 里的子任务没人做，各做一遍，其余仍贪心分。"""
    extra = list(durations) + [durations[i] for i in duplicated]
    return greedy_schedule(extra, n_robots)[0]


def main() -> None:
    print("\n第一步 快慢两层：一个 12 秒的子任务")
    print("大脑想几次, VLA 出几次动作 =", calls_per_subtask(12, 3, 10))
    print("\n第三步 成功率拆账：计划 0.9，4 个子任务各 0.8")
    base = chain_success(0.9, [0.8] * 4)
    print("整体", round(base, 3))
    print("计划提到 1.0：", round(chain_success(1.0, [0.8] * 4), 3), "；执行提到 0.9：", round(chain_success(0.9, [0.9] * 4), 3))
    print("\n第四步 两台机器人、5 个子任务（秒）")
    dur = [4, 3, 3, 2, 2]
    t, jobs = greedy_schedule(dur, 2)
    print("共享记忆：完工", t, "秒，分工", jobs)
    print("没有共享记忆、子任务 0 被做两遍：完工", no_memory_makespan(dur, 2, [0]), "秒")


if __name__ == "__main__":
    main()
