# 面向集群机器人操作系统的并发调度与死锁避免规划挑战

本仓库是 2026 年操作系统设计赛“功能挑战”赛道赛题说明和资料。赛题面向集群机器人操作系统中的多机器人并发调度、临界区互斥、死锁避免和异构协同规划问题。

仓库中的 21 个测试用例全部公开，参赛队伍可以完整查看、运行和调试。比赛评价不仅参考评测器分数，也会结合参赛队伍的方案设计、算法说明、系统实现和实验分析。

## 仓库内容

- `scenarios/`：环境地图 JSON，只包含节点、边、通行时间、临界区资源和状态依赖。
- `cases/`：测试用例 JSON，共 21 个，包含机器人、技能、初始状态和任务。
- `checker/`：官方状态机评测器，校验 `plan.json` 并计算分数。
- `judge/`：批量评测脚本，支持调用选手程序、超时、输出大小限制和日志保存。
- `baseline/`：官方保守 baseline，用于证明所有 case 可解。
- `submissions/baseline_sample/`：选手提交入口样例。
- `configs/`：评分配置。
- `docs/`：题面、接口、动作格式、评分规则、案例目录和参赛说明。
- `tests/`：自动化测试和故意错误计划。
- `reference_plans/`：少量可行参考 plan，用于理解格式，不是标准答案。
- `scripts/`：批量生成 baseline、批量评测、参考 plan 验证等维护脚本。

运行后生成的 `outputs/`、`reports/`、`tmp_plans/`、`dist/` 和缓存目录已写入 `.gitignore`，通常不需要提交到参赛代码仓库。

## 题目接口

官方评测接口固定为：

```text
输入：scenario.json + case.json
选手程序：自由选择 PDDL、搜索、优化、规则系统或其他算法
输出：plan.json
评测：checker 读取 plan.json，校验并打分
```

PDDL 是可选方法，不是强制提交格式。选手最终只需要输出符合规范的 `plan.json`。

## 环境准备

创建一个环境，推荐 Python 3.10 或 3.11。

```bash
conda create -n ospddl python=3.10
```

激活环境

```bash
conda activate ospddl
```
安装相关依赖

```bash
pip install -r requirements.txt
```

如果在国内网络环境下安装较慢，可以使用清华 PyPI 镜像：

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
```

## 快速运行

生成官方 baseline 计划：

```bash
python scripts/generate_baselines.py \
  --suite scenarios \
  --cases cases \
  --out outputs
```

评测全部 21 个测试用例：

```bash
python scripts/run_suite.py \
  --suite scenarios \
  --cases cases \
  --plans outputs \
  --report reports/baseline_report.json
```

当前 baseline 预期结果：

```text
21 个 case 全部合法通过
baseline 平均分约 0.653
```

baseline 是保守串行策略，只用于证明可解，不代表优秀方案。

## 单个计划评测

```bash
python -m checker evaluate \
  --scenario scenarios/basic/map_001.json \
  --case cases/basic/case_001.json \
  --plan outputs/basic/case_001.plan.json \
  --config configs/scoring.yaml
```

输出包含：

- `valid`：是否合法。
- `score`：综合得分。
- `completed_tasks` / `total_tasks`：完成任务数量。
- `metrics.makespan`：完工时间。
- `metrics.wait_time`：等待时间。
- `errors`：错误列表。

## 模拟正式提交

正式比赛建议要求选手提交一个统一入口：

```text
run.sh scenario.json case.json plan.json
```

仓库中提供了 baseline 提交样例：

```bash
bash submissions/baseline_sample/run.sh \
  scenarios/basic/map_001.json \
  cases/basic/case_001.json \
  tmp_plans/basic_case_001.plan.json
```

批量调用选手入口并评测全部 case：

```bash
python judge/judge_suite.py \
  --solver submissions/baseline_sample/run.sh \
  --scenarios scenarios \
  --cases cases \
  --work-dir tmp_plans/baseline_submit \
  --report reports/judge_baseline_report.json \
  --timeout 30 \
  --max-plan-bytes 1000000 \
  --log-dir reports/logs
```

选手使用自己的程序时，只需要替换 `--solver`。

## 文档索引

- `docs/contest_statement.md`：正式题面。
- `docs/submission_guide.md`：提交与运行说明。
- `docs/input_output_spec.md`：输入输出 JSON 格式规范。
- `docs/action_format.md`：`plan.json` 动作格式。
- `docs/glossary.md`：术语与技能说明。
- `docs/judging_rules.md`：评测和评分规则。
- `docs/scenarios.md`：三类场景说明。
- `docs/case_catalog.md`：21 个测试用例逐项说明。
- `docs/scoring.md`：评分细节和当前难度校准。
- `docs/faq.md`：常见问题。
- `docs/self_checklist.md`：选手本地自检清单。

## 参赛评价建议

本题不建议只看自动评测分数。推荐综合评价：

- 自动评测结果：计划合法性、完成率、makespan、等待时间、动作数量。
- 方案设计：建模方式、调度策略、死锁避免机制、异构协同处理。
- 工程实现：程序结构、可复现性、运行稳定性、异常处理。
- 实验分析：不同场景下的表现、与 baseline 对比、失败案例分析。

所有测试用例已经公开，因此高质量的设计说明和泛化思路同样重要。

## 参赛代码整理建议

参赛队伍可以在本仓库基础上新增自己的求解器目录，也可以单独维护参赛代码仓库。正式提交时请确保包含统一入口 `run.sh`、必要的源码或可执行文件、依赖说明，以及推荐的 `design_report.md`。

运行评测产生的 `outputs/`、`reports/`、`tmp_plans/`、`dist/`、`__pycache__/`、`.pytest_cache/` 通常只用于本地调试，不建议作为参赛核心代码提交。
