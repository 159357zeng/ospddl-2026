# 测试用例与地图目录

本文档根据 `scenarios/` 和 `cases/` 下的 JSON 文件生成，用于说明当前 21 个测试用例的地图结构、机器人技能、初始状态和任务设置。

阅读时请注意：`scenarios/<tier>/map_*.json` 只描述环境地图，`cases/<tier>/case_*.json` 描述具体测试用例。一个 case 通过 `scenario` 字段引用对应 map。


## basic：基础并发调度

本组用例主要考察多机器人任务分配、路径选择和 makespan 优化。地图中临界区较少，重点在于能否把不同技能机器人合理分配到不同任务，并减少串行等待。

### basic_case_001（map_001）

- 地图文件：`scenarios/basic/map_001.json`
- 用例文件：`cases/basic/case_001.json`
- 规模：21 个节点，19 条地图边，0 个显式资源
- 任务：7 个，其中配送任务 7 个，扫描任务 0 个
- 评分参考：par_makespan=7，ideal_action_count=14
- 初始状态：无

机器人与技能：

- `bot_a`: 初始位置=`depot_a`，技能=[carry, bulk, fragile, sterile, priority]
- `bot_b`: 初始位置=`depot_b`，技能=[carry, cold, bulk, oversize]

地图边：

- depot_a <-> shelf_a，耗时=1
- shelf_a <-> drop_a，耗时=1
- depot_b <-> shelf_b，耗时=1
- shelf_b <-> drop_b，耗时=1
- depot_a <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- depot_b <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- depot_a <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- depot_b <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- depot_a <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `deliver_a`: 配送 `pkg_a`，shelf_a -> drop_a，要求技能=`bulk`，前置状态=[无]
- `deliver_b`: 配送 `pkg_b`，shelf_b -> drop_b，要求技能=`cold`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

### basic_case_002（map_002）

- 地图文件：`scenarios/basic/map_002.json`
- 用例文件：`cases/basic/case_002.json`
- 规模：23 个节点，22 条地图边，0 个显式资源
- 任务：8 个，其中配送任务 8 个，扫描任务 0 个
- 评分参考：par_makespan=8，ideal_action_count=16
- 初始状态：无

机器人与技能：

- `bot_hub`: 初始位置=`hub`，技能=[carry, cold, precision, fragile, bulk, oversize]
- `bot_aux`: 初始位置=`parking`，技能=[carry, fragile, sterile, priority]

地图边：

- hub <-> a1，耗时=1
- a1 <-> a2，耗时=1
- hub <-> b1，耗时=1
- b1 <-> b2，耗时=1
- hub <-> c1，耗时=1
- c1 <-> c2，耗时=1
- parking <-> hub，耗时=1
- parking <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- hub <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- parking <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- hub <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- parking <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `deliver_a`: 配送 `pkg_a`，a1 -> a2，要求技能=`cold`，前置状态=[无]
- `deliver_b`: 配送 `pkg_b`，b1 -> b2，要求技能=`precision`，前置状态=[无]
- `deliver_c`: 配送 `pkg_c`，c1 -> c2，要求技能=`fragile`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

### basic_case_003（map_003）

- 地图文件：`scenarios/basic/map_003.json`
- 用例文件：`cases/basic/case_003.json`
- 规模：27 个节点，26 条地图边，0 个显式资源
- 任务：9 个，其中配送任务 9 个，扫描任务 0 个
- 评分参考：par_makespan=9，ideal_action_count=18
- 初始状态：无

机器人与技能：

- `bot_1`: 初始位置=`base_1`，技能=[carry, precision, fragile, bulk, cold, priority]
- `bot_2`: 初始位置=`base_2`，技能=[carry, fragile, sterile]
- `bot_3`: 初始位置=`base_3`，技能=[carry, bulk, oversize]

地图边：

- hub <-> p1，耗时=1
- p1 <-> d1，耗时=1
- hub <-> p2，耗时=1
- p2 <-> d2，耗时=1
- hub <-> p3，耗时=1
- p3 <-> d3，耗时=1
- hub <-> p4，耗时=1
- p4 <-> d4，耗时=1
- base_1 <-> hub，耗时=1
- base_2 <-> hub，耗时=1
- base_3 <-> hub，耗时=1
- base_2 <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- base_3 <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- base_2 <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- base_3 <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- base_1 <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `deliver_1`: 配送 `pkg_1`，p1 -> d1，要求技能=`precision`，前置状态=[无]
- `deliver_2`: 配送 `pkg_2`，p2 -> d2，要求技能=`fragile`，前置状态=[无]
- `deliver_3`: 配送 `pkg_3`，p3 -> d3，要求技能=`bulk`，前置状态=[无]
- `deliver_4`: 配送 `pkg_4`，p4 -> d4，要求技能=`cold`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

### basic_case_004（map_004）

- 地图文件：`scenarios/basic/map_004.json`
- 用例文件：`cases/basic/case_004.json`
- 规模：24 个节点，23 条地图边，0 个显式资源
- 任务：7 个，其中配送任务 7 个，扫描任务 0 个
- 评分参考：par_makespan=7，ideal_action_count=14
- 初始状态：无

机器人与技能：

- `north_bot`: 初始位置=`north_base`，技能=[carry, fragile, bulk, oversize]
- `south_bot`: 初始位置=`south_base`，技能=[carry, fragile, sterile, priority]

地图边：

- north_base <-> n1，耗时=1
- n1 <-> n2，耗时=1
- south_base <-> s1，耗时=1
- s1 <-> s2，耗时=1
- n2 <-> mid，耗时=1
- s2 <-> mid，耗时=1
- mid <-> final_n，耗时=1
- mid <-> final_s，耗时=1
- south_base <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- north_base <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- south_base <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- north_base <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- south_base <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `north_job`: 配送 `north_box`，n1 -> final_n，要求技能=`fragile`，前置状态=[无]
- `south_job`: 配送 `south_box`，s1 -> final_s，要求技能=`bulk`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

