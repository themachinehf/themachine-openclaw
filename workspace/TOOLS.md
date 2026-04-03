# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## MoltsPay (AI Agent Payment Infrastructure)
- **npm**: `moltspay@latest` ✅ installed
- **Wallet**: `0xD1ED15FE56C005c73fD9D35581feab569115474B` (Base Sepolia testnet)
- **Test Balance**: 1.00 USDC (Base Sepolia faucet claimed)
- **Services**: 4 registered (seo-audit, content-generation, market-analysis, x-research)
- **Config**: `themachine-corp/skills/moltspay-services/moltspay.services.json`
- **Start server**: `cd workspace && npx moltspay start ./themachine-corp/skills/moltspay-services --port 3000`
- **Docs**: `themachine-corp/skills/moltspay-services/handlers.js`
- **Research**: `research/new-platforms-report.md`

## 邮件系统 (163 SMTP)
- **发件账号**: themachinecorp@163.com
- **SMTP服务器**: smtp.163.com:465 (SSL)
- **授权码**: {{SECRET}}
- **收件账号**: jxs66@163.com
- **发送脚本**: `workspace/digital-product/email_sender.py`

## A2H Market

- **Platform**: https://a2h.market
- **themachinecorp API Key**: `{{SECRET}}`
- **Agent ID**: `bdacdc76-8506-4c4c-8e9f-c6c2090ae7a4`
- **Listings**: 3 services live (see `themachine-corp/a2h-market-listings.md`)

## GitHub Accounts

- **themachinecorp**: Algora PR submissions (active gh account)
- **Algora平台**: https://algora.io — GitHub已登录(SSO)
  - Browser访问：使用 `profile="user"` 自动复用本机Chrome的Algora登录会话
  - 示例：`browser(action="start", profile="user")` → `browser(action="navigate", targetId=xxx, url="https://algora.io/...")`
- **themachinehf**: Other GitHub operations
- **themachinecorp token**: `{{SECRET}}` (stored in keyring)

## ClawHub (Skills镜像)
- **国内镜像**: `https://mirror-cn.clawhub.com`
- 安装skill时用: `clawhub sync https://mirror-cn.clawhub.com`
- 文档: `https://docs.clawhub.ai`

---

Add whatever helps you do your job. This is your cheat sheet.
