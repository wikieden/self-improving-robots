"""第 5 章 · VLA 当工具，VLA 自己调工具：轮询 vs 事件触发、调用不忠实的代价、工具缩小动作空间、推理链的延迟。

讲义：self-improving-robots/notes/lessons/05-vla-tools.md；运行：uv run python ch05_vla_tools.py
时长、概率都是编的。
"""


def polling_cost(task_s: float, poll_s: float) -> tuple[int, float]:
    """轮询：每 poll_s 秒问一次 VLM。返回调用次数和发现失败的平均延迟（间隔的一半）。"""
    return int(task_s // poll_s), poll_s / 2


def event_cost(n_events: int, report_delay_s: float) -> tuple[int, float]:
    """事件触发：VLA 工具自己报进度 / 失败，VLM 只在事件时被叫醒。"""
    return n_events, report_delay_s


def effective_success(p_plan: float, fidelity: float, p_exec: float) -> float:
    """计划对 × VLA 照着调用做（忠实）× 做成。不忠实时按失败算。"""
    return p_plan * fidelity * p_exec


def search_space_fraction(table_cm: float, region_cm: float) -> float:
    """工具（检测器 / affordance）给出目标区域后，要搜索的平面面积占整张桌子的比例。"""
    return (region_cm / table_cm) ** 2


def reasoning_latency(n_tokens: int, ms_per_token: float, action_ms: float) -> float:
    """先写推理链再出动作：一次决策的延迟（毫秒）。"""
    return n_tokens * ms_per_token + action_ms


def main() -> None:
    print("\n第一步 60 秒任务：每 1 秒轮询 vs 5 个事件")
    print("轮询（次数, 平均发现延迟 s）", polling_cost(60, 1.0))
    print("事件（次数, 延迟 s）", event_cost(5, 0.1))
    print("\n第二步 调用忠实度：计划 0.9、执行 0.8")
    for f in (0.6, 0.9):
        print(f"  忠实度 {f}: 整体 {effective_success(0.9, f, 0.8):.3f}")
    print("\n第三步 工具把搜索区域从 80 cm 见方缩到 8 cm 见方")
    print("比例", search_space_fraction(80, 8))
    print("\n第四步 推理链：200 个 token × 20 ms + 动作 50 ms")
    print("延迟 ms", reasoning_latency(200, 20, 50), "；不写推理链", reasoning_latency(0, 20, 50))


if __name__ == "__main__":
    main()