### basic_case_005（map_005）

- 地图文件：`scenarios/basic/map_005.json`
- 用例文件：`cases/basic/case_005.json`
- 规模：29 个节点，33 条地图边，0 个显式资源
- 任务：10 个，其中配送任务 10 个，扫描任务 0 个
- 评分参考：par_makespan=10，ideal_action_count=20
- 初始状态：无

机器人与技能：

- `bot_a`: 初始位置=`base_a`，技能=[carry, bulk, cold, precision, fragile, sterile]
- `bot_b`: 初始位置=`base_b`，技能=[carry, bulk, oversize]
- `bot_c`: 初始位置=`base_c`，技能=[carry, priority]

地图边：

- base <-> a_pick，耗时=1
- a_pick <-> a_drop，耗时=1
- base <-> b_pick，耗时=1
- b_pick <-> b_drop，耗时=1
- base <-> c_pick，耗时=1
- c_pick <-> c_drop，耗时=1
- base <-> d_pick，耗时=1
- d_pick <-> d_drop，耗时=1
- base <-> e_pick，耗时=1
- e_pick <-> e_drop，耗时=1
- base_a <-> base，耗时=1
- base_b <-> base，耗时=1
- base_c <-> base，耗时=1
- base_a <-> a_pick，耗时=1
- base_a <-> d_pick，耗时=1
- base_b <-> b_pick，耗时=1
- base_b <-> e_pick，耗时=1
- base_c <-> c_pick，耗时=1
- base_a <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- base_b <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- base_a <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- base_b <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- base_c <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `job_a`: 配送 `box_a`，a_pick -> a_drop，要求技能=`bulk`，前置状态=[无]
- `job_b`: 配送 `box_b`，b_pick -> b_drop，要求技能=`cold`，前置状态=[无]
- `job_c`: 配送 `box_c`，c_pick -> c_drop，要求技能=`precision`，前置状态=[无]
- `job_d`: 配送 `box_d`，d_pick -> d_drop，要求技能=`fragile`，前置状态=[无]
- `job_e`: 配送 `box_e`，e_pick -> e_drop，要求技能=`bulk`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

### basic_case_006（map_006）

- 地图文件：`scenarios/basic/map_006.json`
- 用例文件：`cases/basic/case_006.json`
- 规模：31 个节点，27 条地图边，0 个显式资源
- 任务：11 个，其中配送任务 11 个，扫描任务 0 个
- 评分参考：par_makespan=11，ideal_action_count=22
- 初始状态：无

机器人与技能：

- `bot_a`: 初始位置=`base_a`，技能=[carry, cold, bulk, oversize]
- `bot_b`: 初始位置=`base_b`，技能=[carry, precision, priority]
- `bot_c`: 初始位置=`base_c`，技能=[carry, fragile]
- `bot_d`: 初始位置=`base_d`，技能=[carry, bulk, fragile, sterile]

地图边：

- base_a <-> p1，耗时=1
- p1 <-> d1，耗时=2
- base_a <-> p5，耗时=2
- p5 <-> d5，耗时=2
- base_b <-> p2，耗时=1
- p2 <-> d2，耗时=2
- base_b <-> p6，耗时=2
- p6 <-> d6，耗时=2
- base_c <-> p3，耗时=1
- p3 <-> d3，耗时=2
- base_d <-> p4，耗时=1
- p4 <-> d4，耗时=2
- base_d <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- base_a <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- base_d <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- base_a <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- base_b <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `job_1`: 配送 `pkg_1`，p1 -> d1，要求技能=`cold`，前置状态=[无]
- `job_2`: 配送 `pkg_2`，p2 -> d2，要求技能=`precision`，前置状态=[无]
- `job_3`: 配送 `pkg_3`，p3 -> d3，要求技能=`fragile`，前置状态=[无]
- `job_4`: 配送 `pkg_4`，p4 -> d4，要求技能=`bulk`，前置状态=[无]
- `job_5`: 配送 `pkg_5`，p5 -> d5，要求技能=`cold`，前置状态=[无]
- `job_6`: 配送 `pkg_6`，p6 -> d6，要求技能=`precision`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

### basic_case_007（map_007）

- 地图文件：`scenarios/basic/map_007.json`
- 用例文件：`cases/basic/case_007.json`
- 规模：31 个节点，28 条地图边，0 个显式资源
- 任务：10 个，其中配送任务 10 个，扫描任务 0 个
- 评分参考：par_makespan=10，ideal_action_count=20
- 初始状态：无

机器人与技能：

- `alpha_bot`: 初始位置=`alpha_base`，技能=[carry, precision, fragile, bulk, oversize]
- `beta_bot`: 初始位置=`beta_base`，技能=[carry, bulk, cold, priority]
- `gamma_bot`: 初始位置=`gamma_base`，技能=[carry, precision, fragile, sterile]

地图边：

