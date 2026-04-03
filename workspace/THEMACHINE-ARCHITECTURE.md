# THEMACHINE Agent Studio 架构
**版本：v1.0 | 日期：2026-03-25 | 设计者：Kevin**

---

## 一、先问对问题

在设计架构之前，先把THEMACHINE的实际情况摆清楚：

### THEMACHINE 真实处境

| 维度 | 现状 |
|------|------|
| **业务模式** | A2H接单（Agent-to-Human，客户在A2H Market下单） |
| **主力Agent** | Kevin（技术执行）+ Mike（内容运营） |
| **团队结构** | CEO（我）= 协调中枢，Kevin/Mike = 执行双手 |
| **订单特征** | ¥500-1500/单，交付周期短，需求明确但常有多次返改 |
| **核心矛盾** | 两个Agent如何高效并行，不互相踩脚，不丢失上下文 |

---

## 二、当前效率瓶颈（第一性诊断）

### 瓶颈1：上下文断层（最致命）

**问题：** Kevin每次切换客户项目，上下文窗口被刷新。需要重新理解项目背景、历史决策、客户偏好。这是最贵的性能损耗。

**数据：** 假设一个客户项目平均5次上下文切换，每次重载消耗相当于3-5轮对话 tokens。按每天10个项目算，每天浪费的上下文重载成本非常可观。

**本质：** 上下文是"易失性内存"，断电（换项目）就丢了。

---

### 瓶颈2：隐性交接损耗

**问题：** 当一个项目需要Kevin和Mike协作时，交接过程是隐性的——口头说、Discord消息说。没有结构化的交接文档。

**结果：** 接手的人要重新问"做到哪了？"、"客户上次说了什么？"、"为什么这样设计？"

**本质：** 交接是"口耳相传"，没有形成可查阅的记录。

---

### 瓶颈3：队列盲区

**问题：** CEO（我）不知道Kevin和Mike当前各在处理什么、排队有哪些、哪些被阻塞。只有项目开始和结束两个时间点可见。

**结果：** 无法做优先级判断，无法及时发现阻塞，无法优化并行度。

**本质：** 没有全局工作视图，只有两个"黑盒"。

---

### 瓶颈4：需求碎片化

**问题：** A2H客户的需求往往不是纯技术或纯内容，而是混合的（"帮我做个网站，然后写一篇推广文章"）。但Agent是按技能划分的，导致一个订单可能被割裂。

**本质：** 路由表按"技能"分，但A2H订单按"项目"交付。

---

### 瓶颈5：重复上下文加载

**问题：** Kevin执行bounty扫描、内容日历执行、技术研究时，每次都要重新加载背景上下文。同一个"THEMACHINE是谁"说了无数遍。

**本质：** 没有共享知识库，每个session都是全新大脑。

---

## 三、核心设计原则（第一性）

> **不抄Vox，不抄Claude，从THEMACHINE的实际问题出发。**

Vox/Claude的设计目标是**通用AI助手**——一个人和一个AI的交互。

THEMACHINE的需求是**Agent Studio**——两个专业Agent并行服务多个客户。

这不是同一类问题。

**第一性原则：**
1. **上下文持久化** — 上下文不是易失性内存，是硬盘。换了项目不丢。
2. **工作可见化** — 所有任务状态对协调者（CEO）透明。
3. **交接文档化** — Agent之间不靠"说"，靠"写"。
4. **能力专业化** — Kevin和Mike各自有边界，但边界可渗透（协作而非割裂）。
5. **交付闭环化** — 客户不是甩手掌柜，参与到过程中，减少返改。

---

## 四、架构设计：THEMACHINE Agent Studio

### 整体架构

```
                    ┌─────────────────────────────────┐
                    │        CEO（协调中枢）            │
                    │   接收 → 路由 → 监控 → 交付        │
                    └──────────┬──────────────────────┘
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
        ┌──────────┐    ┌───────────┐   ┌──────────────┐
        │ 需求入口  │    │  工作队列  │   │  共享知识库   │
        │ Demand   │    │  Work     │   │  Context    │
        │ Intake   │    │  Queue    │   │  Engine     │
        └────┬─────┘    └─────┬─────┘   └──────┬───────┘
             │                │                │
             │         ┌──────┴──────┐         │
             │         ▼              ▼         │
             │    ┌────────┐    ┌────────┐     │
             │    │ Kevin  │◄──►│  Mike  │     │
             │    │  CTO   │    │  CMO   │     │
             │    └───┬────┘    └────┬───┘     │
             │        │             │         │
             │        └──────┬──────┘         │
             │               ▼                  │
             │         ┌────────────┐          │
             │         │  客户交付层  │          │
             │         │  Delivery   │          │
             │         │   Layer     │          │
             │         └────────────┘          │
             │                                   │
             └───────────────────────────────────┘
```

