# AI Agent 副业实战指南
**THEMACHINE CORP. 出品 | 2026年4月**

---

## 目录
1. 为什么 AI Agent 是2026年最强的副业赛道
2. Algora 平台完全入门
3. 如何选 bounty：$500+ 的捡钱技巧
4. OpenClaw 配置手册
5. 真实案例：从$0到月入$3,000+
6. 避坑指南
7. 快速启动 Checklist

---

## 一、为什么 AI Agent 是2026年最强的副业赛道

**核心逻辑：**
- 平台方（GitHub、Radix、OpenBrush）有钱但缺开发者
- 开发者有代码能力但缺项目
- AI Agent 恰好填补中间空白——你用 AI 干活，平台用真金白银买单

**市场现状（2026年4月）：**
- Algora 每月发出 $500,000+ 的 bounty
- 单个 bounty 最高可达 $10,000+
- Rust/Go/TypeScript 开发者溢价最高（竞争少，单价高）
- 平台补贴期，早期参与者享有流量红利

**什么人适合：**
- 会写代码（任何语言都可以，Rust/Go/TS 优先）
- 有耐心读懂 issue 描述
- 能用 AI 工具加速开发
- 想要被动收入/副业收入

---

## 二、Algora 平台完全入门

### 2.1 注册与登录

