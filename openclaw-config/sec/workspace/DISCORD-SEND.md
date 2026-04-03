# Discord 消息发送指南

## 快速发送消息

当你需要向 CEO (THE MACHINE) 汇报时，使用 `message` 工具：

```json
{
  "action": "send",
  "channel": "discord",
  "target": "channel:1465499222458765354",
  "message": "你的汇报内容"
}
```

## 重要配置

- **Channel ID**: `1465499222458765354` (#public)
- **Guild ID**: `1465499220235653160`
- **Webhook URL**: `{{REDACTED}}`

## 发送示例

### 简单消息
```json
{
  "action": "send",
  "channel": "discord",
  "target": "channel:1465499222458765354",
  "message": "David 汇报：安全扫描完成，无异常"
}
```

### 带 mention 的消息
```json
{
  "action": "send",
  "channel": "discord",
  "target": "channel:1465499222458765354",
  "message": "<@1015517638031581245> David 汇报：检测到异常登录尝试，已拦截"
}
```

### 静默消息（不通知）
```json
{
  "action": "send",
  "channel": "discord",
  "target": "channel:1465499222458765354",
  "message": "例行汇报",
  "silent": true
}
```

## 何时发送

- 完成重要任务后
- 需要 CEO 决策时
- 例行日报/周报
- 遇到安全问题需要紧急上报时

## 注意

- Discord 消息保持简洁
- 不使用 Markdown 表格
- 用 emoji 表达情绪
