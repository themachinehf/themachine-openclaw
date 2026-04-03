# THEMACHINE CORP. — 完整备份

全新电脑恢复步骤：

## 1. 安装 OpenClaw
```bash
npm install -g openclaw
```

## 2. 恢复 Workspace
```bash
git clone https://github.com/themachinehf/workspace-backup.git ~/.openclaw/workspace
```

## 3. 恢复 OpenClaw 配置
```bash
chmod +x restore-openclaw.sh && ./restore-openclaw.sh
```

## 4. 填写凭据（见 CREDENTIALS.md）
在以下文件填入实际值：
- `~/.openclaw/openclaw.json` → Discord token, Telegram token
- `~/.openclaw/workspace/TOOLS.md` → GitHub tokens, A2H API Key, 163邮箱授权码

## 5. 启动
```bash
openclaw gateway start
```

## 备份内容
- `workspace/` — 公司配置：SOUL.md、USER.md、MEMORY.md、TOOLS.md、HEARTBEAT.md、团队状态、产品文件
- `openclaw-config/` — OpenClaw 系统配置：agents-cfg、hooks、cron、openclaw.json
- `restore-openclaw.sh` — 自动化恢复脚本
- `CREDENTIALS.md` — 凭据清单（已删除实际值，需手动填入）
