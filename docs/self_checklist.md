# 选手本地自检清单

本清单用于参赛队伍在本地检查环境、接口和输出格式是否正确。所有测试用例均已公开，建议在提交前完整跑通本清单。

## 提交前建议检查

- [ ] `cases/` 包含全部 21 个测试用例。
- [ ] `scenarios/` 包含全部 21 个地图。
- [ ] `docs/case_catalog.md` 已更新，能解释全部 case。
- [ ] `README.md` 明确说明 21 个测试用例全部公开。
- [ ] `judge/judge_suite.py` 能跑完全部 21 个 case。
- [ ] `scripts/run_suite.py` 能跑完全部 21 个 case。
- [ ] `python -m pytest -q` 全部通过。
- [ ] 自己的 `run.sh` 能按 `bash run.sh scenario.json case.json plan.json` 方式运行。
- [ ] 自己生成的 `plan.json` 能被 `checker` 正确读取。
- [ ] 本地调试产生的 `outputs/`、`reports/`、`tmp_plans/`、`dist/` 不混入最终提交材料，除非比赛另有要求。
- [ ] `__pycache__/`、`.pytest_cache/` 等缓存目录不混入最终提交材料。

## 推荐验收命令

```bash
python -m pytest -q

python scripts/generate_baselines.py \
  --suite scenarios \
  --cases cases \
  --out outputs

python scripts/run_suite.py \
  --suite scenarios \
  --cases cases \
  --plans outputs \
  --report reports/baseline_report.json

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

## 比赛评价建议

由于所有测试用例公开，最终评价不应只看自动评测分数。建议同时考察：

- 自动评测分数。
- 方案设计文档。
- 算法建模与调度策略。
- 死锁避免和临界区处理。
- 异构协同处理。
- 工程实现质量和可复现性。
- 与 baseline 的实验对比和分析。