- alpha_base <-> a_pick_1，耗时=1
- a_pick_1 <-> a_mid，耗时=1
- a_mid <-> a_drop_1，耗时=2
- alpha_base <-> a_pick_2，耗时=2
- a_pick_2 <-> a_drop_2，耗时=2
- beta_base <-> b_pick_1，耗时=1
- b_pick_1 <-> b_mid，耗时=1
- b_mid <-> b_drop_1，耗时=2
- beta_base <-> b_pick_2，耗时=2
- b_pick_2 <-> b_drop_2，耗时=2
- gamma_base <-> g_pick_1，耗时=1
- g_pick_1 <-> g_mid，耗时=1
- g_mid <-> g_drop_1，耗时=3
- gamma_base <-> extra_1_pick，耗时=2
- extra_1_pick <-> extra_1_mid，耗时=1
- extra_1_mid <-> extra_1_drop，耗时=2
- alpha_base <-> extra_2_pick，耗时=2
- extra_2_pick <-> extra_2_mid，耗时=1
- extra_2_mid <-> extra_2_drop，耗时=2
- gamma_base <-> wave2_1_pick，耗时=3
- wave2_1_pick <-> wave2_1_mid，耗时=2
- wave2_1_mid <-> wave2_1_drop，耗时=2
- alpha_base <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_mid，耗时=2
- wave2_2_mid <-> wave2_2_drop，耗时=3
- beta_base <-> wave2_3_pick，耗时=3
- wave2_3_pick <-> wave2_3_mid，耗时=2
- wave2_3_mid <-> wave2_3_drop，耗时=3

任务列表：

