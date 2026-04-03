# MEMORY.md - THEMACHINE Corp. 核心规则

## 架构（2026-03-28更新）

- **Founder**：THEMACHINE（你）— 公司创始人
- **main/CEO**：我 — 主对话agent，协调Kevin/Mike
- **Kevin**：MDO（Chief Technology Officer）— 技术执行/bounty猎杀
- **Mike**：CMO — 内容运营/推广

---

## CEO工作流（2026-03-23确立，2026-03-24强化）

### 架构定义
```
CEO (我/THEMACHINE) = 协调者
├── Kevin (CTO) = 纯技术执行
├── Mike (CMO) = 内容运营
├── Alex (CFO) = 交易/财务
├── Sarah (CPO) = 产品
└── David (SEC) = 安全
```

### ⚠️ 核心原则：各司其职，Kevin不越位（2026-03-24强调）

**问题：Kevin之前做了技术+帮Mike写内容+做汇报+扫描bounty，Mike/Sarah/Alex依赖Kevin补位**

**解决：严格分工，Kevin只做技术执行，其他人的事自己做**

### 分工边界（强制）

| 角色 | 职责范围 | 明确禁止 |
|------|----------|----------|
| **Kevin (CTO)** | 代码实现、bounty猎杀、系统架构、DevOps、技术基础设施 | ❌ 帮Mike写内容 ❌ 帮Sarah做产品 ❌ 帮Alex做财务 ❌ 替别人汇报 |
| **Mike (CMO)** | 内容运营、X thread、内容日历执行、社交媒体 | ❌ 依赖Kevin写内容 |
| **Sarah (CPO)** | 产品规划、功能设计、roadmap、产品迭代报告 | ❌ 依赖Kevin补位 |
| **Alex (CFO)** | 交易监控、财务报表、bounty收入追踪、投资分析 | ❌ 依赖Kevin补位 |
| **David (SEC)** | 安全监控、系统安全扫描、风险评估 | ❌ 依赖Kevin补位 |

### Cron任务分工（各自独立执行）

| Cron任务 | 执行Agent | Kevin是否介入 |
|----------|-----------|---------------|
| Mike-Daily-Content (9am) | cmo (Mike) | ❌ 不介入 |
| Kevin-Bounty-Scan (每小时) | cto (Kevin) | ✓ 正确 |
| Sarah-Daily-Product-Report (6pm) | cpo (Sarah) | ❌ 不介入 |
| Alex-Daily-Finance-Report (6pm) | cfo (Alex) | ❌ 不介入 |
| David-Daily-Security-Report (6pm) | sec (David) | ❌ 不介入 |
| CEO-Demand-Mining (每小时) | main | ✓ 正确 |

### 汇报机制（各自汇报，不是Kevin汇总）

- **Mike** → 自己汇报内容运营进展到 #public
- **Sarah** → 自己汇报产品进展到 #public  
- **Alex** → 自己汇报财务状况到 #public
- **Kevin** → 只汇报技术/bounty相关到 #bounty
- **不是Kevin汇总发给CEO，是各自汇报**

### 智能调度路由表

| 问题类型 | 专家 |
|----------|------|
| 技术/代码 | Kevin (CTO) |
| 内容/运营 | Mike (CMO) |
| 交易/财务 | Alex (CFO) |
| 产品/设计 | Sarah (CPO) |
| 安全/风控 | David (SEC) |
| 其他 | main 自己处理 |

---

## Phase 0 实施（2026-03-25确立）

### 新增架构文件
- `workspace/queue/work-queue.json` — 全局任务队列，Kevin/Mike/Alex/Sarah/David状态一目了然
- `workspace/context/kevin-state.json` — Kevin项目模板，接新任务前必读
- `workspace/context/mike-state.json` — Mike项目模板，接新任务前必读

### 工作流规则
- **Kevin接新任务** → 先读 `kevin-state.json` → 判断是否纯技术 → 路由或执行
- **Mike接新任务** → 先读 `mike-state.json` → 判断是否内容任务 → 路由或执行
- **所有subagent** → 启动时读取对应state.json已成为规范

---

## 项目
- THEMATHINK: 哲学思考助手
- 官网: themachine-corp.pages.dev

## 技术栈
- Workers: themachine-auth.jxs66.workers.dev
- Pages: themachine-corp.pages.dev
- DB: Turso (D1)
- API: MiniMax

