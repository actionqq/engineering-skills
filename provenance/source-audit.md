# 来源复核与改进记录

日期：2026-09-20。结论：九个入口仍合理，方法需要补强；不增加入口，不改已确定的决策／实施／验证状态规范。本次检查的是固定版本的融合完整性，不是追踪上游最新版本，也不宣称已经证明效果等价。

## 核对范围与证据

逐项核对九个入口及本地参考，沿方法映射复核承担方法依据的上游正文及相关资源。原有 75 个锁定文件重新获取后 SHA-256 全部匹配；沿 `codebase-design` 的对外接口引用补入 5 个文件，当前 80 个文件均校验一致。[逐文件记录](source-audit.json)、[固定版本与阅读范围](sources.lock.json)。仅抓取的材料继续标记 fetched-only，OpenSpec 与 Spec Kit 的使用仍限定为选段，不把它们当作已经全面评价的框架。

### 九个入口的判断

| 入口 | 核对重点与结论 |
|---|---|
| tech-design | 需求依赖、主动领域建模、指定技术尽调、模块深度、备选接口及结构方法保留；缺少独立演进的对外接口和运行故障模型，本轮补齐 |
| research | 证据等级、版本时效、冲突与不可访问来源处理已保留；本轮未发现需要新增流程的缺口 |
| work-plan | 待决问题与实施任务分开、依赖和迁移顺序保留；不把源文中的固定会话长度或 tracker 当成通用要求 |
| prototype | UI 与逻辑实验分开，结论依赖真实边界；保留必要断言，不照搬原型禁止测试的绝对规则 |
| implement | 行为切片、独立预期、依赖保真度和失败语义重构已保留；补入数据迁移恢复与最终行为自审 |
| diagnose | 复现、时序控制、因果回溯已保留；来源映射声称保留二分而正文缺失，本轮补回，并区分无法测试与目标失败 |
| tech-review | 架构、设计、代码模式和完整 WIP 证据范围已保留；默认只读、独立分析和复核语义清楚，未扩大到强制多个代理 |
| handover | 当前状态、用户约束、源文件、WIP 和下一步可恢复信息已保留；交接不能代替正式设计与状态维护 |
| skill-dev | 条件引用、来源许可、原始输入隔离、公平基线及评价证据边界已保留；本轮让文档维护和新增方法进入发现题库 |

详细方法到原文、落点、判别用例的映射见 [25 组方法记录](method-map.md)。下列新增内容区分原文融合与综合工程判断。

## 本轮修订

1. **对外接口兼容。** 上游 `codebase-design` 聚焦进程内模块，并将公共、跨团队接口导向 `api-design`。旧融合保留了前者，却没有接住这个分支。新增 [contracts.md](../skills/tech-design/references/contracts.md)，处理真实消费者、缺失与 null、枚举扩展、序列化、重试身份、权限和有界结果。保留明确授权的协调破坏性变更；拒绝上游“规则高于用户要求”以及一律只能追加的绝对化处理。
2. **运行边界与失败恢复。** 新增 [systems.md](../skills/tech-design/references/systems.md)，把架构推理延伸到进程、持久化、异步消息与外部副作用，逐个检查崩溃窗口、重试、取消、过载和恢复证据。这是依据已有依赖与 API 方法进行的综合工程补强，不假称某个上游已提供这一整套流程。
3. **实施中的数据迁移。** 新增 [evolution.md](../skills/implement/references/evolution.md)，融合渐进迁移和真实边界实验，再补入值级不变量、历史错误状态、批处理检查点、并发写入、混合版本与恢复边界。迁移实施不依赖另外安装 plan 或 prototype，也不默认授权生产执行。
4. **二分定位与完成自审。** [reproduction.md](../skills/diagnose/references/reproduction.md) 补回可比较 good/bad 边界、环境失败跳过、候选范围及因果确认；[implement](../skills/implement/SKILL.md) 明确测试之后还须检查实际成功与失败行为，自审不冒充独立评审。
5. **发现与验证定义。** 设计入口 description 明确设计／ADR 维护和接口演进；新增 5 个行为题、18 个发现请求（含此前文档能力的正例与相邻请求）。原有 46 个行为题和 64 个发现请求保持不变。

