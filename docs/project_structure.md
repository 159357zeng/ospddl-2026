# 项目结构与参赛资料说明

本文档说明仓库中每个目录的作用。参赛队伍可以通过这些目录了解题目输入、输出、评分器、样例程序和全部公开测试用例。

## 评测边界

```text
官方输入：scenario.json + case.json
选手程序：自由选择 PDDL、搜索、启发式、优化器或其他算法
选手输出：plan.json
官方评测：checker 读取 plan.json，校验并打分
```

PDDL 是可选方法，不是官方强制提交格式。

## 顶层目录

- `baseline/`：官方保守 baseline，用于证明全部 case 可解。
- `cases/`：全部公开测试用例，共 21 个。
- `checker/`：官方评测器核心代码。
- `configs/`：评分配置。
- `docs/`：题面、接口、评分、案例和发布文档。
- `judge/`：正式批量评测脚本。
- `reference_plans/`：少量可行参考 plan，不是标准答案。
- `scenarios/`：全部公开环境地图，共 21 个。
- `scripts/`：维护脚本，包括生成 baseline、批量评测、参考 plan 验证。
- `submissions/`：提交样例目录。
- `tests/`：pytest 测试和错误 plan 示例。

## 本地运行生成目录

以下目录通常由本地调试或评测命令生成，不属于题目核心资料，也不建议作为参赛核心代码提交：

- `outputs/`：生成的 baseline 或选手 plan。
- `reports/`：评测报告和日志。
- `tmp_plans/`：临时 plan。
- `dist/`：临时发布目录。
- `__pycache__/`、`.pytest_cache/`：Python 缓存。

## 常用命令

生成 baseline：

```bash
python scripts/generate_baselines.py --suite scenarios --cases cases --out outputs
```

评测全部 case：

```bash
python scripts/run_suite.py \
  --suite scenarios \
  --cases cases \
  --plans outputs \
  --report reports/baseline_report.json
```

模拟正式提交：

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

运行测试：

```bash
python -m pytest -q
```

## 参赛使用建议

选手阅读本仓库时，建议先看 `README.md` 和 `docs/contest_statement.md` 理解题意，再看 `docs/input_output_spec.md`、`docs/action_format.md` 和 `docs/submission_guide.md` 实现自己的求解器。完成后可以使用 `judge/judge_suite.py` 在全部公开 case 上做本地自测。