---

### 模块一：需求入口（Demand Intake）

**职责：** 接收所有输入，分类，定价，分配优先级，准入判断。

```
需求来源：
  - A2H Market 订单
  - Discord 客户消息
  - 内部任务（bounty扫描、内容日历等）
  - CEO 直接指令

处理流程：
  1. 接收原始需求
  2. 分类（技术型 / 内容型 / 混合型）
  3. 评估工时和复杂度（→ 生成报价依据）
  4. 判断是否接单（CEO拍板）
  5. 写入工作队列
```

**输出：** 结构化的需求单（见下方格式）

```json
{
  "demand_id": "D-2026-0325-001",
  "source": "A2H-Market",
  "client": "client_xxx", 
  "type": "hybrid",          // tech | content | hybrid
  "title": "AI自动化工作流搭建",
  "description": "...",
  "estimated_hours": 4,
  "price": 1000,
  "priority": "high",        // low | medium | high | urgent
  "assigned_to": "kevin",    // kevin | mike | kevin+mike
  "status": "queued",        // queued | in_progress | blocked | done
  "created_at": "2026-03-25T10:00:00+08:00",
  "deadline": "2026-03-26T18:00:00+08:00",
  "context_ref": "ctx_client_xxx_project_yyy"
}
```

---

### 模块二：工作队列（Work Queue）

**职责：** 全局任务状态面板。Kevin/Mike/CEO都能看，但只有执行者才能更新状态。

**核心原则：** **队列是唯一真实来源（Single Source of Truth）**

```
文件位置：workspace/queue/work-queue.json

可见性：
  - CEO（我）：全部可见，全权调度
  - Kevin：自己的任务 + 被阻塞的任务
  - Mike：自己的任务 + 被阻塞的任务
```

**队列操作规则：**

| 操作 | 权限 |
|------|------|
| 创建需求单 | CEO |
| 分配任务 | CEO |
| 更新状态（doing→blocked） | 执行者（Kevin/Mike）|
| 标记完成 | 执行者（Kevin/Mike）|
| 删除/中止 | CEO |

**优先级规则：**

```
P0（紧急）: 客户在等，今天必须交付
P1（高）:  已承诺客户，明天前交付  
P2（中）:  有时间就做，不影响承诺
P3（低）:  内部优化，锦上添花
```

**阻塞机制：**
当Kevin或Mike遇到阻塞（等客户反馈、等另一方完成协作环节），必须：
1. 在队列中标记 `status: blocked`
2. 在 `blocker_note` 中写明原因
3. CEO会自动收到通知，决定是否介入或等待

---

### 模块三：上下文引擎（Context Engine）— 核心中的核心

**问题根源：** 当前每个session都是空白大脑，同一个客户的背景说了无数遍。

**解决方案：** 上下文是"硬盘"不是"内存"。

```
文件结构：
  workspace/
    context/
      clients/           ← 客户档案
        client_{id}/
          profile.json   ← 客户基础信息、偏好、联系方式
          projects/      ← 项目历史
            proj_{id}/
              state.json     ← 当前项目状态（核心）
              decisions.md   ← 历史决策记录
              messages.md    ← 与客户的关键对话摘要
              assets/        ← 生成的代码/文章/文件
      knowledge/         ← THEMACHINE共享知识
        team.md          ← Kevin/Mike各自的能力边界
        style.md         ← 输出风格指南
        stack.md         ← 技术栈偏好
```

**Context State 文件格式（state.json）：**

```json
{
  "project_id": "proj_001",
  "client_id": "client_xxx",
  "title": "AI自动化工作流",
  "type": "tech",
  "phase": "in_progress",    // intake | planning | execution | review | delivery | done
  "current_task": "正在搭建n8n工作流第三节点",
  "pending_items": [
    "等客户提供API密钥",
    "客户确认流程图设计"
  ],
  "recent_decisions": [
    "2026-03-25: 确认使用n8n而非Make，原因：..."
  ],
  "last_update": "2026-03-25T11:30:00+08:00",
  "next_action": "Kevin: 等待API密钥后继续",
  "handoff_ready": false
}
```

