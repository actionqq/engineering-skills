# Engineering Skills v0.5

为软件工程任务提供可单独使用的专业方法。日常编码、局部重构、补测、简单计划和常规文档可以直接交给模型。没有统一调度入口，也没有必须依次执行的阶段。指令使用英文，交付语言跟随用户。

## 选哪个入口

“按需”表示可以点名调用，也允许宿主根据描述自动选择。“显式”表示只在用户点名时启动。调用 Skill 本身不授予写文件、派发代理、提交或发布的权限。

| 入口 | 调用 | 适用任务 | 主要参考 |
| --- | --- | --- | --- |
| [tech-design](skills/tech-design/SKILL.md) | 按需 | 澄清需求，设计领域模型与接口，优化架构，评估反馈并修订方案 | Matt Pocock、pstack、Superpowers、BMAD、Addy Osmani |
| [work-plan](skills/work-plan/SKILL.md) | 显式 | 判断是否需要拆分任务，安排依赖与验收，规划迁移，接续或重排已有计划 | Matt Pocock、Superpowers、BMAD、GSD、pstack、Addy Osmani、Planning with Files |
| [collaborate](skills/collaborate/SKILL.md) | 显式 | 分工与集成、方案比较、独立评审、跨 Bot 交接 | pstack、Planning with Files、Superpowers、GSD、Addy Osmani、Matt Pocock |
| [diagnose](skills/diagnose/SKILL.md) | 按需 | 追踪故障根因、复现间歇性问题、调查回归和修复失败，验证已授权的修复 | Matt Pocock、Superpowers、pstack |
| [tech-review](skills/tech-review/SKILL.md) | 按需 | 评审设计、代码和测试，核实争议，复审修订与整体结果 | BMAD、Superpowers、Matt Pocock、Addy Osmani、pstack |
| [research](skills/research/SKILL.md) | 按需 | 核实有争议的工程事实、历史决策、版本差异和性能结论 | Matt Pocock、pstack、Addy Osmani |
| [prototype](skills/prototype/SKILL.md) | 按需 | 用可操作的界面、状态模拟或技术实验验证方案 | Matt Pocock、pstack、Anthropic |
| [project-context](skills/project-context/SKILL.md) | 按需 | 制定、审核、验证和维护项目规范，维护项目指令、术语与决策，复盘重复失误 | BMAD、Addy Osmani、Matt Pocock、OpenSpec、pstack |
| [skill-dev](skills/skill-dev/SKILL.md) | 显式 | 开发、审查、精简和评估 Skill，复核上游方法 | Matt Pocock、Anthropic、pstack、Superpowers |

例如，查清某版本是否支持流式读取用 `research`，实做一个可重放的验证程序用 `prototype`，结合项目约束决定是否换库用 `tech-design`。已有明确结论时即可直接实施。

询问报错含义、常见原因或已有证据足以解释的现象时，直接回答即可。即使问题反复出现，也要看用户是否需要追查具体故障。

## 设计与评审如何衔接

用 `$tech-design 评估这批意见并修订设计` 时，先核实问题、后果和建议方案。多个评审者同意加锁，也要查明是否真的存在重复写入，以及现有机制能否解决。已接受的取舍有新证据或约束变化时再重开。

多轮修订时，[在原处更新决策](skills/tech-design/references/decisions.md)，合并重复表述，保留关键理由、约束和依据。[设计评审](skills/tech-review/references/design.md)同时检查遗漏与冗余，避免删掉会改变实施或验收判断的限定条件。

首次评审覆盖约定范围，集中报告有证据的问题。用 `$tech-review 复核上轮问题` 时，逐项说明处理结果和依据，包括非阻塞项。只要求复核某项时，检查该项及修订引入的影响，结论限于该范围。

修订完成后，[最终完整评审](skills/tech-review/references/re-review.md)回到原始需求，重读完整设计或检查从原始基线到当前的全部相关改动。首轮完整评审直接通过即可结束，局部小改可以合并复核与终审。终审发现的问题集中处理，修复后定向复核。若变更或新证据使整体结论失效，或用户明确要求，再做完整评审。

[代码评审](skills/tech-review/references/code.md)按评审路径查阅适用的项目规范，涵盖用户指定规则、仓库级要求、目录规则及其引用，测试和复审也适用。分别说明规范符合性和需求实现情况，违规时引用条款和代码位置。找不到规范、无法读取或规范冲突时说明核查边界。

