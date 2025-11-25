# CLI 模式使用指南

本指南將幫助你使用免費的 CLI 模式來運行 Telegram Claude Bot。

## 🎯 什麼是 CLI 模式？

CLI 模式讓你的 Telegram Bot 通過本地已安裝的 Claude Code CLI 來調用 Claude，完全免費！

### 優點
- ✅ **完全免費**：使用你的 Claude.ai 訂閱（Pro 或免費版）
- ✅ **無需購買 API credits**
- ✅ **配置簡單**：只需幾個步驟

### 限制
- ⚠️ 需要你的電腦運行並保持 Claude CLI 登錄狀態
- ⚠️ 可能比 API 模式稍慢（但差異不大）
- ⚠️ 暫不支持圖片分析

## 📦 前置要求

### 1. 安裝 Claude Code CLI

如果還沒有安裝，請訪問 [Claude Code 官網](https://claude.ai/download) 下載並安裝。

驗證安裝：
```bash
claude --version
```

應該看到類似輸出：
```
Claude CLI version 0.x.x
```

### 2. 登錄 Claude

運行登錄命令：
```bash
claude login
```

這會打開瀏覽器，讓你登錄你的 Claude.ai 帳號。

驗證登錄狀態：
```bash
claude "你好，請回覆一個簡單的問候"
```

如果看到 Claude 的回覆，說明登錄成功！

## ⚙️ 配置 CLI 模式

### 1. 創建 .env 文件

```bash
cp .env.example .env
```

### 2. 編輯 .env 文件

最簡配置：

```bash
# Telegram Bot Token（必填）
TELEGRAM_BOT_TOKEN=你的_telegram_bot_token

# Claude 模式設為 CLI
CLAUDE_MODE=cli

# 允許訪問的目錄（必填）
ALLOWED_DIRECTORIES=/Users/你的用戶名/Documents

# 唯讀模式
READ_ONLY_MODE=true
```

就這麼簡單！不需要 `CLAUDE_API_KEY`。

### 3. 測試配置

運行測試腳本：

```bash
python test_config.py
```

你應該看到：

```
✅ 通過 - Claude
   💻 當前模式：CLI (免費)
   ✅ Claude CLI 已安裝：Claude CLI version 0.x.x
   💡 請確保已運行 'claude login' 登錄
```

### 4. 啟動 Bot

```bash
python main.py --mode polling
```

你應該看到：

```
╔══════════════════════════════════════════════════════╗
║       Telegram Claude Bot - 技術助手               ║
║       讓你在手機上隨時使用 Claude                    ║
╚══════════════════════════════════════════════════════╝

📋 當前配置：
  💻 Claude 模式：CLI (免費)
  ✅ 唯讀模式：是
  ...

✅ Bot 已啟動！(Polling 模式)
```

## 🎉 開始使用

在 Telegram 中：

1. 找到你的 bot（使用創建時的 username）
2. 發送 `/start`
3. 開始提問！

### 示例對話

**你**：
```
Python 中如何讀取 JSON 文件？
```

**Bot**：
```
🤔 正在思考...

在 Python 中讀取 JSON 文件很簡單，使用內建的 json 模塊即可：

import json

# 讀取 JSON 文件
with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(data)

...
```

## 🔧 進階配置

### 自定義 CLI 路徑

如果 `claude` 命令不在 PATH 中，可以指定完整路徑：

```bash
CLAUDE_CLI_PATH=/usr/local/bin/claude
```

### 調整超時時間

如果 Claude 回覆較慢，可以增加超時時間：

```bash
CLAUDE_CLI_TIMEOUT=180  # 3 分鐘
```

### 訪問本地文件

Bot 可以讀取你指定目錄中的文件：

```bash
ALLOWED_DIRECTORIES=/Users/你的用戶名/Documents,/Users/你的用戶名/Projects
```

在 Telegram 中：
```
請分析 /Users/你的用戶名/Documents/project/main.py 的代碼
```

## ⚠️ 常見問題

### 問題：測試 Claude CLI

在使用 Bot 之前，先測試 Claude CLI 是否正常工作：

```bash
python test_claude_cli.py
```

這會幫助你診斷 CLI 問題。

### 問題：Bot 回覆「Claude CLI 不可用」

**解決方案**：
1. 確認 Claude CLI 已安裝：`claude --version`
2. 確認已登錄：`claude login`
3. 測試 CLI：`python test_claude_cli.py`
4. 重新啟動 Bot

### 問題：Bot 回覆很慢

**解決方案**：
- CLI 模式比 API 模式稍慢是正常的
- 可以增加 `CLAUDE_CLI_TIMEOUT` 時間
- 考慮切換到 API 模式以獲得更快速度

### 問題：「找不到 Claude CLI 命令」

**解決方案**：
1. 確認安裝路徑：`which claude`
2. 在 `.env` 中設置完整路徑：
   ```bash
   CLAUDE_CLI_PATH=/完整/路徑/到/claude
   ```

### 問題：CLI 超時錯誤

**解決方案**：
增加超時時間：
```bash
CLAUDE_CLI_TIMEOUT=300  # 5 分鐘
```

## 🔄 切換到 API 模式

如果你想切換到更快的 API 模式：

1. 購買 API credits（[console.anthropic.com](https://console.anthropic.com/)）
2. 獲取 API key
3. 修改 `.env`：
   ```bash
   CLAUDE_MODE=api
   CLAUDE_API_KEY=sk-ant-api...
   ```
4. 重啟 Bot

## 💡 使用技巧

### 1. 利用對話歷史

Bot 會記住最近的對話，你可以進行連續提問：

```
你：Python 中如何讀取文件？
Bot：[解釋如何讀取文件]

你：那如何寫入文件呢？
Bot：[基於上下文回答]
```

使用 `/clear` 清除歷史重新開始。

### 2. 分析本地文件

直接在問題中提及文件路徑：

```
請解釋這個文件的作用：/Users/你的用戶名/Documents/script.py
```

### 3. 查看文件列表

```
/list /Users/你的用戶名/Documents
```

## 📊 CLI 模式 vs API 模式

| 特性 | CLI 模式 | API 模式 |
|------|---------|---------|
| 費用 | ✅ 免費 | ❌ 按量付費 |
| 速度 | ⚠️ 稍慢 | ✅ 快 |
| 穩定性 | ⚠️ 依賴本地 CLI | ✅ 高 |
| 圖片分析 | ❌ 不支持 | ✅ 支持 |
| Token 統計 | ❌ 無 | ✅ 有 |
| 配置難度 | ✅ 簡單 | ⚠️ 需要 API key |

## 🆘 需要幫助？

- 查看主 [README.md](README.md)
- 查看 [故障排除指南](README.md#-故障排除)
- 提交 Issue

---

享受免費使用 Claude 的樂趣！🎉