新增 API 来源仍固定在 citypaul 原有 commit；其来源说明记录了 Addy Osmani 的原始方法，但原始导入 commit 未知。保留该事实和原 MIT 声明，不伪造上游导入链。相关许可已纳入 tech-design 与 implement 的独立目录。

## 有意不扩大什么

没有新增 docs、API、migration、security 或 release 入口：本轮缺口是既有工作中的条件方法，已有清楚的落点。新增独立入口需要独立的用户任务、产物和足够的真实使用证据。专业安全审计、某项认证协议的完整设计、具体云平台发布和性能专项仍需按任务读取权威资料；这套通用工程 Skills 不冒充每个专科的完整手册。

没有照搬上游的自动提交、强制 issue tracker、每个小改动重新审批、固定数量代理／假设、三次修复失败即判架构错误。文档状态继续采用已确认的三个维度；上游约定之间的分歧由本集合明确决策，不堆叠互相冲突的命令。

## 验证与剩余缺口

9 个官方格式检查、集合引用闭包、能力与来源映射、80 个来源哈希以及 5 个新增原始用例导出通过。回填故障输入实际暴露了预期漏行，说明题目有实质判别点（历史记录原存于已移除的 `evals/`）。

这些检查不证明 Skill 带来能力增益。当前最需要补的是 **在新上下文中与默认模型、相关上游进行相同输入的行为比较**，尤其看是否真的读到条件参考、是否避免过度流程、是否正确修复中断回填。当时题库已准备，独立执行与宿主解析未运行；此前作者演练也没有因本轮改稿自动变成新版本通过记录。

## 2026-11-17：增量方法吸收

承接 2026-11-16 的增量审查，使用当时选定的固定版本：Addy Osmani `39b723ceebf81474d0557c1fecd01eddab585563`、Trail of Bits `149d7b21f4067765b82e67029730b42d228ef4b4`。本次重新获取九个方法文件及两份许可，记录原始内容哈希和实际阅读范围；没有重新声称这两个版本是今日最新 HEAD。逐文件范围见 [来源复核记录](source-audit.json) 与 [锁定记录](sources.lock.json)。

| 方法 | 取舍及落点 |
|---|---|
| 代码简化选择 | 在 implement/refactoring 中保留现象、候选动作和行为保留条件；tech-review/code 侧要求具体修复方向、反证和全路径收益。舍弃行数门槛、固定抽象次数、每次全量测试和强制拆 PR。 |
| 属性测试 | 在 implement/testing 中补契约性质、输入生成、独立反例和失败分类。允许普通示例更适合的任务；不照搬统一性质强弱排序、固定样本/时间参数或为测试制造生产接口。 |
| 同根缺陷搜索 | diagnose/tracing 负责因果条件、已知实例校准、渐进搜索、保护逻辑核对及停止条件；repo-hardening 保留选择约束机制所需的搜索方法。舍弃默认全仓、多代理、固定误报阈值、必出 CI 规则及整套报告。 |

这些是方法比较后的本地原创表述，没有复制上游正文、示例、查询模板、脚本或工具流程。独立 Skill 目录保留来源和条款链接：Addy 来源为 MIT；Trail of Bits 来源为 CC BY-SA 4.0，不将其标为 MIT。现有来源锁定不整批升级，已有有效方法不为追版本重写。

轻量指按任务加载和减少无关流程，不是限制字数。核对适用前提、关键判断、反例、失败处置及完成证据；不声明模型收益或跨宿主效果。

## 2026-11-17：方法说明与决策证据

