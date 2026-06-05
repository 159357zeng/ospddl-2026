# 提交与运行说明

本文档说明正式比赛中参赛队伍需要提交什么，以及官方评测系统如何调用参赛程序。

## 推荐提交结构

建议参赛队伍提交一个目录，至少包含：

```text
run.sh
solver 源码或可执行文件
requirements.txt / environment.yml / build.sh  # 如需要
README.md                                      # 可选，说明本队伍方案
design_report.md                              # 推荐，说明算法设计和实验分析
```

其中 `run.sh` 是统一入口。官方评测器会通过该入口调用参赛程序。

## run.sh 调用协议

评测系统会按如下方式调用：

```bash
bash run.sh scenario.json case.json plan.json
```

三个参数含义：

- 第 1 个参数：环境地图文件路径。
- 第 2 个参数：测试用例文件路径。
- 第 3 个参数：参赛程序需要写出的计划文件路径。

参赛程序必须在指定路径生成合法 JSON 格式的 `plan.json`。

## 本地运行

仓库中提供了 baseline 样例入口：

```bash
bash submissions/baseline_sample/run.sh \
  scenarios/basic/map_001.json \
  cases/basic/case_001.json \
  tmp_plans/basic_case_001.plan.json
```

生成计划后，可以用官方 checker 评测：

```bash
python -m checker evaluate \
  --scenario scenarios/basic/map_001.json \
  --case cases/basic/case_001.json \
  --plan tmp_plans/basic_case_001.plan.json \
  --config configs/scoring.yaml
```

也可以使用正式评测脚本批量评测：

```bash
python judge/judge_suite.py \
  --solver submissions/baseline_sample/run.sh \
  --scenarios scenarios \
  --cases cases \
  --work-dir tmp_plans/public_baseline \
  --report reports/public_baseline_report.json
```

## 运行限制建议

正式比赛部署时建议设置：

- 单个 case 的求解超时。
- 总评测超时。
- 最大输出文件大小。

当前原型中的 `judge/judge_suite.py` 已支持单 case 超时参数，可作为正式评测脚本的基础。

## 官方批量评测参数

`judge/judge_suite.py` 支持以下正式评测相关参数：

- `--timeout`：单个 case 的求解超时，默认 30 秒。
- `--max-plan-bytes`：单个 `plan.json` 最大字节数，默认 1 MB。
- `--log-dir`：保存每个 case 的 stdout/stderr 日志。
- `--work-dir`：保存参赛程序生成的 plan。
- `--report`：保存 JSON 评测报告。

示例：

```bash
python judge/judge_suite.py \
  --solver submissions/baseline_sample/run.sh \
  --scenarios scenarios \
  --cases cases \
  --work-dir tmp_plans/public_baseline \
  --report reports/public_baseline_report.json \
  --timeout 30 \
  --max-plan-bytes 1000000 \
  --log-dir reports/public_logs
```

## 失败情况

以下情况会被判为该 case 失败：

- `run.sh` 不存在或不可执行。
- 参赛程序超时。
- 参赛程序非零退出。
- 未生成 `plan.json`。
- `plan.json` 不是合法 JSON。
- `plan.json` 不满足官方动作格式。
- 计划违反碰撞、资源、技能、前置状态或任务完成约束。

## 设计说明建议

由于所有测试用例公开，建议参赛队伍同时提交设计说明，例如 `design_report.md`。可以包括：

- 问题建模方式。
- 是否使用 PDDL，以及如何转换 domain/problem。
- 路径规划、任务分配和并发调度策略。
- 临界区互斥与死锁避免机制。
- 异构机器人协同和状态依赖处理。
- 与官方 baseline 的实验对比。
- 已知不足和可扩展方向。
