# 输入输出格式规范

本文档给出 `scenario.json`、`case.json` 和 `plan.json` 的正式接口说明。字段名保持英文，解释使用中文。

技能、动作、任务、资源和评分指标的集中解释见 `docs/glossary.md`。

## scenario.json

`scenario.json` 描述环境地图和固定约束。

典型结构：

```json
{
  "id": "map_001",
  "tier": "basic",
  "description": "environment map",
  "map": {
    "nodes": [
      {"id": "depot_a"}
    ],
    "edges": [
      {
        "from": "depot_a",
        "to": "shelf_a",
        "bidirectional": true,
        "travel_time": 1,
        "resource": "single_lane",
        "preconditions": ["gate_open"]
      }
    ]
  },
  "resources": [
    {"id": "single_lane", "description": "single-lane corridor"}
  ]
}
```

字段说明：

- `id`：地图 ID。
- `tier`：场景类型，可为 `basic`、`deadlock`、`heterogeneous`。
- `map.nodes`：地图节点列表。
- `map.edges`：地图边列表。
- `edge.from` / `edge.to`：边的两个端点。
- `edge.bidirectional`：是否可双向通行。
- `edge.travel_time`：通过该边需要的时间。
- `edge.resource`：可选，共享资源 ID。带有同一资源 ID 的边不能被多个机器人同时占用。
- `edge.preconditions`：可选，通行前必须满足的状态。
- `resources`：共享资源列表，用于说明临界区或互斥对象。

## case.json

`case.json` 描述本次测试中的机器人、初始状态和任务。

典型结构：

```json
{
  "id": "basic_case_001",
  "tier": "basic",
  "scenario": "map_001",
  "par_makespan": 7,
  "ideal_action_count": 14,
  "initial_state": {},
  "robots": [
    {
      "id": "bot_a",
      "start": "depot_a",
      "capabilities": ["carry", "fragile"]
    }
  ],
  "tasks": [
    {
      "id": "deliver_a",
      "type": "deliver",
      "item": "pkg_a",
      "pickup": "shelf_a",
      "dropoff": "drop_a",
      "required_capability": "fragile"
    }
  ]
}
```

字段说明：

- `id`：测试用例 ID。
- `scenario`：引用的地图 ID。
- `par_makespan`：并行调度参考完工时间，用于效率评分。
- `ideal_action_count`：参考动作数量，用于动作简洁性评分。
- `initial_state`：初始布尔状态集合。
- `robots`：机器人列表。
- `robot.start`：机器人初始节点。
- `robot.capabilities`：机器人能力，例如 `carry`、`scan`、`fragile`、`bulk`、`heavy`。
- `tasks`：任务列表。

## 任务类型

### deliver

配送任务。机器人需要到 `pickup` 取货，再到 `dropoff` 放货。

常用字段：

- `id`：任务 ID。
- `type`：固定为 `deliver`。
- `item`：物品 ID。
- `pickup`：取货节点。
- `dropoff`：交付节点。
- `required_capability`：任务要求技能。
- `preconditions`：可选，执行任务前必须满足的状态。

执行该任务的机器人必须具备 `carry`。如果 `required_capability` 不是 `carry`，机器人还必须具备对应技能。

### scan

扫描任务。机器人到达 `location` 后执行扫描，完成后设置一个状态。

常用字段：

- `id`：任务 ID。
- `type`：固定为 `scan`。
- `location`：扫描节点。
- `required_capability`：通常为 `scan`。
- `sets_state`：扫描完成后设置为 true 的状态名。

## plan.json

`plan.json` 是参赛程序唯一需要输出的文件。详细动作格式见 `docs/action_format.md`。

核心结构：

```json
{
  "id": "my_plan",
  "scenario": "basic_case_001",
  "actions": []
}
```

`actions` 中支持 `move`、`wait`、`pickup`、`drop`、`scan` 五类动作。
