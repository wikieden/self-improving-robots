# 从工具到自我进化

**在线阅读：<https://wikieden.github.io/self-improving-robots/>** · [讲义目录](https://wikieden.github.io/self-improving-robots/lessons/index.html) · [全部动画](https://wikieden.github.io/self-improving-robots/animations/index.html) · [复习卡片](https://wikieden.github.io/self-improving-robots/review.html) · [全部讲义书](https://wikieden.github.io/ai-books/)

> 英文名 From Tools to Self-Improvement: Agentic VLA, WAM and Recursive Self-Improvement
> 14 章 · 14 个动画（GIF + 可交互页面） · 14 张静态图· 28 张复习卡片 · 覆盖 39 篇论文（2022 SayCan → 2026-10 AW-0）的主线

## 这本书讲什么

机器人模型已经能"看一眼、听一句、出动作"（VLA = Vision-Language-Action，视觉 / 语言 / 动作），也能在动手前"想象"接下来会发生什么（WAM = World Action Model，世界 / 动作 / 模型）。这本书问下一个问题：**机器人能不能自己变强？**

先讲清楚什么叫递归自改进（RSI = Recursive Self-Improvement，递归 / 自我 / 改进）和最小的"生成 → 筛选 → 训练"闭环；再看大模型怎么当规划器、怎么和 VLA 分工、规划器本身怎么训练，WAM 和 Agentic WAM 怎么把计划、想象和动作放进一个模型；然后把闭环里每一环拆开：奖励从哪来、谁来复原场景、练什么、技能库怎么自己长大、怎么在想象里练、世界模型怎么自己改进；最后讲风险和"怎样才算证明了递归增益"，并用一张图把全书串起来。

