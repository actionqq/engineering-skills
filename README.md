# Engineering Skills v0.6

整套安装，24 个 Skill 全部显式调用。12 个专业入口交付具体结果，11 个原则入口可以随时点名纠偏，`seven-mode` 负责跨阶段衔接。日常编码、局部重构、补测、简单计划和常规文档可以直接交给模型，沿用项目规则。指令使用英文，交付语言跟随用户。

## 日常开发怎么选

**这轮希望模型做到哪一步？** 改法已经明确，直接说要改什么。只查原因、出方案或做评审，点名对应 Skill。只想质疑一个判断，可以中途点名[一条原则](#只想纠正一个判断)。需要模型接手已有工作、衔接几个阶段时，用 [seven-mode](#什么时候用-seven-mode)。

以下示例用 Codex 的 `$`，Claude Code 换成 `/` 即可。调用 Skill 本身不授予写文件、派发代理、提交或发布的权限。

例如，列表操作的位置已经定了，直接说「按现有列表规范调整操作列。权限过滤后，『更多』只剩一项也留在菜单里，没有可见项再隐藏菜单」。如果要讨论这条规则是否适用于所有列表，再用 `$project-context`。

同一个故障也可以有不同的问法。假设重新分析时，只有确认会话失效才允许清空会话 ID，工作流不存在也可能返回 404。

| 这轮要什么 | 可以直接这样说 |
| --- | --- |
| 查原因 | `$diagnose 重新分析收到 404 后会话 ID 被清空了。沿错误响应查到状态回写，看看这次到底是哪种 404。先不改。` |
| 决定交互 | `$tech-design 会话失效后，自动重发和等用户再次点击各有什么影响？结合用户已编辑的结论和重复提交风险，给个建议。` |
| 只判断测试价值 | `$principle-test-behavior 如果把处理逻辑改成遇到任何 404 都清会话，现有哪条测试会失败？先别补测试。` |
| 新会话独立评审 | `$tech-review 对照定稿设计，完整评审「重新分析」的未提交改动，含未跟踪文件。测试输出已附，请核实它能证明什么。只评审。` |
| 按评审结果修复 | `$seven-mode 按已确认的评审意见，只修工作流不存在时误清会话的问题。验证两种 404，再完整复审所有未提交改动。其他问题只报告。` |

每行都可以单独使用。问题已确认并决定修复，就直接用最后一行。要独立评审，给新会话原始需求、改动范围和能核对的运行记录，先不提供上一轮的评审结论。

## 选哪个入口

| 入口 | 适用任务 | 主要参考 |
| --- | --- | --- |
| [seven-mode](skills/seven-mode/SKILL.md) | 串联已有设计、实施、验证和接续 | pstack、Matt Pocock |
| [project-goals](skills/project-goals/SKILL.md) | 确定项目或子系统怎样算成功，评估当前结果和目标冲突 | 本地实践 |
| [codebase-design](skills/codebase-design/SKILL.md) | 用同一个调用方任务比较模块职责、接口和迁移成本 | Matt Pocock、pstack |
| [model-selection](skills/model-selection/SKILL.md) | 建议角色、模型、推理强度和会话安排，止于建议 | pstack、Matt Pocock |
| [tech-design](skills/tech-design/SKILL.md) | 澄清需求，设计领域模型与接口，优化架构，评估反馈并修订方案 | Matt Pocock、pstack、Superpowers、BMAD、Addy Osmani |
| [work-plan](skills/work-plan/SKILL.md) | 判断是否需要拆分任务，安排依赖与验收，规划迁移，接续或重排已有计划 | Matt Pocock、Superpowers、BMAD、GSD、pstack、Addy Osmani、Planning with Files |
| [collaborate](skills/collaborate/SKILL.md) | 分工与集成、方案比较、独立评审、跨 Bot 交接 | pstack、Planning with Files、Superpowers、GSD、Addy Osmani、Matt Pocock |
| [diagnose](skills/diagnose/SKILL.md) | 追踪故障根因、复现间歇性问题、调查回归和修复失败，验证已授权的修复 | Matt Pocock、Superpowers、pstack |
| [tech-review](skills/tech-review/SKILL.md) | 评审设计、代码和测试，核实争议，复审修订与整体结果 | BMAD、Superpowers、Matt Pocock、Addy Osmani、pstack |
| [research](skills/research/SKILL.md) | 核实工程事实、历史决策、版本差异和性能结论，依据项目目标和证据判断新提议是否值得采纳 | Matt Pocock、pstack、Addy Osmani |
| [prototype](skills/prototype/SKILL.md) | 用可操作的界面、状态模拟或技术实验验证方案 | Matt Pocock、pstack、Anthropic |
| [project-context](skills/project-context/SKILL.md) | 制定、审核、验证和维护项目规范，维护项目指令、术语与决策，复盘重复失误 | BMAD、Addy Osmani、Matt Pocock、OpenSpec、pstack |
| [skill-dev](skills/skill-dev/SKILL.md) | 开发、审查、精简和评估 Skill，复核上游方法 | Matt Pocock、Anthropic、pstack、Superpowers |

例如，查清某版本是否支持流式读取用 `research`，实做一个可重放的验证程序用 `prototype`，结合项目约束决定是否换库用 `tech-design`。已有明确结论时即可直接实施。

询问报错含义、常见原因或已有证据足以解释的现象时，直接回答即可。即使问题反复出现，也要看用户是否需要追查具体故障。

## 只想纠正一个判断

可以在普通会话里直接点名下列原则，也可以在执行中途用它重新检查当前选择。只询问判断时止于答复，沿用原有的修改权限和范围。

| 原则入口 | 适合追问的问题 |
| --- | --- |
| [principle-justify-complexity](skills/principle-justify-complexity/SKILL.md) | 新加的适配层消除了谁的什么负担？ |
| [principle-match-evidence](skills/principle-match-evidence/SKILL.md) | 这次能复用哪份运行结果？什么仍待验证？ |
| [principle-test-behavior](skills/principle-test-behavior/SKILL.md) | 哪种错误实现还能通过现有测试？ |
| [principle-challenge-the-premise](skills/principle-challenge-the-premise/SKILL.md) | 几次修复都失败了，共同假设是否成立？ |
| [principle-fix-root-causes](skills/principle-fix-root-causes/SKILL.md) | 应该处理合法空值，还是追查谁丢失了必需数据？ |
| [principle-model-the-domain](skills/principle-model-the-domain/SKILL.md) | 哪种表示能消除矛盾状态？ |
| [principle-preserve-decisions](skills/principle-preserve-decisions/SKILL.md) | 精简后丢了哪条例外或决定性依据？ |
| [principle-respect-the-contract](skills/principle-respect-the-contract/SKILL.md) | 新限制有什么依据，谁会失去原有能力？ |
| [principle-safe-replay](skills/principle-safe-replay/SKILL.md) | 上次提交超时后，是否允许且能够安全重试？ |
| [principle-sequence-verifiable-units](skills/principle-sequence-verifiable-units/SKILL.md) | 哪项结果能解除依赖，哪些工作可以独立继续？ |
| [principle-trace-consumers](skills/principle-trace-consumers/SKILL.md) | 哪些调用方、存量记录或延迟消息仍依赖旧行为？ |

例如 `$principle-test-behavior 看看是否需要补一条过滤测试，只给判断`。只有在本会话读过完整原则且它影响了选择时，才在决定旁写一次名称和依据。示例答复如下。

> **Test Behavior** — 现有数据里其他用户的记录恰好都已归档，去掉用户过滤也会通过。建议在原用例加入其他用户的未归档记录。

没有对应取舍就省略，用户指定的输出格式优先。明确点名的原则不适用时，说明缺少哪个条件。

## 什么时候用 `seven-mode`

**一个专业入口能完成整件事，就直接用它。** 例如「保存后显示旧值」，用 `$diagnose` 可以从写入追到回读和页面更新，得到授权后也能修复并验证。只想判断修复能否挡住迟到的响应，用 `$tech-review`。这两个入口都能自行读取相关原则，无需先启动 `seven-mode`。

例如，把离线安装包上传合并为一个入口，设计已经定稿。根据希望交付的结果，选下面一种问法。

- **只拆计划**。`$work-plan 按定稿设计拆分上传、替换和移除安装包的实施单元，列出依赖和验收条件。先不实施。`
- **按计划接着做**。`$seven-mode 对照定稿、plan.md 和当前改动，从第一个未完成的单元继续实施，更新计划。做到本机验收为止，不连数据库和远端主机。`
- **只核对验收结论**。`$principle-match-evidence 现有记录包括上传测试和本机镜像构建日志。哪些验收项可以确认？能证明目标主机上的服务能启动吗？`

第二种请求里，`seven-mode` 要判断从哪里继续。假设上传测试记录仍适用，替换和移除还没验，就接着检查这两个操作。若后续步骤要求目标主机启动成功，本机构建通过仍不足以放行。保留该项待验，继续做不依赖它的本地工作。

其他常见用法如下。

- `$seven-mode 按定稿设计实现导出和预览，沿用已有样例，做到本机验收为止`。先确认双方对空值的解释，再用真实导出结果检查预览。已有设计和样例可以直接用。
- `$seven-mode 继续上次的迁移，先告诉我哪些步骤仍然有效，暂不执行`。核对当前产物、消费者和上次证据，止于接续判断。上次提交超时时，先查远端是否已受理或能否安全重试，计划未打勾不能证明请求未生效。
- `$model-selection 按我提供的 profiles/example.yaml 建议设计、实现和独立评审的模型与会话，只给建议`。也可以在 `seven-mode` 中提出同一请求。提供[偏好文件](profiles/example.yaml)或其可访问路径。可以在本仓库复制为 Git 忽略的 `profiles/local.yaml` 后自行调整。偏好文件放在安装目录之外，使用时另行提供。

模型和推理强度是可选偏好。当前请求优先，未指定偏好时可沿用当前模型。需要独立判断时另开未看到先前结论的上下文，保留原始需求、定稿决定、目标快照和原始证据。示例不代表模型排名，不会自动加载、切换模型、派发或修改宿主设置。

## 项目要达到什么结果

- `$project-goals 镜像构建成功能否代表用户环境可用？` 对照目标主机的实际工作负载和既有环境的恢复要求。区分已承诺的结果、候选指标和缺失的观测。
- `$project-context 从已确认的设计提炼失败恢复原则`。保留[适用条件和反例](skills/project-context/references/design-principles.md)，在项目里维护由谁决定重新发起操作。
- `$research 统一自动重试能否改善分析成功率？` [对照现状和候选方案](skills/research/references/empirical-research.md)，按用户提交统计完成结果和重复副作用。已受理的超时与确定未执行的失败需要分开判断。

三个入口都能单独使用。已有结论足以实施就沿用，只有决定所需的事实仍不明确时才考虑授权范围内的实验。

## 什么时候补测试，什么时候重跑

### 现有测试漏掉了什么错误？

[判断测试价值](skills/principle-test-behavior/SKILL.md)时，先问哪种错误能逃过现有检查。需要选择回归位置、可靠预期或交互场景时，再读[测试设计](skills/principle-test-behavior/references/test-design.md)。例如关键词已把所有非目标类型过滤掉，删掉类型过滤也能通过。让一条非目标记录命中同一关键词，通常就能加强原用例。一次迁移的旧数据回放也可以只作为当次验收证据。用户要求的测试、项目门禁和指定的 TDD 流程照常执行。

对“未填完整时不提交”这类断言，先看已有测试能否发现所有提交都被拦截的错误。正常提交已经有保护，就无需再配一条用例。

### 新会话可以沿用上次的结果吗？

[验证](skills/principle-match-evidence/SKILL.md)判断一条证据能支持什么结论。[评审](skills/tech-review/SKILL.md)独立核查当前改动是否满足需求、遵守规范、引入回归。完整评审覆盖约定的全部变更。执行多少检查取决于明确门禁和剩余疑点。

- 有记录时，核对相关代码、配置和数据是否仍然匹配。即使版本相同，也要确认目标用例真的执行过。构建成功但选中零条用例，不能证明回归已通过。
- 接手修复时，能核实同一用例因目标故障失败，就可以复用[修复前的失败证据](skills/diagnose/references/tdd.md#prove-the-regression)。新增或修改的回归用例需要在修复前验证。修复后仍要确认用例通过。
- 判断是否引入回归时，[逐项比较基线](skills/principle-match-evidence/SKILL.md#did-this-change-introduce-the-failure)。类型检查前后都报 45 条错误，可能有一条旧错误消失，同时新增一条。即使确认没有新增，要求全部通过的门禁仍未满足。
- 没有可核对的记录时，上次结果未知。调用链足以证明的缺陷可直接报告。依赖运行时顺序的疑点按需定向复现，无法运行时保留缺口。
- 缺少原始需求时，仍可指出能证明的回归，需求是否全部满足则保留待核。

后续会话需要复用结果时，给出接手者能访问的运行记录，或在已有计划、交接说明或回复中摘录关键输出。说明测试对应的版本和相关本地改动、执行命令或操作、影响结论的环境差异及未覆盖项。无需另建台账。

## 设计与评审如何衔接

用 `$tech-design 评估这批意见并修订设计` 时，先核实问题、后果和建议方案。多个评审者同意加锁，也要查明是否真的存在重复写入，以及现有机制能否解决。已接受的取舍有新证据或约束变化时再重开。

架构优化或架构评审时，用[同一个调用方任务](skills/codebase-design/SKILL.md)比较边界调整前后的负担。局部改名无需展开架构分析。

多轮修订时，[在原处更新决策](skills/tech-design/references/decisions.md)，合并重复表述，保留关键理由、约束和依据。[设计评审](skills/tech-review/references/design.md)同时检查遗漏与冗余，避免删掉会改变实施或验收判断的限定条件。

完整评审检查约定的全部内容。报告先给结论，按影响列出问题，同一根因只讲一次，保留位置、关键证据、后果和最小修正建议。复杂取舍再展开反例和理由。无需重复已解决的问题、未变的设计和检查过程。没有发现问题时直接说明，末尾交代影响判断的验证缺口。

用 `$tech-review 复核上轮问题` 时，逐项简述裁决和依据，包括非阻塞项、部分成立、不成立和证据不足的意见。只要求核实时给出裁决后停止。只复核某项时，检查该项及修订引入的影响，结论限于该范围。要求重新完整评审时，即使能复用测试结果，也要重新形成结论。

用 `$seven-mode 只修这三个问题，修完完整评审所有未提交改动` 时，[修改和复审各有范围](skills/seven-mode/playbooks/review-and-fix.md)。只改前三处，随后评审全部未提交改动，新发现的问题只报告。

修订完成后，[最终完整评审](skills/tech-review/references/re-review.md)回到原始需求，重读完整设计或检查从原始基线到当前的全部相关改动。首轮完整评审直接通过即可结束，局部小改可以合并复核与终审。终审发现的问题集中处理，修复后定向复核。若变更或新证据使整体结论失效，或用户明确要求，再做完整评审。

重新评审沿用约定的验收条件。新发现的反例能证明违反原契约时，即使上轮漏报也要指出。已满足验收条件就明确通过，可选建议不触发下一轮修复。

[完整代码评审](skills/tech-review/references/code.md)先确定比较范围。评审功能分支引入的改动，从共同祖先看该分支。比较两个指定快照，直接比较两端。评审当前未提交改动，覆盖相关的暂存、未暂存和新增文件。

按路径查阅用户指定规则、仓库级要求、目录规则及其必要引用，分别说明规范符合性和需求实现情况。违规时引用条款和代码位置。找不到规范、无法读取或规范冲突时说明核查边界。

局部检查遵守项目强制要求，只追查会影响裁决的规则和调用关系。例如核对中英文占位符时，先比较两份文案和调用参数，插值配置可能改变解释时再查配置。只评测试时关注它保护的行为和适用的测试规范。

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

例如，预览任务已有 Agent 在做，补充空值样例时就沿用原任务和会话。若要第二份独立评审，另用未见过首份结论的上下文。代码任务的[交接说明](skills/collaborate/references/standards.md)包含适用约束、规范位置和验证要求。汇总时，导出与预览分别通过仍可能漏掉格式差异。已有匹配的真实导出与预览联测结果时可以直接复用。

**文件交接**适用于明确要求交接文件，或现有通道无法联系接手者、留存必要上下文的情况。写入文件不会自动通知接手者。以下是 [CSV 导出示例](skills/collaborate/references/files.md)。

1. 协调者接到 `$collaborate 将 CSV 导出和预览分给两个 Bot，在项目中准备交接材料`。复用已有计划，或在授权范围内写入 `.scratch/export/brief.md`，明确版本、共同样例、写入边界及各自的返回位置。
2. 分别告诉接手方读取该文件并执行指定任务。API 和 UI 各自返回改动位置及验证结果，只有协调者维护共享决定。
3. 协调者检查交付物是否可见、任务版本是否一致，再用实际导出内容验证预览。不同检出目录之间需要传递未提交内容和任务文件，单独提供提交号可能遗漏这些内容。

## 取用

将同一版本的 24 个目录并排放在宿主的 Skills 目录中，保留相对路径和第三方声明。升级时先核对同名来源和本地修改，尤其是 `research`、`prototype` 和 `codebase-design`，只替换本集合的目录，保留其他 Skill。用过 v0.6 早期版本的用户需移出旧的 `engineering-mode` 目录，避免新旧入口共存。

从 10 个入口的 v0.6 升级时，按 [manifest.json](manifest.json) 同步更新整套目录。只追加新入口会留下指向旧位置的引用。

从更早版本升级时，核实后移出旧的 `implement`、`tech-writing`、`repo-hardening` 和 `frontend-prototype` 入口。重复问题复盘可用 `project-context`，界面原型可用 `prototype`。

- **Codex** 使用 [skills](skills) 下全部 24 个目录，例如 `$work-plan 拆解迁移步骤，只给计划`。各目录的 [agents/openai.yaml](https://developers.openai.com/codex/skills/) 设置 `allow_implicit_invocation: false`。
- **Claude Code** 用以下命令导出到一个新目录，再取用其中全部 24 个目录。导出时为每个入口注入 [disable-model-invocation](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)，例如用 `/work-plan` 调用。直接复制 Codex 源目录到 Claude Code 会缺少这项控制。

```bash
uv run --python 3.12 --with-requirements tooling/requirements.txt python -B tooling/export_claude.py ../engineering-skills-claude
```

导出需要 PyYAML，上面的命令用 uv 提供依赖。也可以在 Python 3.12 虚拟环境中执行 `python -m pip install -r tooling/requirements.txt`，再执行 `python tooling/export_claude.py ../engineering-skills-claude`。导出不会安装 Skill 或覆盖已有目录。其他宿主需核实各自的显式调用机制。[manifest.json](manifest.json) 记录预期策略，运行时不依赖该文件。

## 方法与验证

`$skill-dev 整体审查这套 Skill，说明哪些指令可以精简，哪些必须保留，先不改文件`。评估指令、触发、上游取舍和模型收益时显式调用 `skill-dev`。评审同一仓库里的 Python 导出器实现或测试时用 `tech-review`。

审查时逐条核对模型和工具已覆盖的行为，保留影响判断的理由、例外和反例。跨 Skill 合并重复内容前，确认每个使用方都能在做决定前读到必要指引。能举出两条指令在同一场景下要求相反动作，可以直接指出冲突。猜测模型会误读某条指令则需要试用验证，没有明确收益时可以建议保留现状。

[结构与维护](docs/architecture.md)说明 24 个入口的分工，以及 6 份任务流程和专业参考资料的归属。参考 pstack 的按需阅读和角色偏好、Matt Pocock 的调用边界和模块设计方法。公共判断只维护一份，各入口在需要时用相对链接读取。

[方法映射](provenance/method-map.json) 说明取舍，[来源锁定](provenance/sources.lock.json) 以仓库和文件路径记录版本、原文件 SHA-256 与阅读范围。每个包的 `THIRD_PARTY_NOTICES.md` 保留固定链接与许可。

维护检查使用 Python 3.12 和 PyYAML。Skill 运行本身无需安装这些依赖。

```bash
python -m pip install -r tooling/requirements.txt
python tooling/validate.py --full
python -B -m unittest discover -s tooling -v
```

默认校验 `skills/` 内的入口、调用配置、本地链接与可达性。同文件和跨目录的章节链接会核对目标 Markdown 文件中的 `#` 式标题，忽略围栏代码块内的示例。`--full` 另查来源映射和声明，均不联网。静态通过只说明包和记录一致。实际收益要在同模型、同项目快照、同权限下对照无 Skill 的真实任务，同时观察相邻任务是否误触发。参见[场景对照](evals/README.md)和[评估方法](skills/skill-dev/references/evaluation.md)。