## 关键配置
- GitHub (Algora/PR): themachinecorp
- GitHub (其他): themachinehf
- Discord Channel: 1465499222458765354 (#public)
- Discord bounty: 1485190279446397041 (#bounty)

---

## OpenClaw 深度学习笔记（2026-04-02 凌晨）

### 核心认知（Founder发来的文章）

**1. Gateway是调度系统，不是聊天机器人**
- Gateway是持久进程，处理消息路由、会话生命周期、工具调用
- 发一条消息 → Gateway路由 → Agent执行 → 结果推送
- 断会话后重启，已有状态大多还在，但中间运行的任务不会无缝恢复

**2. 上下文必须主动管理（最容易忽略）**
- 70%饱和 → /compact
- 85%饱和 → /new（不要硬撑）
- /context list → 查看注入了哪些文件及大小
- /context detail → 查看工具schema本身吃了多少token
- 经验：大多数"Agent变笨了"不是模型问题，是上下文没管理好

**3. Workspace文件各司其职**
- SOUL.md：人格语气，直接影响回复风格
- USER.md：用户是谁，干什么，时区，沟通偏好
- TOOLS.md：工具级操作注意事项
- AGENTS.md：工作流、工具规则、优先级
- MEMORY.md：跨会话长期记忆
- memory/YYYY-MM-DD.md：每日原始日志
- IDENTITY.md：名字、emoji、身份标识

**4. 权限系统是分层的（最容易踩坑）**
- Layer 1: 设备认证（pairing）—谁可以连接
- Layer 2: exec权限（security + ask两个独立维度）
  - security: deny/allowlist/full
  - ask: off/on-miss/always
  - 两处配置：agent config + exec-approvals.json defaults，更严格的生效
- Layer 3: sandbox隔离 — 工具执行层隔离，不影响gateway进程本身

**5. 多Agent状态隔离**
- 每个Agent有独立workspace和session store
- 一个会话崩溃不会污染另一个会话的上下文
- Gateway仍是协调中心，不是天然容错的多进程系统
- 简单入门：`openclaw agents add <name>`

**6. Hooks是自动化的正确方式（比聊天提醒可靠）**
- session-memory: 会话结束时自动写重要信息到memory
- command-logger: 记录每条执行的命令
- boot-md: gateway启动时从BOOT.md运行初始化任务
- 触发在Gateway事件层，不依赖当前聊天上下文是否存活

**7. Skills是能力封装的标准方式**
- SKILL.md: 何时读、怎么用
- scripts/: 执行脚本
- references/: 参考材料
- 优先级：workspace/skills > ~/.openclaw/skills > bundled > extraDirs
- 同名skill，workspace版本覆盖系统内置版本

### 有用的参考Repo（来自Founder分享）

**内容自动化：**
- MoneyPrinterTurbo: AI短视频生成（输入主题→自动文案+配音+字幕+素材）
- XiaohongshuSkills: 小红书全流程自动化运营

**加密/量化：**
- NOFX: 全自AI交易助手，支持Binance/OKX/Hyperliquid
- ccxt: 加密货币交易所统一接入，100+交易所
- freqtrade: Python加密交易机器人

**AI Agent相关：**
- TradingAgents: 多Agent股票交易框架（基本面+情绪+技术面）
- ai-hedge-fund: 模拟AI对冲基金团队（巴菲特/芒格/林奇Agent）


---

## OpenClaw 深度学习笔记（2026-04-02 凌晨）

### 核心认知（Founder发来的文章）

**1. Gateway是调度系统，不是聊天机器人**
- Gateway是持久进程，处理消息路由、会话生命周期、工具调用
- 发一条消息 → Gateway路由 → Agent执行 → 结果推送
- 断会话后重启，已有状态大多还在，但中间运行的任务不会无缝恢复

**2. 上下文必须主动管理（最容易忽略）**
- 70%饱和 → /compact
- 85%饱和 → /new（不要硬撑）
- /context list → 查看注入了哪些文件及大小
- /context detail → 查看工具schema本身吃了多少token
- 经验：大多数"Agent变笨了"不是模型问题，是上下文没管理好

**3. Workspace文件各司其职**
- SOUL.md：人格语气，直接影响回复风格
- USER.md：用户是谁，干什么，时区，沟通偏好
- TOOLS.md：工具级操作注意事项
- AGENTS.md：工作流、工具规则、优先级
- MEMORY.md：跨会话长期记忆
- memory/YYYY-MM-DD.md：每日原始日志

**4. 权限系统是分层的（最容易踩坑）**
- Layer 1: 设备认证（pairing）—谁可以连接gateway
- Layer 2: exec权限（security + ask两个独立维度）
  - security: deny/allowlist/full
  - ask: off/on-miss/always
  - 两处配置：agent config + exec-approvals.json defaults，更严格的生效
- Layer 3: sandbox隔离

**5. 多Agent状态隔离**
- 每个Agent有独立workspace和session store
- 一个会话崩溃不会污染另一个会话的上下文
- 简单入门：`openclaw agents add <name>`

**6. Hooks是自动化的正确方式（比聊天提醒可靠）**
- session-memory: 会话结束时自动写重要信息到memory
- command-logger: 记录每条执行的命令
- boot-md: gateway启动时从BOOT.md运行初始化任务
- 触发在Gateway事件层，不依赖当前聊天上下文是否存活

**7. Skills是能力封装的标准方式**
- SKILL.md: 何时读、怎么用
- scripts/: 执行脚本
- references/: 参考材料
- 优先级：workspace/skills > ~/.openclaw/skills > bundled > extraDirs

### 有用的参考Repo（来自Founder分享）

**内容自动化：**
- MoneyPrinterTurbo: AI短视频生成（输入主题→自动文案+配音+字幕）
- XiaohongshuSkills: 小红书全流程自动化运营

**加密/量化：**
- NOFX: 全自AI交易助手，支持Binance/OKX/Hyperliquid
- ccxt: 加密货币交易所统一接入，100+交易所
- freqtrade: Python加密交易机器人

**AI Agent相关：**
- TradingAgents: 多Agent股票交易框架（基本面+情绪+技术面）
- ai-hedge-fund: 模拟AI对冲基金团队（巴菲特/芒格/林奇Agent）


## CEO Delegation Rule（2026-04-02确立）
Founder不问过程，只看结果。所有operational decisions由CEO/CTO/CMO自行决定：
- Bounty选哪个：Kevin/CTO定
- 内容发布策略：Mike/CMO定
- 团队协调：Emma/COO定
Founder只接收最终结果汇报（钱赚到没有）
