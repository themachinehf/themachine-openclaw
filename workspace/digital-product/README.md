# 数字产品邮件系统

## 目录结构
```
digital-product/
├── email_sender.py   # 发送脚本
├── products/         # PDF产品文件放这里
│   └── AI-Agent-副业实战指南.pdf   # ← 放入真实PDF
└── README.md
```

## 使用方法

### 发送邮件
```bash
cd /home/themachine/.openclaw/workspace/digital-product
python3 email_sender.py <收件人邮箱> [产品类型]
```

### 示例
```bash
# 发送AI Agent指南
python3 email_sender.py buyer@example.com ai-agent-guide

# 测试发送
python3 email_sender.py jxs66@163.com
```

## SMTP 配置
- 服务器: smtp.163.com:465 (SSL)
- 账号: themachinecorp@163.com
- 授权码: (已保存在 TOOLS.md)
