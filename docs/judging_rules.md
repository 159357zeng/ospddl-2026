# 评测规则说明

官方评测分为两步：

1. 调用参赛程序，要求其生成 `plan.json`。
2. 使用官方 checker 校验 `plan.json` 并计算分数。

## 单 case 评测流程

```text
输入 scenario.json + case.json
        |
调用 run.sh
        |
生成 plan.json
        |
checker 校验动作序列
        |
输出 report.json
```

如果参赛程序超时、崩溃或没有生成 `plan.json`，该 case 记为失败。

## 硬约束

以下情况会导致计划非法：

- 任务未全部完成。
- 动作格式非法。
- 使用不存在的机器人、节点、边或任务。
- 同一机器人动作时间重叠。
- 机器人移动起点与当前位置不一致。
- 机器人发生同一节点碰撞。
- 机器人发生同边或对向边冲突。
- 多个机器人同时占用同一共享资源。
- 任务技能不匹配。
- 扫描或配送任务的前置状态未满足。
- 配送任务未按 `pickup` 到 `drop` 的顺序完成。

## 分数构成

通过硬约束后，评测器根据以下指标计算综合分：

- 安全与完成率。
- makespan。
- 等待时间。
- 动作数量。
- 异构协同任务完成情况。

默认权重见 `configs/scoring.yaml`。当前原型权重为：

```text
安全与完成率：50%
效率：30%
协同质量：10%
动作简洁性：10%
```

## 综合评价

本仓库公开全部测试用例，因此自动评测分数不应是唯一评价依据。建议比赛最终评价同时考虑：

- 自动评测得分。
- 方案设计文档质量。
- 算法创新性和合理性。
- 死锁避免与临界资源调度设计。
- 异构协同处理能力。
- 工程实现质量和可复现性。

## 报告格式

评测报告为 JSON，常用字段包括：

- `valid`：计划是否合法。
- `score`：综合得分。
- `completed_tasks`：完成任务数。
- `total_tasks`：总任务数。
- `errors`：错误列表。
- `metrics.makespan`：完工时间。
- `metrics.wait_time`：等待时间。
- `metrics.action_count`：动作数量。

批量评测报告会额外包含：

- `total`：评测 case 总数。
- `valid`：合法通过 case 数。
- `average_score`：平均分。
- `invalid`：非法或失败 case 数。
- `timeout_seconds`：单 case 超时设置。
- `max_plan_bytes`：plan 文件大小限制。
- `elapsed_seconds`：整套评测耗时。
- `results`：逐 case 结果。

逐 case 结果还会包含：

- `runtime_seconds`：参赛程序在该 case 上的运行时间。
- `plan_bytes`：输出 plan 文件大小。
- `solver_command`：评测器实际调用的命令。
- `solver_stdout_log` / `solver_stderr_log`：如果设置了 `--log-dir`，这里会记录日志路径。