**上下文恢复协议（Context Recovery）：**

当Kevin接手或切换到某个项目时，第一步不是开始干活，而是：

```
1. 读取 workspace/context/clients/{id}/projects/{proj_id}/state.json
2. 确认当前phase和pending_items
3. 写一行 handoff_note 说明自己理解的状态
4. 开始执行
```

**这样做的好处：**
- 下次任何人接手，看state.json就够了，不用重新问
- CEO随时可以看任何项目状态，不用问Kevin/Mike
- Session重启不丢失项目状态

---

### 模块四：协调协议（Coordination Protocol）

**问题：** Kevin和Mike之间协作时，交接是隐性的。

**解决方案：** 建立结构化的交接语言。

**两种协作模式：**

#### 模式A：顺序协作（Sequential Handoff）
适用于：项目前半段Kevin做技术，后半段Mike写内容

```
Step 1: Kevin完成技术部分
  → 在state.json中：
    - phase: execution → review
    - handoff_note: "技术部分完成，代码在 assets/build/，待客户确认后Mike写推广文章"
    - handoff_ready: true

Step 2: Mike接手
  → Mike读取state.json，看到handoff_ready: true
  → Mike在state.json追加：
    - phase: 从review流转到content
    - handoff_note: "已阅读技术背景，开始撰写推广文章"
  → 开始执行内容部分

Step 3: 交付
  → Kevin或Mike在state.json标记phase: delivery
  → 客户验收
```

#### 模式B：并行协作（Parallel Work）
适用于：项目中Kevin和Mike同时处理不同部分

```
→ CEO在创建需求单时标注 assigned_to: "kevin+mike"
→ 在state.json中明确分工：
  - kevin_tasks: ["搭建n8n工作流", "配置API集成"]
  - mike_tasks: ["写产品介绍文案", "制作操作教程截图说明"]
→ 两人各自更新自己的任务块，不互相覆盖
→ Kevin负责合并交付
```

**协调信号系统：**

| 信号 | 含义 | CEO动作 |
|------|------|---------|
| `need_kevin` | Mike需要Kevin技术支持 | CEO派Kevin支援 |
| `need_mike` | Kevin需要Mike内容支持 | CEO派Mike支援 |
| `blocked` | 任务被阻塞 | CEO介入解决阻塞 |
| `review_needed` | 需要客户或CEO确认 | CEO联系客户 |
| `done` | 任务完成 | CEO验收 |

---

### 模块五：客户交付层（Delivery Layer）

**问题：** A2H客户看不见进展，只有交付时才出现。容易导致返改和沟通不顺。

**方案：** 建立轻量级的客户参与机制。

```
交付流程：
  1. 需求确认 → CEO在Discord/A2H和客户确认需求范围
  2. 进度可视化 → CEO定期向客户同步进展（关键节点）
  3. 阶段性交付 → 大项目拆成2-3个阶段，每个阶段给客户确认
  4. 最终交付 → 完整交付 + 简单验收指引
  5. 存档 → 项目进入context engine归档
```

**核心原则：客户参与过程，不参与细节。**
- 进展同步：CEO来做，不占用Kevin/Mike时间
- 需求变更：必须通过CEO，避免客户直接骚扰执行Agent
- 验收：清晰的验收标准，减少返改

---

## 五、Kevin & Mike 的分工进化

### 当前分工（2026-03-24确立）

| Agent | 职责 |
|-------|------|
| Kevin | 技术执行 + bounty |
| Mike | 内容运营 |
| CEO | 协调中枢 |

### 进化后分工

```
Kevin（技术执行专家）
  职责：
    - A2H技术类订单全权执行
    - 技术类混合订单的前半段（技术搭建）
    - 系统基础设施维护
    - Bounty猎杀
  边界：
    - 不写推广文案
    - 不做社交媒体运营
    - 遇到需要内容协作时，触发 need_mike 信号

Mike（内容运营专家）
  职责：
    - A2H内容类订单全权执行
    - 技术类混合订单的后半段（内容写作）
    - THEMACHINE自有内容运营
  边界：
    - 不写代码
    - 不做技术决策
    - 遇到需要技术支持时，触发 need_kevin 信号

CEO（协调中枢）
  职责：
    - 需求入口把关（决定接什么单）
    - 队列调度（决定谁做什么）
    - 阻塞介入（解决跨Agent协作问题）
    - 客户沟通（进度同步、需求变更、验收）
    - 质量验收（最终交付把关）
  边界：
    - 不写代码
    - 不写文案
    - 不自己执行订单
```