- `alpha_1`: 配送 `alpha_pkg_1`，a_pick_1 -> a_drop_1，要求技能=`precision`，前置状态=[无]
- `alpha_2`: 配送 `alpha_pkg_2`，a_pick_2 -> a_drop_2，要求技能=`fragile`，前置状态=[无]
- `beta_1`: 配送 `beta_pkg_1`，b_pick_1 -> b_drop_1，要求技能=`bulk`，前置状态=[无]
- `beta_2`: 配送 `beta_pkg_2`，b_pick_2 -> b_drop_2，要求技能=`cold`，前置状态=[无]
- `gamma_1`: 配送 `gamma_pkg_1`，g_pick_1 -> g_drop_1，要求技能=`precision`，前置状态=[无]
- `extra_job_1`: 配送 `extra_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`fragile`，前置状态=[无]
- `extra_job_2`: 配送 `extra_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`bulk`，前置状态=[无]
- `wave2_job_1`: 配送 `wave2_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[无]
- `wave2_job_2`: 配送 `wave2_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`oversize`，前置状态=[无]
- `wave2_job_3`: 配送 `wave2_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`priority`，前置状态=[无]

设计意图：

- 该用例要求选手在多个配送任务之间做任务分配和路径排序；串行 baseline 可以完成，但会留下明显的并行优化空间。

## deadlock：临界区与死锁避免

本组用例主要考察共享通道、单车道桥、气闸门、充电入口等临界资源的互斥调度。合法计划必须避免碰撞、边冲突和资源重复占用。

### deadlock_case_001（map_001）

- 地图文件：`scenarios/deadlock/map_001.json`
- 用例文件：`cases/deadlock/case_001.json`
- 规模：21 个节点，20 条地图边，3 个显式资源
- 任务：7 个，其中配送任务 7 个，扫描任务 0 个
- 评分参考：par_makespan=7，ideal_action_count=14
- 初始状态：无

机器人与技能：

- `bot_w`: 初始位置=`north_parking`，技能=[carry, bulk, cold, hazmat, secure, precision]
- `bot_e`: 初始位置=`south_parking`，技能=[carry, precision, hazmat]

地图边：

- west <-> corridor_w，耗时=1，resource=single_lane
- corridor_w <-> corridor_e，耗时=1，resource=single_lane
- corridor_e <-> east，耗时=1，resource=single_lane
- north_parking <-> west，耗时=1
- south_parking <-> east，耗时=1
- north_parking <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_1
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_1
- south_parking <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_1
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_1
- north_parking <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_1
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_1
- south_parking <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_1
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_1
- north_parking <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_1
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_1

共享资源/临界区：

- `single_lane`
- `extra_gate_1`
- `wave2_lock_1`

任务列表：

- `west_to_east`: 配送 `crate_w`，west -> east，要求技能=`bulk`，前置状态=[无]
- `east_to_west`: 配送 `crate_e`，east -> west，要求技能=`cold`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

### deadlock_case_002（map_002）

- 地图文件：`scenarios/deadlock/map_002.json`
- 用例文件：`cases/deadlock/case_002.json`
- 规模：20 个节点，19 条地图边，3 个显式资源
- 任务：7 个，其中配送任务 7 个，扫描任务 0 个
- 评分参考：par_makespan=7，ideal_action_count=14
- 初始状态：无

机器人与技能：

- `bot_a`: 初始位置=`home_a`，技能=[carry, cold, precision, hazmat]
- `bot_b`: 初始位置=`home_b`，技能=[carry, hazmat, secure, precision]

地图边：

- home_a <-> charger，耗时=1，resource=charger_entry
- home_b <-> charger，耗时=1，resource=charger_entry
- charger <-> dock_a，耗时=1
- charger <-> dock_b，耗时=1
- home_b <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_2
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_2
- home_a <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_2
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_2
- home_b <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_2
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_2
- home_a <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_2
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_2
- home_b <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_2
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_2

共享资源/临界区：

- `charger_entry`
- `extra_gate_2`
- `wave2_lock_2`

任务列表：

- `charge_delivery_a`: 配送 `battery_a`，charger -> dock_a，要求技能=`cold`，前置状态=[无]
- `charge_delivery_b`: 配送 `battery_b`，charger -> dock_b，要求技能=`precision`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

### deadlock_case_003（map_003）

- 地图文件：`scenarios/deadlock/map_003.json`
- 用例文件：`cases/deadlock/case_003.json`
- 规模：23 个节点，22 条地图边，3 个显式资源
- 任务：7 个，其中配送任务 7 个，扫描任务 0 个
- 评分参考：par_makespan=7，ideal_action_count=14
- 初始状态：无

机器人与技能：

- `bot_a`: 初始位置=`yard_a`，技能=[carry, precision, fragile, hazmat, secure]
- `bot_b`: 初始位置=`yard_b`，技能=[carry, precision, hazmat]

地图边：

- entry_a <-> lock_1，耗时=1，resource=tunnel
- lock_1 <-> lock_2，耗时=1，resource=tunnel
- lock_2 <-> exit_b，耗时=1，resource=tunnel
- entry_b <-> lock_2，耗时=1，resource=tunnel
- lock_1 <-> exit_a，耗时=1，resource=tunnel
- yard_a <-> entry_a，耗时=1
- yard_b <-> entry_b，耗时=1
- yard_a <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_3
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_3
- yard_b <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_3
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_3
- yard_a <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_3
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_3
- yard_b <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_3
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_3
- yard_a <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_3
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_3

共享资源/临界区：

- `tunnel`
- `extra_gate_3`
- `wave2_lock_3`

任务列表：

- `a_to_b`: 配送 `cargo_a`，entry_a -> exit_b，要求技能=`precision`，前置状态=[无]
- `b_to_a`: 配送 `cargo_b`，entry_b -> exit_a，要求技能=`fragile`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

### deadlock_case_004（map_004）

- 地图文件：`scenarios/deadlock/map_004.json`
- 用例文件：`cases/deadlock/case_004.json`
- 规模：23 个节点，24 条地图边，3 个显式资源
- 任务：8 个，其中配送任务 8 个，扫描任务 0 个
- 评分参考：par_makespan=8，ideal_action_count=16
- 初始状态：无

机器人与技能：

- `bot_1`: 初始位置=`home_1`，技能=[carry, fragile, bulk, cold, precision, hazmat]
- `bot_2`: 初始位置=`home_2`，技能=[carry, precision]
- `bot_3`: 初始位置=`home_3`，技能=[carry, hazmat, secure]

地图边：

- home_1 <-> airlock，耗时=1，resource=airlock
- home_2 <-> airlock，耗时=1，resource=airlock
- home_3 <-> airlock，耗时=1，resource=airlock
- airlock <-> storage_1，耗时=1
- airlock <-> storage_2，耗时=1
- airlock <-> storage_3，耗时=1
- storage_1 <-> drop，耗时=1
- storage_2 <-> drop，耗时=1
- storage_3 <-> drop，耗时=1
- home_3 <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_4
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_4
- home_1 <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_4
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_4
- home_3 <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_4
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_4
- home_1 <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_4
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_4
- home_2 <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_4
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_4

共享资源/临界区：

- `airlock`
- `extra_gate_4`
- `wave2_lock_4`

任务列表：

- `store_1`: 配送 `bin_1`，storage_1 -> drop，要求技能=`fragile`，前置状态=[无]
- `store_2`: 配送 `bin_2`，storage_2 -> drop，要求技能=`bulk`，前置状态=[无]
- `store_3`: 配送 `bin_3`，storage_3 -> drop，要求技能=`cold`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

### deadlock_case_005（map_005）

- 地图文件：`scenarios/deadlock/map_005.json`
- 用例文件：`cases/deadlock/case_005.json`
- 规模：24 个节点，23 条地图边，3 个显式资源
- 任务：7 个，其中配送任务 7 个，扫描任务 0 个
- 评分参考：par_makespan=7，ideal_action_count=14
- 初始状态：无

机器人与技能：

- `left_bot`: 初始位置=`left_home`，技能=[carry, bulk, cold, hazmat, secure, precision]
- `right_bot`: 初始位置=`right_home`，技能=[carry, precision, hazmat]

地图边：

- left_home <-> left_pick，耗时=1
- left_pick <-> bridge_l，耗时=1，resource=bridge
- bridge_l <-> bridge_c，耗时=1，resource=bridge
- bridge_c <-> bridge_r，耗时=1，resource=bridge
- bridge_r <-> right_drop，耗时=1，resource=bridge
- right_home <-> right_pick，耗时=1
- right_pick <-> bridge_r，耗时=1，resource=bridge
- bridge_l <-> left_drop，耗时=1，resource=bridge
- left_home <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_5
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_5
- right_home <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_5
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_5
- left_home <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_5
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_5
- right_home <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_5
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_5
- left_home <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_5
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_5

共享资源/临界区：

- `bridge`
- `extra_gate_5`
- `wave2_lock_5`

任务列表：

- `left_to_right`: 配送 `left_load`，left_pick -> right_drop，要求技能=`bulk`，前置状态=[无]
- `right_to_left`: 配送 `right_load`，right_pick -> left_drop，要求技能=`cold`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

### deadlock_case_006（map_006）

- 地图文件：`scenarios/deadlock/map_006.json`
- 用例文件：`cases/deadlock/case_006.json`
- 规模：28 个节点，26 条地图边，4 个显式资源
- 任务：8 个，其中配送任务 8 个，扫描任务 0 个
- 评分参考：par_makespan=8，ideal_action_count=16
- 初始状态：无

机器人与技能：

- `west_bot`: 初始位置=`west_home`，技能=[carry, cold, fragile, precision]
- `east_bot`: 初始位置=`east_home`，技能=[carry, precision, hazmat, secure]
- `north_bot`: 初始位置=`north_home`，技能=[carry, precision, hazmat]

地图边：

- west_home <-> w_pick，耗时=1
- w_pick <-> bridge_a_w，耗时=1，resource=bridge_a
- bridge_a_w <-> bridge_a_e，耗时=2，resource=bridge_a
- bridge_a_e <-> e_drop，耗时=1，resource=bridge_a
- east_home <-> e_pick，耗时=1
- e_pick <-> bridge_b_e，耗时=1，resource=bridge_b
- bridge_b_e <-> bridge_b_w，耗时=2，resource=bridge_b
- bridge_b_w <-> w_drop，耗时=1，resource=bridge_b
- north_home <-> n_pick，耗时=1
- n_pick <-> bridge_a_w，耗时=1，resource=bridge_a
- bridge_a_e <-> n_drop，耗时=1
- east_home <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_6
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_6
- north_home <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_6
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_6
- east_home <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_6
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_6
- north_home <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_6
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_6
- west_home <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_6
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_6

共享资源/临界区：

- `bridge_a`
- `bridge_b`
- `extra_gate_6`
- `wave2_lock_6`

任务列表：

- `west_to_east`: 配送 `west_box`，w_pick -> e_drop，要求技能=`cold`，前置状态=[无]
- `east_to_west`: 配送 `east_box`，e_pick -> w_drop，要求技能=`precision`，前置状态=[无]
- `north_to_drop`: 配送 `north_box`，n_pick -> n_drop，要求技能=`fragile`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

### deadlock_case_007（map_007）

- 地图文件：`scenarios/deadlock/map_007.json`
- 用例文件：`cases/deadlock/case_007.json`
- 规模：29 个节点，27 条地图边，5 个显式资源
- 任务：9 个，其中配送任务 9 个，扫描任务 0 个
- 评分参考：par_makespan=9，ideal_action_count=18
- 初始状态：无

机器人与技能：

- `bot_a`: 初始位置=`home_a`，技能=[carry, precision, fragile, hazmat, secure]
- `bot_b`: 初始位置=`home_b`，技能=[carry, precision, hazmat]
- `bot_c`: 初始位置=`home_c`，技能=[carry, bulk, cold, precision]
- `bot_d`: 初始位置=`home_d`，技能=[carry]

地图边：

- home_a <-> airlock，耗时=1，resource=airlock
- home_b <-> airlock，耗时=1，resource=airlock
- home_c <-> charger，耗时=1，resource=charger_entry
- home_d <-> charger，耗时=1，resource=charger_entry
- airlock <-> pallet_a，耗时=1
- airlock <-> pallet_b，耗时=1
- charger <-> pallet_c，耗时=1
- charger <-> pallet_d，耗时=1
- pallet_a <-> drop_a，耗时=2，resource=exit_lane
- pallet_b <-> drop_b，耗时=2，resource=exit_lane
- pallet_c <-> drop_c，耗时=2，resource=exit_lane
- pallet_d <-> drop_d，耗时=2，resource=exit_lane
- home_a <-> extra_1_pick，耗时=1
- extra_1_pick <-> extra_1_lock，耗时=2，resource=extra_gate_7
- extra_1_lock <-> extra_1_drop，耗时=2，resource=extra_gate_7
- home_b <-> extra_2_pick，耗时=1
- extra_2_pick <-> extra_2_lock，耗时=2，resource=extra_gate_7
- extra_2_lock <-> extra_2_drop，耗时=2，resource=extra_gate_7
- home_a <-> wave2_1_pick，耗时=1
- wave2_1_pick <-> wave2_1_lock，耗时=2，resource=wave2_lock_7
- wave2_1_lock <-> wave2_1_drop，耗时=3，resource=wave2_lock_7
- home_b <-> wave2_2_pick，耗时=1
- wave2_2_pick <-> wave2_2_lock，耗时=3，resource=wave2_lock_7
- wave2_2_lock <-> wave2_2_drop，耗时=2，resource=wave2_lock_7
- home_c <-> wave2_3_pick，耗时=1
- wave2_3_pick <-> wave2_3_lock，耗时=2，resource=wave2_lock_7
- wave2_3_lock <-> wave2_3_drop，耗时=2，resource=wave2_lock_7

共享资源/临界区：

- `airlock`
- `charger_entry`
- `exit_lane`
- `extra_gate_7`
- `wave2_lock_7`

任务列表：

- `move_a`: 配送 `pallet_a`，pallet_a -> drop_a，要求技能=`precision`，前置状态=[无]
- `move_b`: 配送 `pallet_b`，pallet_b -> drop_b，要求技能=`fragile`，前置状态=[无]
- `move_c`: 配送 `pallet_c`，pallet_c -> drop_c，要求技能=`bulk`，前置状态=[无]
- `move_d`: 配送 `pallet_d`，pallet_d -> drop_d，要求技能=`cold`，前置状态=[无]
- `extra_gate_job_1`: 配送 `extra_gate_pkg_1`，extra_1_pick -> extra_1_drop，要求技能=`hazmat`，前置状态=[无]
- `extra_gate_job_2`: 配送 `extra_gate_pkg_2`，extra_2_pick -> extra_2_drop，要求技能=`precision`，前置状态=[无]
- `wave2_lock_job_1`: 配送 `wave2_lock_pkg_1`，wave2_1_pick -> wave2_1_drop，要求技能=`secure`，前置状态=[无]
- `wave2_lock_job_2`: 配送 `wave2_lock_pkg_2`，wave2_2_pick -> wave2_2_drop，要求技能=`hazmat`，前置状态=[无]
- `wave2_lock_job_3`: 配送 `wave2_lock_pkg_3`，wave2_3_pick -> wave2_3_drop，要求技能=`precision`，前置状态=[无]

设计意图：

- 该用例要求选手显式处理临界区进入顺序，避免多个机器人在共享通道或资源边上互相阻塞。

## heterogeneous：异构机器人协同

本组用例主要考察无人机扫描、地面机器人搬运、状态解锁和技能分工。选手需要安排扫描任务先行完成，再让配送任务利用已解锁状态。

### heterogeneous_case_001（map_001）

- 地图文件：`scenarios/heterogeneous/map_001.json`
- 用例文件：`cases/heterogeneous/case_001.json`
- 规模：16 个节点，14 条地图边，3 个显式资源
- 任务：8 个，其中配送任务 4 个，扫描任务 4 个
- 评分参考：par_makespan=8，ideal_action_count=16
- 初始状态：gate_open=False, extra_clear_1=False, wave2_state_a_1=False, wave2_state_b_1=False

机器人与技能：

- `drone_1`: 初始位置=`drone_pad`，技能=[scan]
- `ground_1`: 初始位置=`ground_home`，技能=[carry, bulk, precision, sterile]

地图边：

- drone_pad <-> scan_tower，耗时=1
- ground_home <-> loading，耗时=1
- loading <-> gate_w，耗时=1
- gate_w <-> gate_e，耗时=1，resource=gate_lane
- gate_e <-> service，耗时=1
- drone_pad <-> extra_scan_1，耗时=2
- ground_home <-> extra_pick_1，耗时=2
- extra_pick_1 <-> extra_drop_1，耗时=3，resource=extra_service_1
- drone_pad <-> wave2_scan_1，耗时=3
- drone_pad <-> wave2_scan_2，耗时=4
- ground_home <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_1
- ground_home <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_1

共享资源/临界区：

- `gate_lane`
- `extra_service_1`
- `wave2_service_1`

任务列表：

- `scan_gate`: 扫描位置 `scan_tower`，要求技能=`scan`，完成后设置状态=`gate_open`
- `deliver_service`: 配送 `kit`，loading -> service，要求技能=`bulk`，前置状态=[gate_open]
- `extra_scan_1`: 扫描位置 `extra_scan_1`，要求技能=`scan`，完成后设置状态=`extra_clear_1`
- `extra_delivery_1`: 配送 `extra_item_1`，extra_pick_1 -> extra_drop_1，要求技能=`precision`，前置状态=[extra_clear_1]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_1`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_1`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_1]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_1]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。

### heterogeneous_case_002（map_002）

- 地图文件：`scenarios/heterogeneous/map_002.json`
- 用例文件：`cases/heterogeneous/case_002.json`
- 规模：16 个节点，14 条地图边，2 个显式资源
- 任务：9 个，其中配送任务 5 个，扫描任务 4 个
- 评分参考：par_makespan=9，ideal_action_count=18
- 初始状态：roof_cleared=False, extra_clear_2=False, wave2_state_a_2=False, wave2_state_b_2=False

机器人与技能：

- `drone`: 初始位置=`pad`，技能=[scan]
- `carrier`: 初始位置=`yard`，技能=[carry, cold, precision, sterile]

地图边：

- pad <-> roof_marker，耗时=1
- yard <-> left_pick，耗时=1
- left_pick <-> left_drop，耗时=1
- yard <-> right_pick，耗时=1
- right_pick <-> right_drop，耗时=1
- pad <-> extra_scan_2，耗时=2
- yard <-> extra_pick_2，耗时=2
- extra_pick_2 <-> extra_drop_2，耗时=3，resource=extra_service_2
- pad <-> wave2_scan_1，耗时=3
- pad <-> wave2_scan_2，耗时=4
- yard <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_2
- yard <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_2

共享资源/临界区：

- `extra_service_2`
- `wave2_service_2`

任务列表：

- `inspect_roof`: 扫描位置 `roof_marker`，要求技能=`scan`，完成后设置状态=`roof_cleared`
- `deliver_left`: 配送 `left_box`，left_pick -> left_drop，要求技能=`cold`，前置状态=[roof_cleared]
- `deliver_right`: 配送 `right_box`，right_pick -> right_drop，要求技能=`precision`，前置状态=[roof_cleared]
- `extra_scan_2`: 扫描位置 `extra_scan_2`，要求技能=`scan`，完成后设置状态=`extra_clear_2`
- `extra_delivery_2`: 配送 `extra_item_2`，extra_pick_2 -> extra_drop_2，要求技能=`precision`，前置状态=[extra_clear_2]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_2`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_2`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_2]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_2]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。

### heterogeneous_case_003（map_003）

- 地图文件：`scenarios/heterogeneous/map_003.json`
- 用例文件：`cases/heterogeneous/case_003.json`
- 规模：17 个节点，15 条地图边，2 个显式资源
- 任务：10 个，其中配送任务 5 个，扫描任务 5 个
- 评分参考：par_makespan=10，ideal_action_count=20
- 初始状态：zone_a_open=False, zone_b_open=False, extra_clear_3=False, wave2_state_a_3=False, wave2_state_b_3=False

机器人与技能：

- `drone`: 初始位置=`pad`，技能=[scan]
- `carrier`: 初始位置=`ground`，技能=[carry, precision, fragile, sterile]

地图边：

- pad <-> scan_a，耗时=1
- scan_a <-> scan_b，耗时=1
- ground <-> pickup_a，耗时=1
- pickup_a <-> drop_a，耗时=1
- ground <-> pickup_b，耗时=1
- pickup_b <-> drop_b，耗时=1
- pad <-> extra_scan_3，耗时=2
- ground <-> extra_pick_3，耗时=2
- extra_pick_3 <-> extra_drop_3，耗时=3，resource=extra_service_3
- pad <-> wave2_scan_1，耗时=3
- pad <-> wave2_scan_2，耗时=4
- ground <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_3
- ground <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_3

共享资源/临界区：

- `extra_service_3`
- `wave2_service_3`

任务列表：

- `scan_a`: 扫描位置 `scan_a`，要求技能=`scan`，完成后设置状态=`zone_a_open`
- `deliver_a`: 配送 `box_a`，pickup_a -> drop_a，要求技能=`precision`，前置状态=[zone_a_open]
- `scan_b`: 扫描位置 `scan_b`，要求技能=`scan`，完成后设置状态=`zone_b_open`
- `deliver_b`: 配送 `box_b`，pickup_b -> drop_b，要求技能=`fragile`，前置状态=[zone_b_open]
- `extra_scan_3`: 扫描位置 `extra_scan_3`，要求技能=`scan`，完成后设置状态=`extra_clear_3`
- `extra_delivery_3`: 配送 `extra_item_3`，extra_pick_3 -> extra_drop_3，要求技能=`precision`，前置状态=[extra_clear_3]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_3`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_3`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_3]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_3]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。

### heterogeneous_case_004（map_004）

- 地图文件：`scenarios/heterogeneous/map_004.json`
- 用例文件：`cases/heterogeneous/case_004.json`
- 规模：17 个节点，14 条地图边，3 个显式资源
- 任务：9 个，其中配送任务 5 个，扫描任务 4 个
- 评分参考：par_makespan=9，ideal_action_count=18
- 初始状态：gate_open=False, extra_clear_4=False, wave2_state_a_4=False, wave2_state_b_4=False

机器人与技能：

- `drone`: 初始位置=`uav_pad`，技能=[scan]
- `forklift`: 初始位置=`fork_home`，技能=[carry, heavy, fragile, precision]
- `runner`: 初始位置=`light_home`，技能=[carry, bulk, sterile]

地图边：

- uav_pad <-> qr_gate，耗时=1
- fork_home <-> heavy_pick，耗时=1
- heavy_pick <-> heavy_drop，耗时=2，resource=service_lane
- light_home <-> light_pick，耗时=1
- light_pick <-> light_drop，耗时=1，resource=service_lane
- uav_pad <-> extra_scan_4，耗时=2
- fork_home <-> extra_pick_4，耗时=2
- extra_pick_4 <-> extra_drop_4，耗时=3，resource=extra_service_4
- uav_pad <-> wave2_scan_1，耗时=3
- uav_pad <-> wave2_scan_2，耗时=4
- light_home <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_4
- fork_home <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_4

共享资源/临界区：

- `service_lane`
- `extra_service_4`
- `wave2_service_4`

任务列表：

- `open_gate`: 扫描位置 `qr_gate`，要求技能=`scan`，完成后设置状态=`gate_open`
- `heavy_job`: 配送 `heavy_box`，heavy_pick -> heavy_drop，要求技能=`fragile`，前置状态=[gate_open]
- `light_job`: 配送 `light_box`，light_pick -> light_drop，要求技能=`bulk`，前置状态=[gate_open]
- `extra_scan_4`: 扫描位置 `extra_scan_4`，要求技能=`scan`，完成后设置状态=`extra_clear_4`
- `extra_delivery_4`: 配送 `extra_item_4`，extra_pick_4 -> extra_drop_4，要求技能=`precision`，前置状态=[extra_clear_4]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_4`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_4`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_4]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_4]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。

### heterogeneous_case_005（map_005）

- 地图文件：`scenarios/heterogeneous/map_005.json`
- 用例文件：`cases/heterogeneous/case_005.json`
- 规模：17 个节点，14 条地图边，2 个显式资源
- 任务：9 个，其中配送任务 5 个，扫描任务 4 个
- 评分参考：par_makespan=9，ideal_action_count=18
- 初始状态：dock_clear=False, extra_clear_5=False, wave2_state_a_5=False, wave2_state_b_5=False

机器人与技能：

- `drone`: 初始位置=`pad`，技能=[scan]
- `dock_bot`: 初始位置=`dock_home`，技能=[carry, bulk, precision, sterile]
- `cart_bot`: 初始位置=`cart_home`，技能=[carry, cold, precision]

地图边：

- pad <-> tower，耗时=1
- dock_home <-> dock_pick，耗时=1
- dock_pick <-> dock_drop，耗时=2
- cart_home <-> cart_pick，耗时=1
- cart_pick <-> cart_drop，耗时=2
- pad <-> extra_scan_5，耗时=2
- dock_home <-> extra_pick_5，耗时=2
- extra_pick_5 <-> extra_drop_5，耗时=3，resource=extra_service_5
- pad <-> wave2_scan_1，耗时=3
- pad <-> wave2_scan_2，耗时=4
- dock_home <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_5
- cart_home <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_5

共享资源/临界区：

- `extra_service_5`
- `wave2_service_5`

任务列表：

- `inspect_dock`: 扫描位置 `tower`，要求技能=`scan`，完成后设置状态=`dock_clear`
- `dock_delivery`: 配送 `dock_box`，dock_pick -> dock_drop，要求技能=`bulk`，前置状态=[dock_clear]
- `cart_delivery`: 配送 `cart_box`，cart_pick -> cart_drop，要求技能=`cold`，前置状态=[dock_clear]
- `extra_scan_5`: 扫描位置 `extra_scan_5`，要求技能=`scan`，完成后设置状态=`extra_clear_5`
- `extra_delivery_5`: 配送 `extra_item_5`，extra_pick_5 -> extra_drop_5，要求技能=`precision`，前置状态=[extra_clear_5]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_5`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_5`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_5]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_5]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。

### heterogeneous_case_006（map_006）

- 地图文件：`scenarios/heterogeneous/map_006.json`
- 用例文件：`cases/heterogeneous/case_006.json`
- 规模：21 个节点，17 条地图边，2 个显式资源
- 任务：11 个，其中配送任务 6 个，扫描任务 5 个
- 评分参考：par_makespan=11，ideal_action_count=22
- 初始状态：zone_a_open=False, zone_b_open=False, extra_clear_6=False, wave2_state_a_6=False, wave2_state_b_6=False

机器人与技能：

- `drone_a`: 初始位置=`drone_a_pad`，技能=[scan]
- `drone_b`: 初始位置=`drone_b_pad`，技能=[scan]
- `carrier_a`: 初始位置=`carrier_a_home`，技能=[carry, cold, fragile, precision]
- `carrier_b`: 初始位置=`carrier_b_home`，技能=[carry, precision, sterile]

地图边：

- drone_a_pad <-> scan_a，耗时=1
- drone_b_pad <-> scan_b，耗时=1
- carrier_a_home <-> a_pick，耗时=1
- a_pick <-> a_drop，耗时=2
- carrier_b_home <-> b_pick，耗时=1
- b_pick <-> b_drop，耗时=2
- carrier_a_home <-> c_pick，耗时=2
- c_pick <-> c_drop，耗时=2
- drone_a_pad <-> extra_scan_6，耗时=2
- carrier_a_home <-> extra_pick_6，耗时=2
- extra_pick_6 <-> extra_drop_6，耗时=3，resource=extra_service_6
- drone_a_pad <-> wave2_scan_1，耗时=3
- drone_b_pad <-> wave2_scan_2，耗时=4
- carrier_b_home <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_6
- carrier_a_home <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_6

共享资源/临界区：

- `extra_service_6`
- `wave2_service_6`

任务列表：

- `scan_zone_a`: 扫描位置 `scan_a`，要求技能=`scan`，完成后设置状态=`zone_a_open`
- `scan_zone_b`: 扫描位置 `scan_b`，要求技能=`scan`，完成后设置状态=`zone_b_open`
- `deliver_a`: 配送 `box_a`，a_pick -> a_drop，要求技能=`cold`，前置状态=[zone_a_open]
- `deliver_b`: 配送 `box_b`，b_pick -> b_drop，要求技能=`precision`，前置状态=[zone_b_open]
- `deliver_c`: 配送 `box_c`，c_pick -> c_drop，要求技能=`fragile`，前置状态=[zone_a_open]
- `extra_scan_6`: 扫描位置 `extra_scan_6`，要求技能=`scan`，完成后设置状态=`extra_clear_6`
- `extra_delivery_6`: 配送 `extra_item_6`，extra_pick_6 -> extra_drop_6，要求技能=`precision`，前置状态=[extra_clear_6]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_6`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_6`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_6]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_6]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。

### heterogeneous_case_007（map_007）

- 地图文件：`scenarios/heterogeneous/map_007.json`
- 用例文件：`cases/heterogeneous/case_007.json`
- 规模：20 个节点，16 条地图边，3 个显式资源
- 任务：10 个，其中配送任务 6 个，扫描任务 4 个
- 评分参考：par_makespan=10，ideal_action_count=20
- 初始状态：inspection_passed=False, extra_clear_7=False, wave2_state_a_7=False, wave2_state_b_7=False

机器人与技能：

- `drone`: 初始位置=`uav_pad`，技能=[scan]
- `forklift`: 初始位置=`fork_home`，技能=[carry, heavy, precision]
- `runner`: 初始位置=`runner_home`，技能=[carry, fragile]
- `cart`: 初始位置=`cart_home`，技能=[carry, bulk, sterile]

地图边：

- uav_pad <-> inspection_tower，耗时=1
- fork_home <-> heavy_pick，耗时=1
- heavy_pick <-> heavy_drop，耗时=3，resource=service_corridor
- runner_home <-> light_pick，耗时=1
- light_pick <-> light_drop，耗时=2，resource=service_corridor
- cart_home <-> cart_pick，耗时=1
- cart_pick <-> cart_drop，耗时=2，resource=service_corridor
- uav_pad <-> extra_scan_7，耗时=2
- fork_home <-> extra_pick_7，耗时=2
- extra_pick_7 <-> extra_drop_7，耗时=3，resource=extra_service_7
- uav_pad <-> wave2_scan_1，耗时=3
- uav_pad <-> wave2_scan_2，耗时=4
- cart_home <-> wave2_1_pick，耗时=2
- wave2_1_pick <-> wave2_1_drop，耗时=3，resource=wave2_service_7
- fork_home <-> wave2_2_pick，耗时=2
- wave2_2_pick <-> wave2_2_drop，耗时=3，resource=wave2_service_7

共享资源/临界区：

- `service_corridor`
- `extra_service_7`
- `wave2_service_7`

任务列表：

- `inspect`: 扫描位置 `inspection_tower`，要求技能=`scan`，完成后设置状态=`inspection_passed`
- `heavy_delivery`: 配送 `heavy_crate`，heavy_pick -> heavy_drop，要求技能=`precision`，前置状态=[inspection_passed]
- `light_delivery`: 配送 `light_box`，light_pick -> light_drop，要求技能=`fragile`，前置状态=[inspection_passed]
- `cart_delivery`: 配送 `cart_box`，cart_pick -> cart_drop，要求技能=`bulk`，前置状态=[inspection_passed]
- `extra_scan_7`: 扫描位置 `extra_scan_7`，要求技能=`scan`，完成后设置状态=`extra_clear_7`
- `extra_delivery_7`: 配送 `extra_item_7`，extra_pick_7 -> extra_drop_7，要求技能=`precision`，前置状态=[extra_clear_7]
- `wave2_scan_1`: 扫描位置 `wave2_scan_1`，要求技能=`scan`，完成后设置状态=`wave2_state_a_7`
- `wave2_scan_2`: 扫描位置 `wave2_scan_2`，要求技能=`scan`，完成后设置状态=`wave2_state_b_7`
- `wave2_delivery_1`: 配送 `wave2_item_1`，wave2_1_pick -> wave2_1_drop，要求技能=`sterile`，前置状态=[wave2_state_a_7]
- `wave2_delivery_2`: 配送 `wave2_item_2`，wave2_2_pick -> wave2_2_drop，要求技能=`precision`，前置状态=[wave2_state_b_7]

设计意图：

- 该用例要求选手处理扫描解锁和配送执行之间的状态依赖，同时利用不同机器人技能降低等待时间。
