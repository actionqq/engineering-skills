# 方法融合记录

本文件是 [method-map.json](method-map.json) 的可读索引；修改映射时同步更新。来源锁定与阅读范围见 [sources.lock.json](sources.lock.json)。判别用例是评估定义，不代表已执行通过。

## requirements

- 保留：沿决策依赖澄清，区分现状与行为变更，用可观察场景形成验收。 设计保持行为、关键决策和验收的完整性，文档组织与实施拆解分别判断。
- 调整或拒绝：不把每个事实变成用户访谈，不要求已授权工作重新审批，也不强制固定规格目录或 CLI。 单篇设计的拆分尊重用户选择及既有授权；代码只保留消除关键歧义的最小示例，不堆叠完整实现。
- 落点：[skills/tech-design/references/requirements.md](../skills/tech-design/references/requirements.md), [skills/tech-design/SKILL.md](../skills/tech-design/SKILL.md)
- 来源：[mattpocock/skills:skills/productivity/grilling/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/productivity/grilling/SKILL.md), [mattpocock/skills:skills/engineering/grill-with-docs/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/grill-with-docs/SKILL.md), [mattpocock/skills:skills/engineering/to-spec/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/to-spec/SKILL.md), [Fission-AI/OpenSpec:docs/concepts.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/bae58cf61479986431bb798acbe5a688a591c18c/docs/concepts.md), [obra/superpowers:skills/brainstorming/SKILL.md](https://raw.githubusercontent.com/obra/superpowers/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/brainstorming/SKILL.md)
- 判别用例：`design-requirements`, `design-preserve-single-document`

## domain

- 保留：概念身份、生命周期、不变量、决策原因与被拒方案；以现有上下文减少重新推理。对互斥生命周期写明各状态携带的数据，并用合法的部分结果、独立属性和旧记录检验模型。
- 调整或拒绝：沿用有效文档位置与明确语义；对混淆的旧状态按授权范围改进。保留决策历史，不把建议或写代码自动标记为接受，也不越过明确只读或文件范围。
- 落点：[skills/tech-design/references/domain.md](../skills/tech-design/references/domain.md)
- 来源：[mattpocock/skills:skills/engineering/domain-modeling/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/domain-modeling/SKILL.md), [mattpocock/skills:skills/engineering/domain-modeling/ADR-FORMAT.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/domain-modeling/ADR-FORMAT.md), [mattpocock/skills:skills/engineering/domain-modeling/CONTEXT-FORMAT.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/domain-modeling/CONTEXT-FORMAT.md), [vercel/ai:skills/adr-skill/SKILL.md](https://raw.githubusercontent.com/vercel/ai/20dd00abba618d5a516e0fee40ccd3e18a2bd1fb/skills/adr-skill/SKILL.md), [cursor/plugins:pstack/skills/principle-model-the-domain/SKILL.md](https://github.com/cursor/plugins/blob/43fc4fd50d73f4f32cca95cf8563a4c7b24b80c9/pstack/skills/principle-model-the-domain/SKILL.md), [cursor/plugins:pstack/skills/typescript-best-practices/references/patterns.md](https://github.com/cursor/plugins/blob/43fc4fd50d73f4f32cca95cf8563a4c7b24b80c9/pstack/skills/typescript-best-practices/references/patterns.md)
- 判别用例：`design-domain`

## selection

- 保留：区分轻量预查、指定技术尽调、完整选型；硬约束、现有方案、构建成本、退出路径与证据时效。
- 调整或拒绝：不以功能打分覆盖硬约束；不把用户指定技术改成无边界市场调查。
- 落点：[skills/tech-design/references/selection.md](../skills/tech-design/references/selection.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/evaluate-existing-solutions/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/evaluate-existing-solutions/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/evaluate-existing-solutions/references/evaluation-dimensions.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/evaluate-existing-solutions/references/evaluation-dimensions.md), [citypaul/.dotfiles:claude/.claude/skills/evaluate-existing-solutions/references/evidence-and-currentness.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/evaluate-existing-solutions/references/evidence-and-currentness.md)
- 判别用例：`design-options`, `design-prescribed`

## module-depth

- 保留：以接口背后隐藏的复杂度衡量模块深度；把调用顺序、失败、所有权等完整调用方负担计入；用反事实内联检查薄封装。
- 调整或拒绝：保留有独立授权、观测、兼容责任的薄边界，不以减少类数或统一层次为目标。
- 落点：[skills/tech-design/references/architecture.md](../skills/tech-design/references/architecture.md), [skills/tech-review/references/architecture.md](../skills/tech-review/references/architecture.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/codebase-design/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/codebase-design/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/codebase-design/references/deepening.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/codebase-design/references/deepening.md), [citypaul/.dotfiles:claude/.claude/skills/improve-codebase-architecture/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/improve-codebase-architecture/SKILL.md)
- 判别用例：`design-caller-burden`, `review-architecture`

## alternatives

- 保留：同一中性题目下构造实质不同接口，用相同场景评估并寻找最强反对理由；当设计反复靠补丁和例外自洽时回退重审形态，将兼容亮点融入统一心智模型而非机械拼贴，可实证分叉交给最小探针或原型验证。
- 调整或拒绝：只有已授权且可用时采用独立代理；单作者方案比较不冒充独立探索；小改动不强制多个方案。吸收 pstack 重审形态、统一心智模型嫁接与探针/原型实证思路，不引入多模型 arena 面板、固定 worktree 编排或 Cursor 宿主配置。
- 落点：[skills/tech-design/references/alternatives.md](../skills/tech-design/references/alternatives.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/codebase-design/references/design-it-twice.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/codebase-design/references/design-it-twice.md), [cursor/plugins:pstack/skills/architect/SKILL.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/architect/SKILL.md), [cursor/plugins:pstack/skills/arena/SKILL.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/arena/SKILL.md), [cursor/plugins:pstack/docs/guide/04-design.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/docs/guide/04-design.md)
- 判别用例：`design-caller-burden`, `review-independence`

## structure

- 保留：按真实变化归属决定目录；保留模块深度；依据真实内外边界显式隔离；检查依赖、源码根、深层目录和迁移阶段。 迁移计划包含包索引、架构记录、术语、图示及入门文档的同步和链接检查。
- 调整或拒绝：不把 hexagon 或 DDD 层次作为全项目模板，不用编译通过替代包路径规范检查。
- 落点：[skills/tech-design/references/structure.md](../skills/tech-design/references/structure.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/structure-codebase/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/backend-patterns.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/backend-patterns.md), [citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/visible-hexagon.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/visible-hexagon.md), [citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/enforcement-and-migration.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/enforcement-and-migration.md)
- 判别用例：`design-architecture`, `design-deep-path`, `plan-migration`, `docs-plan-maintenance`

## frontend

- 保留：区分路由编排、领域特性、真正共享元素；显式判断数据/状态和服务端/客户端边界。
- 调整或拒绝：组件行数或 shared 名字不足以证明抽取合理；不把前端硬塞进后端分层。
- 落点：[skills/tech-design/references/frontend.md](../skills/tech-design/references/frontend.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/frontend-patterns.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/frontend-patterns.md)
- 判别用例：`design-frontend`

## research

- 保留：拆解问题、优先一手来源、寻找反证、比较矛盾资料、区分观察与推断。 区分实现机制、可归属的历史动机和当前判断；沿引入及相关后续变更核对记录，保留提议与采纳、观察与推断的区别。对具体环境的能力问题，分别核对声明范围、解析版本、实际运行构建及对应发行版的证据。
- 调整或拒绝：不强制来源数量和统一长报告；同源转述不算独立证据；离线结论明确版本范围。 将 pstack why 的历史查证方法限定到历史动机问题，不把所有 why 问题强制变成全仓考古；缓存例为本地说明，缺少动机证据不编造历史。
- 落点：[skills/research/references/evidence.md](../skills/research/references/evidence.md), [skills/research/SKILL.md](../skills/research/SKILL.md)
- 来源：[arjunprabhulal/agent-skills:skills/research/deep-research/SKILL.md](https://raw.githubusercontent.com/arjunprabhulal/agent-skills/42dd24080fce6d731d00e2a1134f398c3da4171b/skills/research/deep-research/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/evaluate-existing-solutions/references/evidence-and-currentness.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/evaluate-existing-solutions/references/evidence-and-currentness.md), [cursor/plugins:pstack/skills/why/SKILL.md@bf0c7cd](https://raw.githubusercontent.com/cursor/plugins/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/why/SKILL.md), [addyosmani/agent-skills:skills/source-driven-development/SKILL.md](https://github.com/addyosmani/agent-skills/blob/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74/skills/source-driven-development/SKILL.md)
- 判别用例：`research-conflict`, `research-unavailable`

## faithful-experiment

- 保留：依赖替身按行为保真度选择；明确观察与结论的适用边界。
- 调整或拒绝：补充数据库、并发、性能及迁移实验的真实关键边界；模拟器不能证明目标数据库保证。 v0.2 将通用工程实验方法保留在 research 的条件参考中；原 prototype 用例已移除，不声明为 research 或前端能力的行为验证。
- 落点：[skills/research/references/experiments.md](../skills/research/references/experiments.md), [skills/implement/references/fidelity.md](../skills/implement/references/fidelity.md)
- 来源：[mattpocock/skills:skills/engineering/prototype/LOGIC.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/LOGIC.md), [mattpocock/skills:skills/engineering/tdd/mocking.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/tdd/mocking.md), [citypaul/.dotfiles:claude/.claude/skills/codebase-design/references/deepening.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/codebase-design/references/deepening.md)
- 判别用例：`implement-test-plan`

## planning

- 保留：先画决策依赖，决策具备后按可验证行为切片，并让意图、任务和验收保持关联。可协调切换时一次迁完，支持的版本或数据格式需要共存时按扩展、迁移、收缩排序。按独立执行和接续需求选择清单或任务说明，明确依赖解除条件和整体验收。在前置条件已满足的切片中，优先验证一旦失败会改变后续工作的假设，并分别验收恢复能力与容量。
- 调整或拒绝：不强制外部 tracker、每次会话一个工单、token 估算、library-first 或完整框架流程。 轻量 task spec、按需细化及上下文恢复规则是本集合的综合设计；不把设计拆文档作为拆任务前提，不强制每步独立文件、新会话或代理，不预写完整实现与测试。
- 落点：[skills/work-plan/references/delivery.md](../skills/work-plan/references/delivery.md), [skills/work-plan/SKILL.md](../skills/work-plan/SKILL.md), [skills/implement/SKILL.md](../skills/implement/SKILL.md)
- 来源：[mattpocock/skills:skills/engineering/wayfinder/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/wayfinder/SKILL.md), [mattpocock/skills:skills/engineering/to-tickets/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/to-tickets/SKILL.md), [github/spec-kit:spec-driven.md](https://raw.githubusercontent.com/github/spec-kit/d4229c071c7ea3885b43e8a7739847300f618f13/spec-driven.md), [Fission-AI/OpenSpec:docs/concepts.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/bae58cf61479986431bb798acbe5a688a591c18c/docs/concepts.md), [robjsliwa/skills:skills/engineering/vertical-slice-phasing/SKILL.md](https://github.com/robjsliwa/skills/blob/fabfbca7f6017fa51f00b24ccfebbf6a2f33cda1/skills/engineering/vertical-slice-phasing/SKILL.md)
- 判别用例：`plan-decisions`, `plan-migration`, `plan-lightweight-checklist`, `plan-independent-briefs`, `implement-small-without-spec`, `implement-stale-unit-brief`

## implementation

- 保留：有意义的 red/green、逐个行为切片、通过稳定行为边界验证、成功与失败路径、独立期望值。 完成前对照验收追踪实际成功与失败行为，不以测试成功替代自审。 按契约选择属性，生成有效输入并保留边界例，解释缩减后的反例及其归因。当前调用方的责任和输入边界决定是否需要抽象或校验；按所需行为选择反馈范围。新增能力前按领域术语追踪已有入口及契约，判断是已有能力可复用，还是目标入口缺少连接。
- 调整或拒绝：不要求为机械小改制造测试，不排斥确有价值的内部算法测试，不自动提交；测试设计可独立交付。 属性测试仅用于有实质输入空间缺口的任务；不照搬统一性质强弱排序、固定样本数或截止时间，不为测试凭空增加生产接口。幂等恒等实现、空排序结果、共同错误的编解码器是本地补充的性质不足反例。
- 落点：[skills/implement/SKILL.md](../skills/implement/SKILL.md), [skills/implement/references/testing.md](../skills/implement/references/testing.md)
- 来源：[mattpocock/skills:skills/engineering/implement/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/implement/SKILL.md), [mattpocock/skills:skills/engineering/tdd/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/tdd/SKILL.md), [mattpocock/skills:skills/engineering/tdd/tests.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/tdd/tests.md), [trailofbits/skills:plugins/property-based-testing/skills/property-based-testing/SKILL.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/property-based-testing/skills/property-based-testing/SKILL.md), [trailofbits/skills:plugins/property-based-testing/skills/property-based-testing/references/generating.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/property-based-testing/skills/property-based-testing/references/generating.md), [trailofbits/skills:plugins/property-based-testing/skills/property-based-testing/references/reviewing.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/property-based-testing/skills/property-based-testing/references/reviewing.md), [trailofbits/skills:plugins/property-based-testing/skills/property-based-testing/references/interpreting-failures.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/property-based-testing/skills/property-based-testing/references/interpreting-failures.md), [cursor/plugins:pstack/skills/principle-subtract-before-you-add/SKILL.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-subtract-before-you-add/SKILL.md), [cursor/plugins:pstack/skills/principle-boundary-discipline/SKILL.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-boundary-discipline/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/codebase-design/SKILL.md](https://github.com/citypaul/.dotfiles/blob/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/codebase-design/SKILL.md), [mattpocock/skills:skills/engineering/triage/SKILL.md](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/triage/SKILL.md#L68-L85)
- 判别用例：`implement-feature`, `implement-test-plan`, `implement-test-code`, `implement-baseline`

## refactor

- 保留：相关行为有保护时整理结构；将机械迁移与行为变更分开，逐步验证真实依赖。 授权迁移后同步反映当前结构的文档，保留历史决策理由。 从具体修改或理解成本选择控制流、规则归属、类型边界、转发层或计算与编排的调整，并核对每种调整的保留条件。 用共享导入规则的完整示例说明调用方决策如何集中、协议边界为何保留，以及行为等价和职责改进如何分别验证。沿读取追到状态来源及写入者，优先推导含义相同的值，为独立事实保留明确写入者。
- 调整或拒绝：补充失败语义等价、用户脏工作区保护、源码根路径和基线区分，不把全部重构推迟到仪式性末尾。 上游简化候选作为条件方法；不采用固定行数、第三次使用才抽象、每次完整测试或所有重构必须拆 PR 的要求。 导入例为本地假设场景，不是仓库实测结果；允许部分导入与全有或全无导入的差异用于检验合并前提。
- 落点：[skills/implement/references/refactoring.md](../skills/implement/references/refactoring.md)
- 来源：[mattpocock/skills:skills/engineering/tdd/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/tdd/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/enforcement-and-migration.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/enforcement-and-migration.md), [addyosmani/agent-skills:skills/code-review-and-quality/SKILL.md](https://raw.githubusercontent.com/addyosmani/agent-skills/39b723ceebf81474d0557c1fecd01eddab585563/skills/code-review-and-quality/SKILL.md), [cursor/plugins:pstack/skills/principle-minimize-reader-load/SKILL.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-minimize-reader-load/SKILL.md)
- 判别用例：`review-code-regression`, `design-deep-path`, `implement-baseline`

## reproduce

- 保留：构建能抓住目标症状的反馈回路；缩减、重放、差分、二分、性能基线；间歇问题记录发生率和条件。
- 调整或拒绝：拒绝无回路禁止读代码/提出假设、必须完全最小化、固定 3–5 假设；不可复现仍能给有边界的静态证据。 本轮补回正文缺失的二分边界方法；跳过环境失败，保留候选范围，因果确认与定位分开。
- 落点：[skills/diagnose/references/reproduction.md](../skills/diagnose/references/reproduction.md)
- 来源：[mattpocock/skills:skills/engineering/diagnosing-bugs/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/diagnosing-bugs/SKILL.md), [obra/superpowers:skills/systematic-debugging/SKILL.md](https://raw.githubusercontent.com/obra/superpowers/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/systematic-debugging/SKILL.md), [obra/superpowers:skills/systematic-debugging/condition-based-waiting.md](https://raw.githubusercontent.com/obra/superpowers/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/systematic-debugging/condition-based-waiting.md)
- 判别用例：`debug-wrong-theory`, `debug-intermittent`, `debug-no-repro`, `debug-bisect-unknown`

## causal-tracing

- 保留：从坏值向来源回溯，比较正常路径，对可证伪预测逐次探测，根因修复后重跑原场景并清理探针。 在确认缺陷且任务或扩散证据支持时，校准已知实例、逐维扩大搜索，并用调用条件和保护机制排除误报。修复入口把额外防护限定在可绕过原修复的实际路径。
- 调整或拒绝：不把三次失败等同架构错误；校验放在实际责任边界，不要求每层重复；区分紧急缓解和根因证明。 仅在授权范围内沿真实传播机制搜索；不强制全仓扫描、多代理、误报百分比、CI 规则或固定报告模板。不可达隐患与已证实缺陷分开；相同读写形状但受有效事务约束的反例为本地说明。
- 落点：[skills/diagnose/references/tracing.md](../skills/diagnose/references/tracing.md), [skills/diagnose/SKILL.md](../skills/diagnose/SKILL.md)
- 来源：[obra/superpowers:skills/systematic-debugging/root-cause-tracing.md](https://raw.githubusercontent.com/obra/superpowers/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/systematic-debugging/root-cause-tracing.md), [obra/superpowers:skills/systematic-debugging/defense-in-depth.md](https://raw.githubusercontent.com/obra/superpowers/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/systematic-debugging/defense-in-depth.md), [mattpocock/skills:skills/engineering/diagnosing-bugs/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/diagnosing-bugs/SKILL.md), [trailofbits/skills:plugins/variant-analysis/skills/variant-analysis/SKILL.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/variant-analysis/skills/variant-analysis/SKILL.md), [trailofbits/skills:plugins/variant-analysis/skills/variant-analysis/references/root-cause.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/variant-analysis/skills/variant-analysis/references/root-cause.md), [trailofbits/skills:plugins/variant-analysis/skills/variant-analysis/references/searching.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/variant-analysis/skills/variant-analysis/references/searching.md), [trailofbits/skills:plugins/variant-analysis/skills/variant-analysis/references/triage.md](https://raw.githubusercontent.com/trailofbits/skills/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/variant-analysis/skills/variant-analysis/references/triage.md)
- 判别用例：`debug-wrong-theory`, `debug-intermittent`, `debug-no-repro`

## design-review

- 保留：检查需求、接口、依赖、缺项、矛盾与可实施性，以具体位置和场景提出建议。按决策成熟度分层审查：未定型方案先审形态并推动可实证假设走最小探针/原型，定型后采用 builder 视角只报猜错会破契约/不变量或引发返工的缺口，并反向指出过度细化、补丁堆叠与正文评审流水账。对实施计划检查任务产物、依赖释放条件、循环或多余阻塞、并行写入冲突及整体集成验收归属。
- 调整或拒绝：完整复审重读全文及治理材料，但不为凑发现向可逆实现细节无限钻探，仅剩可逆细节或可选改进即判 ready to implement；默认只读，已有修订授权则落实；不借评审擅自重写治理文件。吸收 superpowers v7 builder-check 止钻过滤与 pstack 原型实证思路，但不强制单轮上限、不要求必须先写代码才评审、不引入宿主子代理编排。
- 落点：[skills/tech-review/references/design.md](../skills/tech-review/references/design.md)
- 来源：[warpdotdev/oz-for-oss:.agents/skills/review-spec/SKILL.md](https://raw.githubusercontent.com/warpdotdev/oz-for-oss/a2bb45f231fd56ea28c1b381999d11b277a0b0e2/.agents/skills/review-spec/SKILL.md), [vercel/ai:skills/adr-skill/SKILL.md](https://raw.githubusercontent.com/vercel/ai/20dd00abba618d5a516e0fee40ccd3e18a2bd1fb/skills/adr-skill/SKILL.md), [mattpocock/skills:skills/engineering/to-tickets/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/to-tickets/SKILL.md), [obra/superpowers:skills/brainstorming/builder-check-prompt.md@22f0b46](https://raw.githubusercontent.com/obra/superpowers/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/builder-check-prompt.md), [cursor/plugins:pstack/docs/guide/04-design.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/docs/guide/04-design.md)
- 判别用例：`review-design-full`

## code-review

- 保留：规范与需求双维度；审查真实变更及上下文；独立上下文可以减轻作者锚定。 将可维护性问题对应到具体责任或控制流调整，并核对保留现状的理由与全路径成本。从需求追到真实行为，并从变更带来的副作用回查范围，计入未改动代码已经实现的承诺。把新增防护或兼容建议追到现有调用方或已发布的承诺，保留仓外消费者的证据边界。默认静态审查、复用同快照新鲜可核对测试/CI证据并审视测试质量与输出噪音；不重跑已验证套件，不因证据截断/未读到而重跑补日志；仅对现有运行无法回答的具体怀疑跑单条聚焦验证，重型校验（整包套件、race detector、压力循环）在报告中建议而非直接执行。
- 调整或拒绝：修正 HEAD diff 无法覆盖 WIP 的问题；不强制 tracker/两个代理/代码坏味道清单；保留双维度并合并去重、按影响排序。 简化候选不是自动缺陷；不以行数和文件数判定收益，不为只读评审强制修改源码进行变异实验。吸收 superpowers 不重跑已有套件、截断证据不靠重跑再生、重型校验改为报告建议与审查输出噪音等规则，剥离其 controller/REPORT_FILE/TDD 编排脚手架。
- 落点：[skills/tech-review/references/code.md](../skills/tech-review/references/code.md), [skills/tech-review/references/independence.md](../skills/tech-review/references/independence.md)
- 来源：[mattpocock/skills:skills/engineering/code-review/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/code-review/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/improve-codebase-architecture/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/improve-codebase-architecture/SKILL.md), [addyosmani/agent-skills:skills/code-review-and-quality/SKILL.md](https://raw.githubusercontent.com/addyosmani/agent-skills/39b723ceebf81474d0557c1fecd01eddab585563/skills/code-review-and-quality/SKILL.md), [warpdotdev/common-skills:.agents/skills/check-impl-against-spec/SKILL.md](https://github.com/warpdotdev/common-skills/blob/8792394ff1b655e0af451b8fabb68ef0cfcbd208/.agents/skills/check-impl-against-spec/SKILL.md), [obra/superpowers:skills/receiving-code-review/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/receiving-code-review/SKILL.md), [obra/superpowers:skills/subagent-driven-development/task-reviewer-prompt.md@522986d](https://raw.githubusercontent.com/obra/superpowers/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/task-reviewer-prompt.md), [obra/superpowers:skills/subagent-driven-development/re-review-prompt.md@522986d](https://raw.githubusercontent.com/obra/superpowers/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/re-review-prompt.md), [obra/superpowers:skills/subagent-driven-development/SKILL.md@522986d](https://raw.githubusercontent.com/obra/superpowers/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md)
- 判别用例：`review-code-regression`, `review-mixed-wip`, `review-independence`

## handoff

- 保留：按下一任务选择必要上下文、决策、文件阅读顺序、执行状态和启动提示。 按当前执行单元链接 brief、前置成果、剩余工作及集成验证，恢复时核对实际状态。
- 调整或拒绝：补充脏工作区、跨机器可达性、接收端核实和陈旧验证；交接不自动更新记忆或创建/发送任务。 交接不复制所有任务说明、不重新拆解已确定工作，也不把历史完成标签作为依赖已满足的证明。
- 落点：[skills/handover/references/record.md](../skills/handover/references/record.md)
- 来源：[klittle32/handoff-skill:SKILL.md](https://raw.githubusercontent.com/klittle32/handoff-skill/57089b6e1ce61498ec70852e46d41b2f8f12fa00/SKILL.md), [klittle32/handoff-skill:workflows/Handoff.md](https://raw.githubusercontent.com/klittle32/handoff-skill/57089b6e1ce61498ec70852e46d41b2f8f12fa00/workflows/Handoff.md), [klittle32/handoff-skill:references/template.md](https://raw.githubusercontent.com/klittle32/handoff-skill/57089b6e1ce61498ec70852e46d41b2f8f12fa00/references/template.md), [klittle32/handoff-skill:references/destinations.md](https://raw.githubusercontent.com/klittle32/handoff-skill/57089b6e1ce61498ec70852e46d41b2f8f12fa00/references/destinations.md)
- 判别用例：`handoff-write`, `handoff-resume`, `handover-current-unit`

## authoring

- 保留：围绕用途、触发边界和交付定义入口；按分支组织可达资源；新建交付实际文件，修改定位原因并保留无关有效行为。 解释关键判断的作用机制和适用假设，用起点、选择依据及结果构成完整示例，保留影响理解的边界。在执行者选择动作的位置交代启用条件，区分日常实现和可绕过根因修复的特殊路径。
- 调整或拒绝：主流程聚焦创建与修改；上游对照可用于补缺，也可改善已覆盖任务的判断、解释或例子。保留必要来源与许可，不强制每次建研究档案或评估用例。独立运行不依赖作者私有路径或另一 Skill。解释不替代真实约束；不要求每条指令配例子，不从一次成功归因模型收益，不以字数压缩有效方法。
- 落点：[skills/skill-dev/SKILL.md](../skills/skill-dev/SKILL.md), [skills/skill-dev/references/authoring.md](../skills/skill-dev/references/authoring.md)
- 来源：[anthropics/skills:skills/skill-creator/SKILL.md](https://raw.githubusercontent.com/anthropics/skills/34040c9c568585f6929bedeaad110ad08f079624/skills/skill-creator/SKILL.md), [mattpocock/skills:skills/productivity/writing-for-agents/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/productivity/writing-for-agents/SKILL.md), [mattpocock/skills:skills/productivity/writing-for-agents/SKILL-MECHANICS.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/productivity/writing-for-agents/SKILL-MECHANICS.md), [cursor/plugins:pstack/skills/principle-boundary-discipline/SKILL.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-boundary-discipline/SKILL.md), [obra/superpowers:skills/systematic-debugging/defense-in-depth.md](https://github.com/obra/superpowers/blob/5bf4e78011075bcfc0dc295f0724994cd123ee71/skills/systematic-debugging/defense-in-depth.md)
- 判别用例：`skill-dev-create`, `skill-dev-collision`

## evaluation

- 保留：需要新执行证据时，使用真实请求、轨迹和产物检验行为；修改以旧版检查相关回归，效果比较采用公平基线；可按请求独立设计评估。任务是否完成与失败原因分别记录，原因不足时保留未知。已有执行证据的归因和方法推演由默认内容审查承接。
- 调整或拒绝：新模型实验先确认问题、机制和授权，按当前问题、受影响模式及可信回归选择范围；完整能力评估才覆盖全部模式。缺少条件时继续内容审查与已有证据分析，不生成待运行材料，也不用作者推演冒充独立运行。未知原因的超时不默认归为环境故障；结果与归因的分离是本地综合修正，不是上游固定状态协议。不要求 Claude Code、固定代理或跨宿主评测。
- 落点：[skills/skill-dev/references/review.md](../skills/skill-dev/references/review.md), [skills/skill-dev/references/authoring.md](../skills/skill-dev/references/authoring.md)
- 来源：[anthropics/skills:skills/skill-creator/SKILL.md](https://raw.githubusercontent.com/anthropics/skills/34040c9c568585f6929bedeaad110ad08f079624/skills/skill-creator/SKILL.md), [anthropics/skills:skills/skill-creator/agents/grader.md](https://raw.githubusercontent.com/anthropics/skills/34040c9c568585f6929bedeaad110ad08f079624/skills/skill-creator/agents/grader.md), [anthropics/skills:skills/skill-creator/agents/comparator.md](https://raw.githubusercontent.com/anthropics/skills/34040c9c568585f6929bedeaad110ad08f079624/skills/skill-creator/agents/comparator.md)
- 判别用例：`skill-dev-create`, `skill-dev-collision`, `skill-dev-eval-leak`

## skill-method-review

- 保留：先判断任务结果和关键方法，推演前提、领域正确性、失败恢复、完成条件和工作成本；按能力类型选择检查方法，结合已有产物与执行轨迹归因，再提出最小可复用修正。
- 调整或拒绝：内容推演和已有证据分析进入默认审查，不以新模型实验为前提；不引入强制 TDD、固定评分或知识比例、自动扫描会话、通用禁令清单或自动部署，也不凭直觉认定模型已经掌握某项知识。序列化字段反例是本地说明，不是已运行的行为基准。
- 落点：[skills/skill-dev/SKILL.md](../skills/skill-dev/SKILL.md), [skills/skill-dev/references/review.md](../skills/skill-dev/references/review.md)
- 来源：Anthropic `skill-creator` 及 `agents/analyzer.md`、Matt Pocock `writing-for-agents`、Warp `skill-improvements.md`、Superpowers `writing-skills`、Softaworks `skill-judge`；固定修订和阅读范围见 [来源锁定](sources.lock.json)及 [本轮取舍](v0.3-upstream-assessment.md#2026-11-16-method-review-restoration)。
- 验证边界：未新增待运行题库；本轮内容检查与结构检查不代表独立模型执行通过。

## document-ownership

- 保留：重要变更中及时保留有效发现，按信息归属写入现有正式文档；临时进度与长期规则分开，避免重复记录。
- 调整或拒绝：不新增文档入口，不强制每次修改全部文档；读取项目对 CONTEXT 的定义，遵守只读和指定文件边界。将检查落实到各入口职责，非依赖安装 expectations。
- 落点：[skills/diagnose/SKILL.md](../skills/diagnose/SKILL.md), [skills/handover/SKILL.md](../skills/handover/SKILL.md), [skills/implement/SKILL.md](../skills/implement/SKILL.md), [skills/frontend-prototype/SKILL.md](../skills/frontend-prototype/SKILL.md), [skills/research/SKILL.md](../skills/research/SKILL.md), [skills/skill-dev/SKILL.md](../skills/skill-dev/SKILL.md), [skills/tech-design/SKILL.md](../skills/tech-design/SKILL.md), [skills/tech-review/SKILL.md](../skills/tech-review/SKILL.md), [skills/work-plan/SKILL.md](../skills/work-plan/SKILL.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/expectations/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/expectations/SKILL.md)
- 判别用例：`docs-design-context`, `docs-design-supersede`, `docs-implement-sync`, `docs-implement-no-churn`, `docs-implement-file-limit`, `docs-research-evidence`, `docs-plan-maintenance`, `docs-diagnose-readonly`, `docs-review-consistency`, `docs-handover-pending`, `docs-skill-dev-source-chain`, `docs-design-lazy-create`

## document-lifecycle

- 保留：术语确定后即时记录、材料按需创建；设计随约束和方案变化更新；ADR 状态、替代关联、索引及实施证据持续维护，保留历史理由。 明确接受、替代、进度变化和检查结果产生时的维护触发点，保留过往验证的实际适用范围。
- 调整或拒绝：CONTEXT 不固定为术语表；轻量 ADR 链接计划与证据，不强制复制实施细节或引入 OpenSpec 目录/CLI；已授权决策不重复审批，未验证结果不得写为通过。 决策、实施、验证三类状态的分离及失效检查是本集合基于这些来源的综合设计，并非上游共同规定的状态机；经用户确认采用明确的默认状态及最小状态记录要求；具体枚举、三维分离和 stale 语义是本集合的综合设计，不冒充上游原文。允许语义等价标签，授权范围内改进误导性的旧格式；历史或证据不足时保留未知，不推断批准或通过。
- 落点：[skills/tech-design/references/domain.md](../skills/tech-design/references/domain.md), [skills/implement/references/documents.md](../skills/implement/references/documents.md), [skills/tech-design/references/requirements.md](../skills/tech-design/references/requirements.md), [skills/work-plan/SKILL.md](../skills/work-plan/SKILL.md), [skills/tech-review/SKILL.md](../skills/tech-review/SKILL.md), [skills/tech-review/references/design.md](../skills/tech-review/references/design.md)
- 来源：[mattpocock/skills:skills/engineering/domain-modeling/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/domain-modeling/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/ubiquitous-language/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/ubiquitous-language/SKILL.md), [vercel/ai:skills/adr-skill/SKILL.md](https://raw.githubusercontent.com/vercel/ai/20dd00abba618d5a516e0fee40ccd3e18a2bd1fb/skills/adr-skill/SKILL.md), [Fission-AI/OpenSpec:docs/concepts.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/bae58cf61479986431bb798acbe5a688a591c18c/docs/concepts.md)
- 判别用例：`docs-design-context`, `docs-design-supersede`, `docs-design-lazy-create`, `docs-implement-sync`, `docs-implement-no-churn`, `docs-implement-file-limit`, `docs-review-consistency`, `docs-legacy-status`

## published-contracts

- 保留：按实际消费者、序列化、未知值和旧新版本检查兼容；明确重试身份、对象与属性授权、边界资源约束。先看重复操作的可观察效果，已有操作语义或业务身份能满足承诺时可以直接复用。
- 调整或拒绝：不强制 HTTP、特定版本策略或框架；拒绝规则高于用户要求的措辞。允许明确授权的协调破坏性变更；宽容解析不等于任意字段可写。
- 落点：[skills/tech-design/references/contracts.md](../skills/tech-design/references/contracts.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/api-design/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/api-design/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/api-design/resources/api-evolution.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/api-design/resources/api-evolution.md), [citypaul/.dotfiles:claude/.claude/skills/api-design/resources/api-security.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/api-design/resources/api-security.md)
- 判别用例：`design-wire-compatibility`, `design-authorized-break`

## runtime-systems

- 保留：把跨进程依赖、重试和副作用边界补到系统设计，而不止画模块目录。能按契约直接返回错误时沿用现有错误路径；部分提交或重投会改变承诺结果时再设计恢复。
- 调整或拒绝：综合工程补强：按持久化转移检查故障窗口，结合容量、恢复、可观察性。不是上游完整分布式系统方法的逐条转录；不强制队列、微服务或虚构容量目标。
- 落点：[skills/tech-design/references/systems.md](../skills/tech-design/references/systems.md), [skills/tech-design/SKILL.md](../skills/tech-design/SKILL.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/api-design/SKILL.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/api-design/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/codebase-design/references/deepening.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/codebase-design/references/deepening.md)
- 判别用例：`design-worker-crash`

## migration-recovery

- 保留：保留渐进迁移、真实边界实验和兼容演进，实施入口可独立获得所需方法。退役依赖实际迁移情况时，核对使用信号能看见的消费者及其运行周期，区别迁移完成与获准结束支持。内部调用方能同时切换且旧数据仍有效时直接迁完；一次事务验证回滚，分批提交才设计续跑。
- 调整或拒绝：综合工程补强：历史数据、检查点、并发写入、值级不变量、发布顺序及代码回滚/数据恢复。条件加载；本地实现不意味着生产操作已获授权。
- 落点：[skills/implement/references/evolution.md](../skills/implement/references/evolution.md), [skills/implement/SKILL.md](../skills/implement/SKILL.md)
- 来源：[citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/enforcement-and-migration.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/enforcement-and-migration.md), [mattpocock/skills:skills/engineering/prototype/LOGIC.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/LOGIC.md), [citypaul/.dotfiles:claude/.claude/skills/api-design/resources/api-evolution.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/api-design/resources/api-evolution.md), [addyosmani/agent-skills:skills/deprecation-and-migration/SKILL.md](https://github.com/addyosmani/agent-skills/blob/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74/skills/deprecation-and-migration/SKILL.md), [cursor/plugins:pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)
- 判别用例：`implement-backfill-restart`

## archive-disposition

- 保留：检查资料承接、真实工作结果与归档归属；完成、取消和历史资料分别处理，滚动资料可保存阶段快照。
- 调整或拒绝：综合设计将工作结果、文档权威和归档状态分开；不以阶段结束、年龄、新版本或实现代码自动判定退休，不统一强制验收标记、版本体系或新主规范。局部失效不导致整篇归档，未决义务保留活跃去向。
- 落点：[skills/doc-archive/SKILL.md](../skills/doc-archive/SKILL.md), [skills/doc-archive/references/assessment.md](../skills/doc-archive/references/assessment.md)
- 来源：[Fission-AI/OpenSpec:skills/openspec-archive-change/SKILL.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/bae58cf61479986431bb798acbe5a688a591c18c/skills/openspec-archive-change/SKILL.md), [paceaitian/paceflow:plugin/agent-references/instructions/archive-chg.md](https://raw.githubusercontent.com/paceaitian/paceflow/07e8a4f626a14b656dfb21e56a759f3129295ff3/plugin/agent-references/instructions/archive-chg.md), [gsd-build/get-shit-done:get-shit-done/workflows/complete-milestone.md](https://raw.githubusercontent.com/gsd-build/get-shit-done/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/complete-milestone.md)
- 行为评估：未准备或执行；不以结构检查代替模型行为证据。

## archive-execution

- 保留：批次清单、冲突预检、文件原位索引归档、链接重定位、重复执行去重与部分失败恢复；原始路径和新路径可追溯。多个原件写入同一承接文档时，按适用范围核对主张，并在最后一次写入后复核各原件中仍然有效的约束。
- 调整或拒绝：选择移动、原位归档或快照，不引入上游 CLI 和表结构；不以时间顺序覆盖冲突规范，不自动提交、打标签或删除附件；既有授权不重复确认。单文件写入不宣称全批事务，未提交和未跟踪内容也须可恢复。
- 落点：[skills/doc-archive/references/operations.md](../skills/doc-archive/references/operations.md)
- 来源：[Fission-AI/OpenSpec:skills/openspec-bulk-archive-change/SKILL.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/bae58cf61479986431bb798acbe5a688a591c18c/skills/openspec-bulk-archive-change/SKILL.md), [gsd-build/get-shit-done:get-shit-done/workflows/cleanup.md](https://raw.githubusercontent.com/gsd-build/get-shit-done/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/cleanup.md), [DarrenBenson/sdlc-studio:.claude/skills/sdlc-studio/reference-outputs.md](https://raw.githubusercontent.com/DarrenBenson/sdlc-studio/e8146c63d2c9997e4d1a5d3c8de0e6a35f201122/.claude/skills/sdlc-studio/reference-outputs.md), [DarrenBenson/sdlc-studio:.claude/skills/sdlc-studio/scripts/archive.py](https://raw.githubusercontent.com/DarrenBenson/sdlc-studio/e8146c63d2c9997e4d1a5d3c8de0e6a35f201122/.claude/skills/sdlc-studio/scripts/archive.py), [Fission-AI/OpenSpec:skills/openspec-bulk-archive-change/SKILL.md@5ef1c35](https://github.com/Fission-AI/OpenSpec/blob/5ef1c351f2e66fff6a15a39d61b352746afd57b0/skills/openspec-bulk-archive-change/SKILL.md), [Fission-AI/OpenSpec:skills/openspec-sync-specs/SKILL.md](https://github.com/Fission-AI/OpenSpec/blob/5ef1c351f2e66fff6a15a39d61b352746afd57b0/skills/openspec-sync-specs/SKILL.md)
- 行为评估：未准备或执行；不以结构检查代替模型行为证据。

## archive-retrieval-restore

- 保留：活跃与历史入口、按需读取历史、恢复前冲突与时效检查、归档记录保留和索引修复。
- 调整或拒绝：不要求整主题 wiki 或注册表；允许带历史标识的证据引用。恢复位置不恢复权威或验证，普通目录与说明不能保证所有宿主搜索排除归档；不擅自修改全局策略。
- 落点：[skills/doc-archive/references/retrieval.md](../skills/doc-archive/references/retrieval.md)
- 来源：[nvk/llm-wiki:claude-plugin/skills/wiki-manager/references/archive.md](https://raw.githubusercontent.com/nvk/llm-wiki/1224fbcdf3827f4ba56d225a9e359f5e8a5594e5/claude-plugin/skills/wiki-manager/references/archive.md), [paceaitian/paceflow:plugin/agent-references/instructions/archive-chg.md](https://raw.githubusercontent.com/paceaitian/paceflow/07e8a4f626a14b656dfb21e56a759f3129295ff3/plugin/agent-references/instructions/archive-chg.md)
- 行为评估：未准备或执行；不以结构检查代替模型行为证据。

## frontend-design-foundation

- 保留：Share task-relevant hierarchy, layout, content, and visual principles across delivery profiles. The prototype uses a readable sketch; implementation and review retain their production design-system and quality concerns.
- 调整或拒绝：Existing conventions and explicit briefs outrank novelty. Prototype styling stops at what changes the decision: no full visual system, brand polish, or fixed aesthetic recipes by default. Role-specific references remain local and need not have identical content. Production guidance is not copied wholesale into prototype work. These delivery and packaging boundaries are local synthesis, not an upstream mandate or measured model advantage.
- 落点：[skills/frontend-prototype/references/design-foundation.md](../skills/frontend-prototype/references/design-foundation.md), [skills/implement/references/frontend.md](../skills/implement/references/frontend.md), [skills/tech-review/references/frontend.md](../skills/tech-review/references/frontend.md)
- 来源：[anthropics/claude-code:plugins/frontend-design/skills/frontend-design/SKILL.md](https://raw.githubusercontent.com/anthropics/claude-code/dec92bc87ab6fe9c7be0fcba1f97966f902dd243/plugins/frontend-design/skills/frontend-design/SKILL.md), [pbakaus/impeccable:skill/SKILL.src.md](https://raw.githubusercontent.com/pbakaus/impeccable/114ea1d3838fca73b253af45f873b9c4f5f213c8/skill/SKILL.src.md), [nextlevelbuilder/ui-ux-pro-max-skill:.claude/skills/ui-ux-pro-max/SKILL.md](https://raw.githubusercontent.com/nextlevelbuilder/ui-ux-pro-max-skill/09170eec67eefd46a7ae85de61b40c194020f997/.claude/skills/ui-ux-pro-max/SKILL.md), [tasteskill/tasteskill:skills/taste-skill/SKILL.md](https://raw.githubusercontent.com/tasteskill/tasteskill/37c8c376b92ebc02456f7c70776b514fddda88e1/skills/taste-skill/SKILL.md), [citypaul/.dotfiles:claude/.claude/skills/structure-codebase/references/frontend-patterns.md](https://raw.githubusercontent.com/citypaul/.dotfiles/a109f9972bb46671c624fc05752031523e1cf6fc/claude/.claude/skills/structure-codebase/references/frontend-patterns.md), [mattpocock/skills:skills/engineering/prototype/UI.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/UI.md)
- 行为评估：未准备或执行；不以结构检查代替模型行为证据。

## frontend-interaction-states

- 保留：Preserve meaningful controls, state visibility, representative content, and comparable scenarios. Prototype only the decisive interaction; implementation and review consider the actual production flow and applicable failure states.生产界面按操作含义区分独立点击、同意图重发及过期响应覆盖。
- 调整或拒绝：A frontend prototype defaults to local data, in-memory state, and simulated effects. Use browser-local sample state when recovery after reload or return is the behavior being judged. Include loading, errors, responsiveness, focus, and other states only when they affect the question. Default variant counts and mandatory integration into an existing route are not adopted.
- 落点：[skills/frontend-prototype/references/interaction.md](../skills/frontend-prototype/references/interaction.md), [skills/implement/references/frontend.md](../skills/implement/references/frontend.md), [skills/tech-review/references/frontend.md](../skills/tech-review/references/frontend.md)
- 来源：[pbakaus/impeccable:skill/SKILL.src.md](https://raw.githubusercontent.com/pbakaus/impeccable/114ea1d3838fca73b253af45f873b9c4f5f213c8/skill/SKILL.src.md), [nextlevelbuilder/ui-ux-pro-max-skill:.claude/skills/ui-ux-pro-max/SKILL.md](https://raw.githubusercontent.com/nextlevelbuilder/ui-ux-pro-max-skill/09170eec67eefd46a7ae85de61b40c194020f997/.claude/skills/ui-ux-pro-max/SKILL.md), [vercel-labs/web-interface-guidelines:README.md](https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/e3d624baaf29dc1fc645aff3e38f03e564d2d6b1/README.md), [mattpocock/skills:skills/engineering/prototype/LOGIC.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/LOGIC.md), [mattpocock/skills:skills/engineering/prototype/UI.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/UI.md)
- 行为评估：未准备或执行；不以结构检查代替模型行为证据。

## frontend-prototype-evidence

- 保留：A disposable, easy-to-run prototype answers a concrete question. Keep local state, expose the relevant effect, walk through the result, and distinguish observed behavior from user preference or production readiness. Use a realistic goal to observe discovery. Record any hint and account for learning when comparing alternatives.
- 调整或拒绝：For this frontend scope, standalone work prefers HTML/CSS and minimal JavaScript; project reuse is conditional on lower effort or necessary context. This is our chosen adaptation: the upstream single-file HTML rule targets logic demos, while its UI branch prefers existing pages and multiple variants. We retain question-driven, low-cost work but reject mandatory variants, full-app architecture, automated tests, production QA, automatic commits, and automatic promotion. Technical experiments remain outside this entry.
- 落点：[skills/frontend-prototype/SKILL.md](../skills/frontend-prototype/SKILL.md), [skills/frontend-prototype/references/verification.md](../skills/frontend-prototype/references/verification.md)
- 来源：[mattpocock/skills:skills/engineering/prototype/SKILL.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/SKILL.md), [mattpocock/skills:skills/engineering/prototype/LOGIC.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/LOGIC.md), [pbakaus/impeccable:skill/SKILL.src.md](https://raw.githubusercontent.com/pbakaus/impeccable/114ea1d3838fca73b253af45f873b9c4f5f213c8/skill/SKILL.src.md), [anthropics/claude-code:plugins/frontend-design/skills/frontend-design/SKILL.md](https://raw.githubusercontent.com/anthropics/claude-code/dec92bc87ab6fe9c7be0fcba1f97966f902dd243/plugins/frontend-design/skills/frontend-design/SKILL.md), [mattpocock/skills:skills/engineering/prototype/UI.md](https://raw.githubusercontent.com/mattpocock/skills/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/prototype/UI.md), [GSA/plainlanguage.gov:_pages/guidelines/test/usability-testing.md](https://github.com/GSA/plainlanguage.gov/blob/fd7694740f19c0ed20ed71c2dd1dc92699e920fa/_pages/guidelines/test/usability-testing.md)
- 行为评估：未准备或执行；不以结构检查代替模型行为证据。

## prototype-visual-direction-conditional

- 保留：When visual direction is genuinely being compared, ground the direction in the subject, audience, and interface job; make typography, palette, information hierarchy, and density deliberate and visible.
- 调整或拒绝：The local prototype is a low-cost decision sketch, not a production-grade redesign. Borrow only the relevant visual-choice and surface-mode reasoning; reject upstream runtime launcher, full polish floor, default motion, and automatic design-system work.
- 落点：[skills/frontend-prototype/references/design-foundation.md](../skills/frontend-prototype/references/design-foundation.md)
- 来源：[anthropics/skills:skills/frontend-design/SKILL.md](https://raw.githubusercontent.com/anthropics/skills/ca45fc496a3436251f191354091d557da31c15b5/skills/frontend-design/SKILL.md), [pbakaus/impeccable:.agents/skills/impeccable/SKILL.md](https://raw.githubusercontent.com/pbakaus/impeccable/e89e3ada3e875a89ac2c5d33d11e65ebef6fe285/.agents/skills/impeccable/SKILL.md)
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。

## technical-document-prose

- 保留：Choose the purpose of a document section, write explicit actor-condition-outcome statements, preserve stable terminology, put prerequisites before instructions, avoid vague claims and filler. Keep design docs unambiguous rather than exhaustive: mark reversible internal detail explicitly as left to implementation, settle overall shape and empirical technical forks before polishing prose, and consolidate revisions in place instead of layering review patches.
- 调整或拒绝：Keep the v0.3 prose check in design documentation and planning. Adapt superpowers v7's explicit builder-delegation boundary and pstack's prototype-over-untested-prose discipline without importing hard single-round gates, mandatory writing-plans handoffs, English-only vocabulary bans, or plugin-specific invocation settings.
- 落点：[skills/tech-design/references/documentation.md](../skills/tech-design/references/documentation.md), [skills/work-plan/SKILL.md](../skills/work-plan/SKILL.md)
- 来源：[cursor/plugins:pstack/skills/technical-writing/SKILL.md](https://raw.githubusercontent.com/cursor/plugins/ae5650febf4320793844c12c4adaa937f417f8da/pstack/skills/technical-writing/SKILL.md), [cursor/plugins:pstack/skills/unslop/SKILL.md](https://raw.githubusercontent.com/cursor/plugins/ae5650febf4320793844c12c4adaa937f417f8da/pstack/skills/unslop/SKILL.md), [obra/superpowers:skills/brainstorming/SKILL.md@22f0b46](https://raw.githubusercontent.com/obra/superpowers/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md), [cursor/plugins:pstack/docs/guide/04-design.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/docs/guide/04-design.md)
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。

## external-review-feedback-handling

- 保留：Understand and verify review feedback in project context before accepting it, provide technical reasons for disagreement, keep per-finding dispositions in the review thread/reply while consolidating accepted changes into the design prose in place, settle empirical forks with cheap probes/prototypes, and reopen shape comparison when repeated patches or exceptions are needed.
- 调整或拒绝：Upstream receiving-code-review is explicitly code-review reception; design/ADR disposition routing and in-place consolidation are local adaptations combining pstack's redesign-over-patching and empirical-probe principles. Reject universal stop-on-any-ambiguity, unconditional implementation steps, and Cursor-specific orchestration.
- 落点：[skills/tech-design/SKILL.md](../skills/tech-design/SKILL.md)
- 来源：[obra/superpowers:skills/receiving-code-review/SKILL.md](https://raw.githubusercontent.com/obra/superpowers/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/receiving-code-review/SKILL.md), [cursor/plugins:pstack/skills/architect/SKILL.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/skills/architect/SKILL.md), [cursor/plugins:pstack/docs/guide/04-design.md@dc596cc](https://raw.githubusercontent.com/cursor/plugins/dc596cc050ee187d0a3d67360e764e4c8238f543/pstack/docs/guide/04-design.md)
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。

## conditional-security-implementation

- 保留：Identify actual language/framework and trust boundary, consult matching security guidance, prefer secure defaults during implementation, and be candid about unsupported checks.
- 调整或拒绝：Upstream source explicitly supports Python, JavaScript/TypeScript, and Go. Do not copy language-specific rules into a universal implement Skill or imply coverage for Java/Spring. Security risk prompts are conditional, without automatically triggering a full audit.
- 落点：[skills/implement/SKILL.md](../skills/implement/SKILL.md)
- 来源：[openai/skills:skills/.curated/security-best-practices/SKILL.md](https://raw.githubusercontent.com/openai/skills/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/security-best-practices/SKILL.md)
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。

## v03-local-verification-method

- 保留：本地原有的结论与证据对应关系。回归先复用能复现问题的路径，确有覆盖缺口时补测试。共享契约、集成影响或项目要求决定何时扩大验证。
- 调整或拒绝：12 月 2 日回归段落吸收 pstack 按成本和可信度选择检查的做法。结论与证据的对应关系沿用本地方法。
- 落点：[skills/implement/references/verification.md](../skills/implement/references/verification.md)
- 来源：本地 v0.3 方法及 [Cursor pstack TDD](https://github.com/cursor/plugins/blob/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack/skills/tdd/SKILL.md)。
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。

## v03-local-security-review-method

- 保留：Local v0.3 security review lens for boundaries, authorization, secrets, and evidenced findings.
- 调整或拒绝：This bookkeeping group records a previously unmapped reference. No new specialist security audit capability or upstream provenance claim is implied.
- 落点：[skills/tech-review/references/security.md](../skills/tech-review/references/security.md)
- 来源：本地 v0.3 原创方法；此项仅补登记，不追溯虚构上游。
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。

## v03-local-upstream-integration-method

- 保留：Local v0.3 capability-package discovery and disposition method; inspect useful unchanged methods as well as deltas and gaps, including decision models, explanations and worked success examples for already-covered tasks.
- 调整或拒绝：Positive method value is a valid reason for adaptation or replacement without first demonstrating a defect. Keep task value and applicability explicit; no duplicate material, mandatory broad sweep, or unsupported effectiveness claim. This is local integration guidance, not a claim that the earlier breadth of discovery was absent.
- 落点：[skills/skill-dev/references/upstream-sync.md](../skills/skill-dev/references/upstream-sync.md)
- 来源：本地 v0.3 原创方法，不追溯虚构上游。
- 行为评估：未执行；静态编辑与来源核实不代表模型输出已验证。