## 制定、审核、验证和维护项目规范

用 [project-context](skills/project-context/references/standards.md) 判断项目规范能否指导今后的开发。设计某个具体页面用 `tech-design`，检查这个页面是否符合现有规范用 `tech-review`。

完整审核覆盖约定范围内的全部规范。可以用源码、配置和手册核实影响结论的疑点，发现独立问题时单列说明，无需连带审查整份参考材料。

- “结合现有覆盖率和 CI 配置制定质量标准，说明哪些指标适合阻断合并，哪些先观察。”
- “完整审核 DESIGN.md 和前端规范，看看照做会不会影响实际操作，只报告问题。”
- “按现有规范推演一个新列表，看看权限不同的行能否保持统一的操作分组。”
- “更新导入规范，明确哪些场景允许部分成功，保留仍需整批回滚的例外。”

例如，CI 能拦住手工修改生成文件的提交，开发者仍需要知道怎样重新生成文件。精简入口提示时，保留必要命令和依据。废止规范时，说明原约束为何失效、由什么替代，以及存量实现如何过渡。

要检查开发时能否找到这些规则，可用 `$project-context 从仓库根目录核查前后端规范的读取路径和验证命令`，参见[项目指令](skills/project-context/references/instructions.md)。

安装本集合不会自动改写项目。项目指令生效后，关键约束随宿主加载，详细规范按路径、文件类型或任务读取。比如写数据库迁移时先查事务边界和执行顺序，修改界面文案时无需读取这份规范。可机械判断的规则优先用类型、测试、Lint 或 CI 验证。

## 制定和接续计划

`$work-plan 看看是否需要拆任务，需要就直接拆`。已有设计足以让一个 Bot 连续完成开发和验收时，可以直接建议按设计实施。需要分阶段交付、跨会话接续或独立分工时，优先复用设计中已有的拆分。默认在对话中列出每项成果、前置依赖和验收方式，用户或项目要求时再写计划文件。

`$work-plan 根据设计拆分 CSV 导出与预览，说明哪些能并行、最后怎么验收`。设计中已有空值和空字符串的样例，直接引用即可。若双方可能采用互不兼容的编码方式，先[明确共享约定](skills/work-plan/references/implementation-plan.md)，再并行开发，最终用真实导出内容验证预览。

同一份计划可以由一个 Bot 顺序执行，也可以交给 `$collaborate` 分派和集成。只要求规划时不启动执行。中断或需求变化后，可用 `$work-plan 对照当前改动更新 plan.md，保留已验收结果，标出需要重验的任务和下一步`。[接续与重排](skills/work-plan/references/replan.md)复用原计划，无需另建进度文件。

## 单独工作与协作

**单 Bot** 可以直接完成任务。即使任务涉及设计、编码和验证，也无需登记任务、撰写交接或维护状态文件。

**协作时**，有计划就复用，没有计划也能直接分派或交接。按交付目标选择汇总方式。与其他 Skill 组合时，把关键判断依据和验证要求写进任务说明，让没有安装该 Skill 的接手者也能执行。

- `$collaborate 按现有计划分派 API 和预览任务，最后联调`。逐项确认交付物，再验证组合后的行为。获授权的负责人将结果、证据和下一步或阻塞点写回原计划，未联调时保留该项待验。
- `$collaborate 并行寻找最小复现，首个通过即可`。验证原始故障特征后即可收尾，说明仍在执行的任务，隔离后续写入。
- `$collaborate 用 $tech-design 让三个 Agent 独立设计支付重试方案，比较后给出建议`。按同一组约束[比较候选方案](skills/collaborate/references/candidates.md)，说明取舍。
- `$collaborate 用 $tech-review 让两个 Agent 独立评审当前未提交改动，只报告问题`。逐项[核实并合并发现](skills/collaborate/references/review.md)，保留只有一人发现的真实问题。

**选择协作方式**时，遵循用户对环境、Agent 或模型的指定。优先用当前环境已有且获授权的能力分派任务、隔离工作区、接收结果，跨模型协作也一样。缺少某项能力时再用其他获授权的通道补足。`$collaborate` 不依赖特定调度工具。允许并行本身不代表允许向其他服务商传递项目内容。