在 `8552f73` 上落实用户确认的三项补充。重点保留关键判断的依据、成功示例及边界，并区分实现机制、历史动机和当前评价；原型部分只完善设计文档承接已有决策的方式。现有同场景方案比较保持不变，没有新增入口、参考文件、固定阶段或模型评估材料。

来源复用 Anthropic skill-creator `34040c9`（本轮选读 115–139、296–304 行）与 Matt to-spec `c55ee46`（全文），重新获取后与已有锁定哈希一致。新增 Cursor pstack why 与其 MIT 许可的 `bf0c7cd` 固定记录，均完整阅读。四份原始内容均核对 Git blob SHA；详细范围见 [复核记录](source-audit.json)。不将固定版本称为今日最新，也不宣称完整评价了上游仓库。

- **说明和例子：** authoring 与 upstream-integration 明确已有能力中的更好解释和方法也可吸收；implement/refactoring 用共享导入规则展示起点、归属变化、收益、行为验证及不宜合并的变体。该例是本地假设场景，没有复制上游示例或声称实际重构已通过。
- **动机证据：** research/evidence 负责问题分类、引入与后续记录查证、提议和采纳区别、记录冲突与缺失处理；tech-writing/style 保留必要的独立表述指导。缓存与队列示例为本地说明，不把可推断的收益写成作者原意，也不把普通机制解释扩成全仓历史调查。
- **原型承接：** tech-design/documentation 与 tech-writing/design-doc 保留能够准确表达决策的片段、来源、前提及采纳状态；区分有意义的例子或选定默认值与随意样例、模拟行为和脚手架，不新增原型阶段或文档要求。

这些说明用于帮助执行者理解和迁移方法；不强制每条指令配例子，不把解释变成弱化约束的理由，不从一次成功归因 Skill 收益。

## 2026-12-01 全量上游同步

从 `main` 的 `181f4a6` 出发，逐项对照 12 个入口，盘点 18 项能力和 48 份本地参考。按任务检查现有指令怎样引导执行者作决定、处理反例及判断完成。九项调整落在已有方法中，另三项经对照后保留。下表中的场景用于说明取舍，均为静态推演。