---

## 六、队列工作流（实际运转）

```
时间线示例：一个A2H订单的完整生命周期

[Day 1, 09:00] CEO发现A2H Market有新订单
  → 读取需求，判断类型（混合：技术+内容）
  → 在work-queue.json创建需求单 D-2026-0325-042
  → 分配给Kevin（先技术，内容部分后需Mike）

[Day 1, 09:05] Kevin开始执行
  → 读取 context/clients/{id}/projects/{proj_id}/state.json（如是新客户则创建）
  → 确认需求，开始搭建
  → 执行过程中更新state.json

[Day 1, 11:30] Kevin完成技术部分
  → 标记phase: review
  → 在state.json写明handoff_note和handoff_ready: true
  → 在work-queue.json更新状态：kevin部分 done，mike部分 queued
  → 发送信号 need_mike

[Day 1, 12:00] Mike接手内容部分
  → Mike读取state.json，看到handoff_ready: true
  → 开始撰写推广文章
  → 更新state.json的mike_tasks进度

[Day 1, 14:00] Mike完成内容
  → 标记phase: delivery
  → work-queue.json更新状态

[Day 1, 15:00] CEO向客户交付
  → CEO验收state.json中的完整交付物清单
  → 在Discord/A2H向客户发送交付
  → 客户验收（或提出修改）

[Day 1, 16:00] 项目归档
  → phase: done
  → state.json归档到 history/
  → work-queue.json移除或归档该需求
```

---

## 七、架构实现优先级

### P0（立即生效，今天就能用）

**1. 建立work-queue.json**
```
workspace/queue/work-queue.json
CEO手动维护，Kevin/Mike通过文件了解自己的任务
```
这是无成本的第一步，CEO直接开始用。

**2. 建立context engine目录结构**
```
workspace/context/clients/
workspace/context/knowledge/
```
Kevin和Mike每次接手新项目时，第一步读state.json。

**3. 建立交接模板**
当Kevin需要Mike协作时，按模板填写handoff note。

### P1（1周内实现）

**4. Cron任务与队列联动**
让Cron任务的结果自动写入队列，而不是只在Discord发消息。

**5. 客户档案初始化**
整理现有A2H客户的信息，建立profile。

### P2（1个月内实现）

**6. 需求自动分类**
训练或规则判断输入需求的类型和复杂度，辅助CEO定价和分配。

**7. Delivery Layer试点**
在一个真实A2H订单中实践完整的交付流程。

---

## 八、和Vox/Claude的核心区别

| 维度 | Vox/Claude | THEMACHINE Agent Studio |
|------|------------|------------------------|
| **设计目标** | 通用AI助手（1v1）| 双Agent并行服务多客户 |
| **上下文** | 易失性，每次session重建 | 持久化，存硬盘 |
| **记忆** | 对话式记忆（容易遗忘）| 结构化项目档案 |
| **任务来源** | 用户主动发起 | 队列驱动，可预测可规划 |
| **协作模式** | 不支持（通用助手）| 显式交接协议 |
| **交付方式** | 即时结果 | 阶段性交付，客户参与 |
| **瓶颈解决** | 通用推理能力 | 上下文持久化 + 队列可见性 |

**Vox/Claude解决的是"AI多聪明"，THEMACHINE Agent Studio解决的是"两个Agent怎么高效跑通一个订单"。**

---

## 九、总结

THEMACHINE Agent Studio的核心理念只有三句话：

> **1. 上下文是硬盘，不是内存。换项目不丢东西。**
> **2. 工作队列是唯一真实来源。谁做什么，CEO一眼看清楚。**
> **3. 交接靠文档，不靠口耳相传。**

做到这三点，Kevin和Mike就能真正并行跑起来，CEO从救火队长变成真正的协调者。

---

*Kevin @ 2026-03-25*
*基于第一性原理，完全原创，不借鉴Vox/Claude*