例如，预览任务已有 Agent 在做，补充空值样例时就沿用原任务和会话。若要第二份独立评审，另用未见过首份结论的上下文。代码任务的[交接说明](skills/collaborate/references/standards.md)包含适用约束、规范位置和验证要求。即使环境已显示任务完成，汇总人仍要核实交付物和组合后的行为。

**文件交接**适用于明确要求交接文件，或现有通道无法联系接手者、留存必要上下文的情况。写入文件不会自动通知接手者。以下是 [CSV 导出示例](skills/collaborate/references/files.md)。

1. 协调者接到 `$collaborate 将 CSV 导出和预览分给两个 Bot，在项目中准备交接材料`。复用已有计划，或在授权范围内写入 `.scratch/export/brief.md`，明确版本、共同样例、写入边界及各自的返回位置。
2. 分别告诉接手方读取该文件并执行指定任务。API 和 UI 各自返回改动位置及验证结果，只有协调者维护共享决定。
3. 协调者检查交付物是否可见、任务版本是否一致，再用实际导出内容验证预览。不同检出目录之间需要传递未提交内容和任务文件，单独提供提交号可能遗漏这些内容。

## 取用

每个目录可独立复制，保留整个目录及第三方声明。先检查同名来源，特别是 `research` 和 `prototype`。从旧版升级时，核实并保留本地修改，移出旧的 `implement`、`tech-writing`、`repo-hardening` 和 `frontend-prototype` 入口。重复问题复盘可用 `project-context`，界面原型可用 `prototype`。

- **Codex** 直接取用 [skills](skills) 下需要的目录，例如 `$work-plan 拆解迁移步骤，只给计划`。显式策略使用 [agents/openai.yaml](https://developers.openai.com/codex/skills/)。
- **Claude Code** 先用以下命令导出到一个新目录，再取用其中所需目录。导出时为显式入口注入 [disable-model-invocation](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)，例如用 `/work-plan` 调用。直接复制 Codex 源目录到 Claude Code 会缺少这项控制。

```bash
python3 tooling/export_claude.py ../engineering-skills-claude
```

命令不安装任何 Skill，也不覆盖已有目录。其他宿主需核实各自的显式调用机制。[manifest.json](manifest.json) 记录预期策略，运行时不依赖该文件。

## 方法与验证

`$skill-dev 整体审查这套 Skill，说明哪些指令可以精简，哪些必须保留，先不改文件`。审查时逐条核对模型和工具已覆盖的行为，保留影响判断的理由、例外和反例。跨 Skill 合并重复内容前，确认单独安装时仍能读到必要指引。

v0.5 从上游原始材料重新选取方法。保留 pstack 专项正文时移除独立入口元数据，其中内部 API 迁移调整了标题层级，并补充混合部署的适用边界。协作另保留 pstack 的 `swarm`、`arena`、`interrogate` 和直接验证成果的原文选段。设计与评审另保留 Matt Pocock、Superpowers、BMAD 和 Addy Osmani 的原文选段，按任务适配调用条件、协作和收尾方式。

[故障诊断](skills/diagnose/SKILL.md)保留 pstack 对异常状态的判断、Matt Pocock 的复现判据和 Superpowers 的追踪方法。[回归测试](skills/diagnose/references/tdd.md)仅在测试可选且不适合新增时允许改用替代验证。用户或项目要求的测试无法完成时，需说明缺口。

[方法映射](provenance/method-map.json) 说明取舍，[来源锁定](provenance/sources.lock.json) 以仓库和文件路径记录版本、原文件 SHA-256 与阅读范围。每个包的 `THIRD_PARTY_NOTICES.md` 保留固定链接与许可。

维护检查使用 Python 3.12 和 PyYAML。Skill 运行本身无需安装这些依赖。

```bash
python -m pip install -r tooling/requirements.txt
python tooling/validate.py --full
python -B -m unittest discover -s tooling -v
```

默认校验入口、调用配置和本地引用，`--full` 另查来源映射和声明，均不联网。静态通过只说明包和记录一致。实际收益要在同模型、同项目快照、同权限下对照无 Skill 的真实任务，同时观察相邻任务是否误触发。详见[评估方法](skills/skill-dev/references/evaluation.md)。