- **适合谁**：读过本仓库 [VLA 讲义](https://wikieden.github.io/vla-from-scratch/lessons/index.html) 前几章，知道策略、动作块、flow matching 是什么；RL 只要知道"奖励、优势"这两个词，细节链接到 [强化学习讲义](https://wikieden.github.io/rl-from-scratch/lessons/index.html)。用到的数学在那一章现场补。
- **读完能做什么**：拿到一篇"self-improving / self-evolving robot"论文，能判断它在四个层级的哪一层、被改进的是什么、打分从哪来、证据够不够；能给一个家务机器人设计自改进系统并算预算；可以接着做 agentic-vla-wam-rsi 学习计划 的里程碑 AR-M1–M7。
- **怎么读**：按章顺序读。每章先看讲解和动画，再自己做练习，最后用复习卡片隔几天考自己。

## 讲解的特点

- **一次一小步**：每个概念按"白话类比 → 公式（每个符号说清楚怎么读）→ 小数字亲手算一遍"讲。
- **每章一个动画**：14 个可交互页面，有滑块的可以改参数看变化；讲义里嵌 GIF。
- **关键步骤配静态图**：14 张图嵌在讲解里（图 N-1），数字取自 `solutions/chapter-code/`：改进器的递归增益、筛选器的三种走向、SayCan、成功率拆账、事件触发、留一法优势、块因果 mask、steps-to-go 奖励、FIND 挑练习、技能库循环、想象时域、EVO-WAM 两道筛子、代理分数的诅咒、一圈自改进。
- **对照原文**：讲到论文的地方标本地文本行号（如 `papers/find-agentic-rl-2609.32069.txt` L272）。`papers/` 指 agentic-vla-wam-rsi/materials/text/papers/，本书不重复归档论文；RECAP 的文本在 `vla-deep-dive/materials/text/papers/`。
- **编的数和论文的数分开**：例子里编的数都写明"编的"；论文的数都给出处。
- **术语不设门槛**：缩写第一次出现就给英文全称并逐词解释，全书缩写见 [缩写与术语表](https://wikieden.github.io/self-improving-robots/lessons/appendix-glossary.html)。
- **每章都有代码对照**：solutions/chapter-code/ 里每章一个 NumPy 模块，配测试核对和讲义一致、配 notebook 一格一格跑；只算讲过的例子，不提前给练习答案。
- **每章收尾有口诀**：全部口诀汇总在本页末尾。

## 示例动画

| | | |
|---|---|---|
| ![](https://wikieden.github.io/self-improving-robots/animations/02-filter-loop.gif) | ![](https://wikieden.github.io/self-improving-robots/animations/07-aw0-mask.gif) | ![](https://wikieden.github.io/self-improving-robots/animations/09-find-sampling.gif) |
| **第 2 章 最小闭环**：筛选器准、带噪、有漏洞时的真实成功率 · [讲义](https://wikieden.github.io/self-improving-robots/lessons/02-filter-loop.html) · [▶ 交互](https://wikieden.github.io/self-improving-robots/animations/02-filter-loop.html) | **第 7 章 AW-0**：C → V → A 块因果 mask 和一起去噪 · [讲义](https://wikieden.github.io/self-improving-robots/lessons/07-agentic-wam.html) · [▶ 交互](https://wikieden.github.io/self-improving-robots/animations/07-aw0-mask.html) | **第 9 章 FIND**：哪里弱练哪里 · [讲义](https://wikieden.github.io/self-improving-robots/lessons/09-real-world-practice.html) · [▶ 交互](https://wikieden.github.io/self-improving-robots/animations/09-find-sampling.html) |
| ![](https://wikieden.github.io/self-improving-robots/animations/11-imagination-exploit.gif) | ![](https://wikieden.github.io/self-improving-robots/animations/12-evo-wam-filter.gif) | ![](https://wikieden.github.io/self-improving-robots/animations/13-goodhart.gif) |
| **第 11 章 钻想象的空子**：策略被假峰吸走，门控拉回来 · [讲义](https://wikieden.github.io/self-improving-robots/lessons/11-imagination-rl.html) · [▶ 交互](https://wikieden.github.io/self-improving-robots/animations/11-imagination-exploit.html) | **第 12 章 EVO-WAM**：自己生成、两道筛子、再训自己 · [讲义](https://wikieden.github.io/self-improving-robots/lessons/12-self-improving-wm.html) · [▶ 交互](https://wikieden.github.io/self-improving-robots/animations/12-evo-wam-filter.html) | **第 13 章 代理分数**：看着在涨，其实在跌 · [讲义](https://wikieden.github.io/self-improving-robots/lessons/13-risks-evidence.html) · [▶ 交互](https://wikieden.github.io/self-improving-robots/animations/13-goodhart.html) |

全部动画见 [animations/](https://wikieden.github.io/self-improving-robots/animations/index.html)。

## 目录

| 章 | 主题 | 一句话精要 | 动画 | 卡片 | 状态 |
|---|---|---|---|---|---|
| 1 | [什么是递归自改进](https://wikieden.github.io/self-improving-robots/lessons/01-rsi-levels.html) | 四个层级从高往低问；固定改进器的增益几何缩小 | [增益曲线](https://wikieden.github.io/self-improving-robots/animations/01-rsi-levels.gif) | SI01–SI02 | ✅ 讲解（练习待作答） |
| 2 | [最小自改进闭环](https://wikieden.github.io/self-improving-robots/lessons/02-filter-loop.html) | 新成功率 E[s²]/E[s]；带噪只拖慢，带偏就学歪 | [三种筛选器](https://wikieden.github.io/self-improving-robots/animations/02-filter-loop.gif) | SI03–SI04 | ✅ 讲解（练习待作答） |
| 3 | [让大模型当规划器](https://wikieden.github.io/self-improving-robots/lessons/03-llm-planner.html) | 有用 × 能做；闭环重试；程序可复用 | [SayCan](https://wikieden.github.io/self-improving-robots/animations/03-saycan.gif) | SI05–SI06 | ✅ 讲解（练习待作答） |
| 4 | [编排 + 执行](https://wikieden.github.io/self-improving-robots/lessons/04-orchestrate-execute.html) | 慢想快做；计划 × 执行连乘；共享记忆 | [多机调度](https://wikieden.github.io/self-improving-robots/animations/04-shared-memory.gif) | SI07–SI08 | ✅ 讲解（练习待作答） |
| 5 | [VLA 当工具，VLA 自己调工具](https://wikieden.github.io/self-improving-robots/lessons/05-vla-tools.html) | 事件触发；忠实度；工具缩小动作空间；推理有延迟 | [轮询 vs 事件](https://wikieden.github.io/self-improving-robots/animations/05-event-trigger.gif) | SI09–SI10 | ✅ 讲解（练习待作答） |
| 6 | [训练规划器本身](https://wikieden.github.io/self-improving-robots/lessons/06-train-planner.html) | 执行冻结只训规划；留一法优势；全同组无梯度 | [分组 RL](https://wikieden.github.io/self-improving-robots/animations/06-loo-groups.gif) | SI11–SI12 | ✅ 讲解（练习待作答） |
| 7 | [WAM 与 Agentic WAM](https://wikieden.github.io/self-improving-robots/lessons/07-agentic-wam.html) | C → V → A 块因果，三路一起去噪；代码不执行也有用 | [mask 与去噪](https://wikieden.github.io/self-improving-robots/animations/07-aw0-mask.gif) | SI13–SI14 | ✅ 讲解（练习待作答） |
| 8 | [奖励从哪来](https://wikieden.github.io/self-improving-robots/lessons/08-reward-sources.html) | steps-to-go 变奖励和检测器；RECAP 贴标签不扔数据 | [steps-to-go](https://wikieden.github.io/self-improving-robots/animations/08-steps-to-go.gif) | SI15–SI16 | ✅ 讲解（练习待作答） |
| 9 | [真机自练](https://wikieden.github.io/self-improving-robots/lessons/09-real-world-practice.html) | 自己复原；max(ε, 1 − p̂)；残差探路再蒸馏 | [FIND](https://wikieden.github.io/self-improving-robots/animations/09-find-sampling.gif) | SI17–SI18 | ✅ 讲解（练习待作答） |
| 10 | [技能库自己长大](https://wikieden.github.io/self-improving-robots/lessons/10-skill-library.html) | 先玩中等难度；诊断修复入库；增改合删 | [技能库](https://wikieden.github.io/self-improving-robots/animations/10-skill-library.gif) | SI19–SI20 | ✅ 讲解（练习待作答） |
| 11 | [在想象里练](https://wikieden.github.io/self-improving-robots/lessons/11-imagination-rl.html) | 想象优势；一起进化；可信度控时域；钻空子 | [钻空子](https://wikieden.github.io/self-improving-robots/animations/11-imagination-exploit.gif) | SI21–SI22 | ✅ 讲解（练习待作答） |
| 12 | [世界模型自己变好](https://wikieden.github.io/self-improving-robots/lessons/12-self-improving-wm.html) | 验证比预测容易；两道筛子；修复再拒绝；三接口 | [EVO-WAM](https://wikieden.github.io/self-improving-robots/animations/12-evo-wam-filter.gif) | SI23–SI24 | ✅ 讲解（练习待作答） |
| 13 | [风险与证据](https://wikieden.github.io/self-improving-robots/lessons/13-risks-evidence.html) | 四种坏法；挑最大值的诅咒；六条证据 | [代理 vs 真实](https://wikieden.github.io/self-improving-robots/animations/13-goodhart.gif) | SI25–SI26 | ✅ 讲解（练习待作答） |
| 14 | [总复盘](https://wikieden.github.io/self-improving-robots/lessons/14-wrap-up.html) | 八个零件；算账；家务机器人设计 | [全景](https://wikieden.github.io/self-improving-robots/animations/14-full-loop.gif) | SI27–SI28 | ✅ 讲解（练习待作答） |
| 附 | [缩写与术语表](https://wikieden.github.io/self-improving-robots/lessons/appendix-glossary.html) | | | | |

## 联系与合作

欢迎来信：<wikieden@gmail.com>。可以合作的方向：

- 讲义勘误与建议
- 课程 / 企业内训
- 内容合作与转载授权
- 赞助本系列持续更新

赞助请发邮件联系。

---

本仓库由私有学习仓库里的脚本 `tools/publish-transformer/build.py` 自动生成，内容摘自讲义目录，不要直接修改这里的文件。
