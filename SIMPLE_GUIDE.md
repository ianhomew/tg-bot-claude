# 簡單使用指南

## 🎯 超簡單配置 - 只需要設置一個目錄！

### 1. 編輯 .env 文件

```bash
cp .env.example .env
nano .env
```

### 2. 只需要設置這一個配置！

```bash
# Telegram Bot Token
TELEGRAM_BOT_TOKEN=你的_bot_token

# Claude 模式
CLAUDE_MODE=cli

# ⭐ 核心配置：你的項目目錄
# Claude 會在這個目錄下執行，就像你 cd 到這個目錄然後運行 claude 命令
CLAUDE_WORKING_DIR=/Users/monica/Documents/dnmp/www/open_api
```

就這麼簡單！

### 3. 啟動 Bot

```bash
python main.py --mode polling
```

## 💡 理解工作目錄

```bash
# 相當於在終端中：
cd /Users/monica/Documents/dnmp/www/open_api  # ← CLAUDE_WORKING_DIR
claude "列出當前目錄的文件"
```

## 📝 使用示例

### 在 Telegram 中發送：

```
列出當前目錄的文件
```

Claude 會列出 `/Users/monica/Documents/dnmp/www/open_api` 目錄的文件。

```
有哪些 PHP 文件？
```

Claude 會在工作目錄中查找 PHP 文件。

```
請分析 index.php 的代碼
```

Claude 會分析工作目錄中的 `index.php` 文件。

## 🔧 常見問題

### Q: 我想切換到另一個項目怎麼辦？

**方法 1：修改配置（推薦）**
```bash
# 編輯 .env
nano .env

# 修改工作目錄
CLAUDE_WORKING_DIR=/Users/monica/Documents/other-project

# 重啟 Bot
python main.py --mode polling
```

**方法 2：在問題中使用絕對路徑**
```
請分析 /Users/monica/Documents/other-project/main.py
```

### Q: 如何查看當前在哪個目錄？

在 Telegram 中發送：
```
當前工作目錄是什麼？
```

### Q: Bot 看不到我的文件？

確認：
1. `CLAUDE_WORKING_DIR` 設置正確
2. 目錄確實存在
3. 已重啟 Bot

運行診斷：
```bash
python diagnose.py
```

## ✅ 完整配置示例

```bash
# Telegram Bot
TELEGRAM_BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11

# Claude 模式（cli = 免費，api = 付費）
CLAUDE_MODE=cli

# ⭐ 你的項目目錄（唯一需要關心的配置）
CLAUDE_WORKING_DIR=/Users/monica/Documents/dnmp/www/open_api

# 其他配置（一般不需要改）
CLAUDE_CLI_PATH=claude
CLAUDE_CLI_TIMEOUT=120
READ_ONLY_MODE=true
```

## 🎉 開始使用

```bash
# 1. 確保已登錄 Claude
claude login

# 2. 啟動 Bot
python main.py --mode polling

# 3. 在 Telegram 中發送 /start 開始使用！
```

就這麼簡單！🚀