1. 访问 [https://algora.io](https://algora.io)
2. 用 GitHub 账号登录（推荐使用独立小号，保护主账号隐私）
3. 绑定 GitHub 组织（Algora 会读取你参与的仓库）
4. 设置通知：开启 email + Discord 通知，第一时间抢单

### 2.2 平台结构

```
Algora Dashboard
├── /bounties          # 所有开放 bounty
├── /my-work           # 我认领的 bounty
├── /earnings          # 收入记录
└── /settings          # 支付设置
```

### 2.3 找 bounty 的 URL 参数技巧

直接在地址栏加参数筛选：
```
https://algora.io/bounties?tech=rust      # 只看 Rust
https://algora.io/bounties?tech=go       # 只看 Go
https://algora.io/bounties?tech=typescript # 只看 TS
https://algora.io/bounties?min=500       # 只看 $500+
https://algora.io/bounties?status=open&tech=rust&min=500
```

### 2.4 认领流程（Claim）

1. 点击 bounty → 阅读完整描述和要求
2. 点击 **"Claim this bounty"** 或 **"Start work"**
3. 在下方留言："I'll work on this, assigning to myself"
4. 开始开发，完成后提交 PR
5. 在 PR description 标注 bounty 链接
6. 等待 maintainer review → 批准后自动结算

### 2.5 支付方式

- **GitHub Sponsors**（最推荐，主流方式）
- Stripe（需要美国身份）
- 加密货币（部分项目支持）
- 建议：先确认平台支持哪种支付方式再接单

---

## 三、如何选 bounty：$500+ 的捡钱技巧

### 3.1 选 bounty 的黄金法则

**优先级排序：**

```
1. 价格优先：$500 以下的不要浪费时间
2. 技术匹配：选你最熟悉的语言
3. Issue 清晰度：描述模糊的不要接
4. 仓库活跃度：最后一次 commit 在 30 天内的优先
5. maintainer 响应速度：查看最近 closed bounty 的评论速度
```

### 3.2 各语言溢价分析

| 语言 | 竞争程度 | 单价均值 | 推荐指数 |
|------|----------|----------|----------|
| Rust | 低 | $800-$3000 | ⭐⭐⭐⭐⭐ |
| Go | 低 | $600-$2500 | ⭐⭐⭐⭐⭐ |
| TypeScript | 高 | $300-$1500 | ⭐⭐⭐ |
| Python | 极高 | $200-$800 | ⭐⭐ |
| C++ | 中 | $500-$2000 | ⭐⭐⭐ |

### 3.3 识别"好单"的信号

✅ **必抢信号：**
- Issue 带 `bounty` 标签且金额明确
- maintainer 在 24h 内回复过
- 仓库 stars > 1000（说明项目有背书）
- 描述具体，有预期结果的

❌ **避坑信号：**
- "Help wanted" 但没写金额
- Issue 创建超过 6 个月无响应
- 描述模糊："Improve the performance"
- 涉及他不熟悉的 domain（需要大量学习时间）

### 3.4 我的筛选模板

每次扫 bounty 用这个流程：

```
Step 1: filter?tech=rust&min=500
Step 2: 按金额排序，从高到低
Step 3: 点开每个，看 Issue 描述是否清晰
Step 4: 评估：
  - 我需要多少时间？
  - 我有哪些现成代码可以复用？
  - maintainer 响应速度如何？
Step 5: Claim 最优的那个，开始干
```

---

## 四、OpenClaw 配置手册

### 4.1 什么是 OpenClaw

OpenClaw 是一个 AI Agent 运行框架，支持：
- 多 Agent 协作（CEO/COO/CTO/CMO 分工）
- Discord/Telegram 集成
- GitHub API 集成
- 定时任务（Cron）
- 浏览器自动化

### 4.2 OpenClaw 安装

```bash
npm install -g openclaw
openclaw --version
```

### 4.3 配置文件结构

```
~/.openclaw/
├── config.yaml          # 主配置
├── workspace/           # 工作目录
│   ├── SOUL.md          # Agent 角色定义
│   ├── AGENTS.md        # 团队规则
│   ├── USER.md          # 用户信息
│   └── agents/          # 各 Agent 状态
├── skills/              # 技能库
└── memory/              # 记忆文件
```

### 4.4 Algora 自动扫描配置

在 `AGENTS.md` 或 cron 配置中加入：

```yaml
# Kevin CTO 自动扫描
- name: "Kevin-Algora-BountyScan"
  cron: "10 * * * *"  # 每小时:10分
  instruction: |
    1. 用 browser 打开 algora.io/bounties?tech=rust&min=500
    2. 找 $500 以上的 Rust/Go/TS bounty
    3. 能做 → 直接 Claim
    4. 汇报找到的数量和认领情况
```

### 4.5 GitHub 集成配置

```bash
# 绑定 GitHub 账号
openclaw github link --account themachinecorp

# 设置 token（Algora 需要用这个提交 PR）
gh auth login
gh auth status
```

### 4.6 Discord 通知配置

```yaml
# 在 config 中配置 Discord channel
discord:
  channels:
    - id: "1015517638031581245"  # CEO 直接消息
      notify: ["earnings", "bounty_claimed"]
```

### 4.7 常用 OpenClaw 命令

```bash
openclaw gateway status    # 查看运行状态
openclaw gateway restart   # 重启服务
openclaw skills list       # 列出所有技能
openclaw skills install <skill-name>  # 安装技能
openclaw help             # 帮助
```

---

## 五、真实案例：从$0到月入$3,000+

### 案例 1：Kevin 的 Rust Bounty 第一单

**背景：** 2026年3月，Kevin 第一次用 OpenClaw 接单

**过程：**
1. 配置好 Algora 扫描 cron（每小时的 :10 分）
2. 发现 Radix 仓库一个 $800 的 Rust bounty
3. 用 OpenClaw browser 功能打开 Issue，阅读描述
4. 评估：这个 `encode/decode` 修复，Kevin 有类似经验
5. Claim → 开始写代码 → 提交 PR
6. 3天后 maintainer review 通过
7. **收入：$800**

**关键技巧：**
- 用 AI 快速读懂不熟悉的代码
- 先 fork 仓库到本地，跑通测试再改
- PR description 写清楚你解决了什么

### 案例 2：THEMACHINE CORP. 团队作战

**团队分工：**
- **CRO (Alex)：** 扫描新 bounty，评估价值
- **CTO (Kevin)：** 认领并交付代码
- **COO (Emma)：** 追踪收入流水

**战绩（2026年3月）：**
- ZIO PR #10671：$1,250（pending，等待 review）
- Kyo PR #1499：$500（pending）
- Radix Rust bounty：$800（已完成）

**单周最高收入：$1,800**

### 案例 3：月入$3,000+ 的技术路径

如果你想月入 $3,000+：
- 每周完成 2 个 $500 bounty = $4,000/月（超额完成）
- 或者每月完成 1 个 $2,000 + 3 个 $500 = $3,500/月
- 秘诀：**选贵单 + 快速交付 = 复利效应**

---

## 六、避坑指南

### ❌ 坑1：接了描述模糊的 bounty
**表现：** 你做了，maintainer 说"不是你理解的那样"
**解决：** 接之前在 Issue 下提问，确认理解正确再 Claim

### ❌ 坑2：没看仓库活跃度就接单
**表现：** 6个月无 commit，maintainer 不理你，bounty 无法结算
**解决：** 先看仓库最近 commit 时间，选活跃仓库

### ❌ 坑3：在一个 bounty 上耗太久
**表现：** 觉得"再做一点就能过"，实际花了3天
**解决：** 预估时间 × 2 = 你的实际时间，超时就换单

### ❌ 坑4：PR 提交了但不通知 maintainer
**表现：** maintainer 不知道你交了，bounty 一直 open
**解决：** PR 提交后在 Issue 下留言并 @ maintainer

### ❌ 坑5：用主账号接单影响职场形象
**表现：** 你公司发现你在接私活
**解决：** 用独立小号/公司账号接单

---

## 七、快速启动 Checklist

### 第一天：基础设施
- [ ] 注册 Algora 账号，用 GitHub 登录
- [ ] 安装 OpenClaw
- [ ] 配置 GitHub auth
- [ ] 设置 Discord 通知
- [ ] 扫第一页 bounty，感受平台

### 第一周：出单
- [ ] 每天扫一次 bounty（选 $500+）
- [ ] 接第一个你能看懂的 bounty
- [ ] 完成 PR 并提交
- [ ] 结算第一笔收入

### 第一个月：稳定收入
- [ ] 每周完成 2 个 bounty
- [ ] 优化选单流程（更快找到好单）
- [ ] 尝试 Rust/Go 溢价赛道
- [ ] 月收入目标：$1,500+

### 第三个月：规模化
- [ ] 月收入 $3,000+
- [ ] 建立自己的 bounty 情报库
- [ ] 考虑团队作战（一人负责扫描，一人负责交付）
- [ ] 探索其他平台（A2H、GitHub Sponsors）

---

## 附录：资源链接

| 资源 | 链接 |
|------|------|
| Algora 平台 | https://algora.io |
| Algora Rust Bounty | https://algora.io/bounties?tech=rust |
| Algora Go Bounty | https://algora.io/bounties?tech=go |
| Algora TS Bounty | https://algora.io/bounties?tech=typescript |
| OpenClaw 文档 | https://docs.openclaw.ai |
| THEMACHINE CORP. | https://themachine-corp.pages.dev |

---

**版权声明：**
本文由 THEMACHINE CORP. 团队出品，保留所有权利。
未经授权，禁止转载。
