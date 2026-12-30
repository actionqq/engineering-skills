# v0.6 的结构与维护

[24 个入口](../README.md)全量安装、显式调用。用户点名一个入口即可。普通任务沿用模型能力和项目规则。需要跨阶段衔接时点名 `seven-mode`。

| 内容 | 放在哪里 | 判断依据 |
| --- | --- | --- |
| 用户会单独发起的工作 | [Skill](../skills) | 有自己的交付目标和停止条件，例如定位根因、判断设计是否可实施 |
| 多个任务反复遇到的单个判断 | [独立的 principle-* Skill](../README.md#只想纠正一个判断) | 有明确使用条件，能举出一个会改变答案的反例 |
| 跨阶段的顺序与停止条件 | [Playbook](../skills/seven-mode/playbooks) | 前一步产物决定下一步是否成立 |
| 具体做法、判断过程与示例 | 各入口的 `references/` | 由最常维护该做法的入口保存，其他入口直接链接到文件 |
| 可替换的角色及强度偏好 | [Profile](../profiles/example.yaml) | 用户主动提供，按角色取值，不参与调用权限判断 |

`seven-mode` 保存入口和 6 个 Playbook。12 个专业 Skill 和 11 个原则 Skill 均可从普通会话直接使用。专业入口直接读取同级目录下适用的正文或章节。把 `seven-mode` 从阅读路径移除后，其他入口仍能取得相同的判断依据。分发单位仍是整套集合。

例如 [codebase-design](../skills/codebase-design/SKILL.md) 可以独立比较调用方负担，[model-selection](../skills/model-selection/SKILL.md) 可以只给会话安排。测试输入设计跟随行为测试原则，回归与 TDD 跟随排障，接手方的边界跟随协作。其他入口可以直接引用，复用本身无需新增命令。

## 如何表达判断

入口用“触发条件 → 动作”帮助选择路径。只读范围、授权和停止条件紧跟对应动作。原则写出能改变选择的判断，专业参考资料保留推理过程和反例。流程按执行顺序组织，有分支时指出什么条件决定下一步。

例如，“新旧接口并存”适合放在入口提示迁移路径。判断何时能删除旧接口，还需要知道旧消息有没有排空、回滚时哪些版本会相遇。这些依据留在[迁移流程](../skills/seven-mode/playbooks/migration.md)。原文已经清楚表达判断时直接保留，无需统一句长或格式。

借鉴 [pstack 的原则用法](https://github.com/cursor/plugins/blob/0e62c9820c8b4a4b755e5fd3d7942635298fdd4d/pstack/skills/poteto-mode/SKILL.md)。每个原则入口保留简短的引用约定，让直接调用和专业入口读取时都能遵守。只引用本会话已完整读取且确实影响选择的原则，名称、依据和选择放在一起。明确点名的原则若不适用，解释原因。汇总时同一决定只说一次，原则名称不能代替实际运行记录或缺陷证据。

## 项目知识放在哪里

[Lauren Tan 对三个方法的描述](https://x.com/poteto/status/2137630422595231887)提供了问题划分。下列正文来自本地实践，未引入同名的上游 Skill 文件。

- [项目设计原则](../skills/project-context/references/design-principles.md)从项目已接受的选择中提炼何时取舍、为何取舍。项目决定谁有权重新发起一次分析，通用的 [Safe Replay](../skills/principle-safe-replay/SKILL.md) 帮助判断先前操作的影响及重试条件。
- [项目目标](../skills/project-goals/SKILL.md)定义用户结果与子系统贡献。成功构建镜像无法单独证明目标主机可用。目标可以是可观察的行为，不强制引入数值指标。
- [实证研究](../skills/research/references/empirical-research.md)用上述目标和约束比较现状与提议。已经有足够依据时直接给出结论，仍有分歧时才选择能改变决定的最小检查。

项目专属事实由已有规范、设计或 ADR 维护。没有授权时只提建议，不要求创建资料或改变验收标准。已定稿的项目目标可以直接沿用。

## 哪些判断放在一起

- 定需求和边界时，[核对契约](../skills/principle-respect-the-contract/SKILL.md)，[保留决策依据](../skills/principle-preserve-decisions/SKILL.md)。反复修订仍不奏效时，[检验共同前提](../skills/principle-challenge-the-premise/SKILL.md)。
- 排障时找[第一次错误](../skills/principle-fix-root-causes/SKILL.md)。若问题来自重复状态或泄漏的责任，先看[领域建模](../skills/principle-model-the-domain/SKILL.md)和[额外复杂度的收益](../skills/principle-justify-complexity/SKILL.md)，有边界争议再读 [codebase-design](../skills/codebase-design/SKILL.md)。
- 调整接口时[追踪调用方](../skills/principle-trace-consumers/SKILL.md)，重试或重新派发前[确认先前操作的结果](../skills/principle-safe-replay/SKILL.md)，跨阶段工作按[可验证结果](../skills/principle-sequence-verifiable-units/SKILL.md)排序。
- 检查用例时[判断它保护的行为](../skills/principle-test-behavior/SKILL.md)。选择回归位置、枚举或生成输入、实际交互时读 [test-design](../skills/principle-test-behavior/references/test-design.md)。判断已有证据是否可用时看[证据与结论](../skills/principle-match-evidence/SKILL.md)。

例如，回调到达晚于取消时，设计需要定义哪个事件生效，排障需要查清谁覆盖了状态，评审需要验证这个顺序是否可达。三者可以共用一个反例。只有涉及组合爆炸且存在可靠性质时，才值得考虑生成式测试。对真实操作的疑问也可以只走一次用户路径。

## `seven-mode` 如何协作

[seven-mode](../skills/seven-mode/SKILL.md) 从当前目标和授权范围出发。一个判断能解决的问题直接看原则或参考资料。需要完成一个专业阶段时，按链接读取相应 `SKILL.md`，带回结论、证据和未决问题。只有顺序会改变结果时才读对应流程。

例如，`$seven-mode 评审这套 Skill` 按 [skill-dev](../skills/skill-dev/SKILL.md) 审查指令，评审导出器代码则按 [tech-review](../skills/tech-review/SKILL.md) 检查软件行为。直接点名 `$tech-review` 时，读取 [证据判断](../skills/principle-match-evidence/SKILL.md) 不会启动 `seven-mode`。

| 触发条件 | 流程 | 决定何时停止的证据 |
| --- | --- | --- |
| 新增行为 | [功能开发](../skills/seven-mode/playbooks/feature.md) | 串联后的用户结果 |
| 已知故障 | [修复](../skills/seven-mode/playbooks/bug-fix.md) | 原始故障与相邻合法路径 |
| 行为保持 | [重构](../skills/seven-mode/playbooks/refactoring.md) | 重构前后可观察行为与实际减少的负担 |
| 表达形式切换 | [迁移](../skills/seven-mode/playbooks/migration.md) | 可能共存的版本、仍需读取的旧数据和回滚条件 |
| 核实软件评审意见并按授权修复 | [评审与修订](../skills/seven-mode/playbooks/review-and-fix.md) | 逐项裁决与被影响的验收依据 |
| 中断或交接 | [接续](../skills/seven-mode/playbooks/resume.md) | 仍有效的证据与第一个未满足的依赖 |

已定稿可以直接实施。只要求设计、审查或计划时止于对应交付物。用户要求拆分或重排时才进入计划流程，要求协调时才使用协作流程。模型分配建议见[模型选择](../skills/model-selection/SKILL.md)，任务交付范围见[接手方说明](../skills/collaborate/references/worker.md)。读取指引不会授权派发、提交或发布。

## 维护和分发

1. 在判断发生的位置链接资料，路径相对于当前文件。整套 `skills/` 内只保留一份正文，跨目录可直接引用。入口说明何时需要它，资料保留判断理由和反例。
2. [方法映射](../provenance/method-map.json)指向正文所在文件，在所属目录保留对应来源和许可。完全源自本地实践的内容在映射里写 `"origin": "local"` 和 `"sources": []`，用 `decision` 说明判断依据。混合改编保留上游来源并注明本地取舍。增改上游材料时更新[版本记录](../provenance/sources.lock.json)。离线校验检查记录格式、映射和来源链接，不会联网重算哈希。
3. 用 `python tooling/validate.py --full` 检查全套入口、调用策略、引用和来源。Claude Code 导出先校验源目录，在临时位置转换全部入口后检查整个集合，成功后再交付新目录。宿主安装、配置与发布单独处理。