| 入口和本地落点 | 用来检验方法的问题 | 本轮取舍与上游依据 |
|---|---|---|
| [tech-design · 领域模型](../skills/tech-design/references/domain.md) | 导出失败时能否交付部分结果？共享权限是否属于导出阶段？ | **吸收**。把互斥状态和各自携带的数据写出来，再用允许的部分结果、可独立变化的属性及旧记录核对。采用 pstack 的建模思路，具体表示随领域而定。[领域建模](https://github.com/cursor/plugins/blob/43fc4fd50d73f4f32cca95cf8563a4c7b24b80c9/pstack/skills/principle-model-the-domain/SKILL.md) |
| [research · 证据](../skills/research/references/evidence.md) | 依赖声明允许 2.x，锁定 2.3，能否声称生产支持 2.4 新增的功能？ | **吸收**。从目标进程实际使用的构建核对对应发行版，把可升级、已解析和已部署分开陈述。Addy 的版本匹配方法提供起点，本地补足声明范围与部署可能偏离的情况。[版本核对](https://github.com/addyosmani/agent-skills/blob/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74/skills/source-driven-development/SKILL.md#L38-L95) |
| [work-plan · 交付单元](../skills/work-plan/references/delivery.md) | 工作都能开工，先做导入预览，还是先验证中断续跑？ | **吸收**。依赖允许时，优先安排能检验关键假设的切片。导入两条记录，首条落库后中断，重启后查两条各一份且任务已完成，同时排除重写和漏写。峰值吞吐另需验收。[切片排序](https://github.com/robjsliwa/skills/blob/fabfbca7f6017fa51f00b24ccfebbf6a2f33cda1/skills/engineering/vertical-slice-phasing/SKILL.md#L107-L150) |
| [frontend-prototype · 走查](../skills/frontend-prototype/references/verification.md) | 评估能否找到昨天的草稿时，交付说明是否已经透露入口？ | **吸收**。给出起点和目标，记录实际路径、完成状态及用过的提示。对比第二个版本时留意学习效应。视觉偏好仍可直接演示。[GSA 场景走查](https://github.com/GSA/plainlanguage.gov/blob/fd7694740f19c0ed20ed71c2dd1dc92699e920fa/_pages/guidelines/test/usability-testing.md#L37-L57) |
| [implement · 迁移退役](../skills/implement/references/evolution.md) | 旧接口一周零流量，能否移除每月导出任务仍使用的路径？ | **吸收**。按消费者、运行周期和信号覆盖面取证，区分已经迁走与到期停止支持。封闭的内部调用方可由代码和构建核对。[迁移与退役](https://github.com/addyosmani/agent-skills/blob/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74/skills/deprecation-and-migration/SKILL.md#L94-L124) |
| [diagnose · 复现](../skills/diagnose/references/reproduction.md) | 等待任务完成的偶发超时，与验证防抖时长，能否用同一种检查？ | **保留**。现有方法区分等待新状态和检验时间契约，也覆盖信号不稳定、无法复现和修复后复跑原场景。上游的固定重试次数及必须先有红色命令的要求不适合所有现场。[条件等待](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/condition-based-waiting.md) · [诊断流程](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/diagnosing-bugs/SKILL.md) |
| [tech-review · 代码评审](../skills/tech-review/references/code.md) | 预览结果正确，但打开预览会更新发布时间，这个变更是否满足只读契约？ | **吸收**。由承诺追到实现，计入未修改代码已提供的行为，再由新增副作用反查范围。实现形式不同但契约等价时可接受。[Warp 规格核对](https://github.com/warpdotdev/common-skills/blob/8792394ff1b655e0af451b8fabb68ef0cfcbd208/.agents/skills/check-impl-against-spec/SKILL.md) |
| [repo-hardening · 约束执行](../skills/repo-hardening/references/enforcement.md) | 本地已经拒绝错误导入，为何同类变更仍能进入主分支？ | **吸收**。沿标准命令追到 PR 作业，检查包是否被跳过、失败状态是否生效，修复已有规则的接入。能检测错误与实际阻止合并需要不同证据。[Matt Pocock retro](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/retro/SKILL.md#L15-L25) |
| [tech-writing · 读者检查](../skills/tech-writing/references/style.md) | 操作员找不到恢复说明，还是找到了却读错了哪些项目会重试？ | **吸收**。前者从读者平时使用的入口检查导航，后者请读者用自己的话说明下一步，再改对应内容。作者自查与实际读者反馈分别记录。[GSA 复述法](https://github.com/GSA/plainlanguage.gov/blob/fd7694740f19c0ed20ed71c2dd1dc92699e920fa/_pages/guidelines/test/paraphrase-testing.md) |
| [handover · 交接记录](../skills/handover/references/record.md) | 接收者只有提交号，能否接着处理发送者尚未提交的文件？ | **保留**。现有方法已要求指出未提交内容的取得途径、检查接收者能否使用关键材料，并在恢复时核对当前工作区。固定章节和宿主命令对这个问题没有额外帮助。[交接工作流](https://github.com/klittle32/handoff-skill/blob/57089b6e1ce61498ec70852e46d41b2f8f12fa00/workflows/Handoff.md) |
| [doc-archive · 批量执行](../skills/doc-archive/references/operations.md) | 两份待归档说明分别规定重试上限和永久错误例外，最后的操作手册是否保留了两条？ | **吸收**。按承接位置和主张核对，最后一次写入后读回合并结果。真正冲突的约束查治理依据，无法裁定时保留相关原件。OpenSpec 的按时间覆盖规则不适用于本集合。[批量冲突处理](https://github.com/Fission-AI/OpenSpec/blob/5ef1c351f2e66fff6a15a39d61b352746afd57b0/skills/openspec-bulk-archive-change/SKILL.md#L116-L146) · [保留原场景](https://github.com/Fission-AI/OpenSpec/blob/5ef1c351f2e66fff6a15a39d61b352746afd57b0/skills/openspec-sync-specs/SKILL.md#L117-L129) |
| [skill-dev · 方法评审](../skills/skill-dev/references/review.md) | 输出文件存在但内容为空，是方法成功、断言太弱，还是执行时漏读了参考？ | **保留**。现有评审与评估参考已要求检查产物、反例、加载证据和失败归属。一次弱断言无法证明需要扩写 Skill，也无需为本轮增加评分器。[Anthropic grader](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/skill-creator/agents/grader.md#L27-L79) · [Warp 归因规则](https://github.com/warpdotdev/common-skills/blob/8792394ff1b655e0af451b8fabb68ef0cfcbd208/.agents/skills/skill-doctor/references/skill-improvements.md) |

**来源范围。** 查询了 25 个历史来源的默认分支，24 个取得远端 HEAD。另查了清单外的来源，合计展开 13 个仓库的目录树。用于取舍或许可核对的 26 份文件均按固定提交校验了内容，其中 24 份新增锁定，2 份复用原记录。目录和分支查询只作发现，逐文件阅读范围见锁定记录。旧 `tasteskill/tasteskill` 地址未返回仓库，候选 `Leonxlnx/taste-skill` 也未提供原锁定提交，沿用历史归属。[本轮来源复核](source-audit.json) · [固定版本与阅读范围](sources.lock.json)

**未改动的上游方法也有入选。** Addy 的版本核对和迁移退役两份文件，与此前观察的仓库版本 `39b723c` 内容相同。Warp 的规格核对与 `2a03b40`、pstack 的状态变体示例与 `bf0c7cd` 也各自具有相同的 Git blob。另对照了 Google 的评审阅读顺序和 robjsliwa 的技术实验流程，现有评审与实验参考已覆盖相应任务。[方法映射](method-map.md) · [写作与防复发方法映射](method-map.2026-10-08.md)

12 月 2 日复核了来源哈希、九个 Skill 的许可声明、独立包、维护工具及一个 SQLite 恢复样例（原验证记录已随 `evals/` 移除）。

## 2026-12-02 方法适用条件

在 `v0.3` 逐项复核 12 个入口及其参考。普通实现从现有调用方和输入边界出发，设计区分天然可重复的更新和需要找回结果的操作，诊断只在另一条可达路径能绕过修复时追加防护，评审追到受影响的调用方或已发布的承诺。原型已有明确的停止条件，交接按接手人的下一步选材料，技术写作按文档用途和既有事实选内容，这三项保留原有方法。[pstack 输入边界](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-boundary-discipline/SKILL.md) · [Superpowers 故障修复](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/systematic-debugging/defense-in-depth.md) · [方法映射](method-map.md)

规划按交付需要拆分，研究按可能改变结论的证据扩展，防复发优先处理实际违规路径，归档按查询单份记录或处置一批文档选择工作量。`skill-dev` 在编辑和打包两处区分了直接改文字、复用维护命令和交付可重复执行的脚本。新增固定来源为 pstack 三份原则及其许可，其余复用已有来源。并发点击、单事务转换等例子是本地判断示例。[pstack 简化原则](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-subtract-before-you-add/SKILL.md) · [pstack 内部接口迁移](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)

同日后续对照了 Matt Pocock 的工单查重段落和 pstack 的状态可读性、回归验证指引。将行为查重、状态来源与写入者、回归检查的适用条件放回已有段落。备选设计聚焦能改变选择的差异，Skill 开发入口保留专项参考的启用条件，性能实验合并等价条件与测量波动的重复要求。[方法映射](method-map.md#implementation) · [重构](method-map.md#refactor) · [回归验证](method-map.md#v03-local-verification-method)
