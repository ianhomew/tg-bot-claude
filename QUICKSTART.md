# 快速開始指南

## 💻 CLI 模式（推薦，免費）- 3 分鐘上手

### 第一步：確認 Claude CLI 已安裝

```bash
claude --version
```

如果沒有安裝，請訪問 [Claude Code 官網](https://claude.ai/download) 下載。

登錄 Claude：
```bash
claude login
```

### 第二步：獲取 Telegram Bot Token

1. 在 Telegram 中找到 [@BotFather](https://t.me/botfather)
2. 發送 `/newbot` 命令
3. 按提示設置 bot 名稱和用戶名
4. 複製獲得的 Token（格式：`123456:ABC-DEF...`）

### 第三步：安裝和配置

```bash
# 1. 進入項目目錄
cd tg-bot-claude

# 2. 安裝依賴
pip install -r requirements.txt

# 3. 創建配置文件
cp .env.example .env

# 4. 編輯 .env 文件
nano .env  # 或使用你喜歡的編輯器
```

**CLI 模式最簡配置**：
```bash
TELEGRAM_BOT_TOKEN=你的_bot_token
CLAUDE_MODE=cli
ALLOWED_DIRECTORIES=/Users/你的用戶名/Documents
READ_ONLY_MODE=true
```

就這麼簡單！不需要 API Key

### 第四步：測試配置

```bash
python test_config.py
```

如果所有測試通過（看到「💻 當前模式：CLI (免費)」），繼續下一步！

### 第五步：啟動 Bot

```bash
python main.py --mode polling
```

看到 "💻 Claude 模式：CLI (免費)" 和 "✅ Bot 已啟動！" 就成功了！

### 第六步：在 Telegram 中使用

1. 在 Telegram 中找到你的 bot（使用 bot 用戶名搜索）
2. 點擊 "Start" 或發送 `/start`
3. 開始提問！

## 常用命令

```bash
# 啟動 Bot（Polling 模式）
python main.py --mode polling

# 啟動 Bot（Webhook 模式）
python main.py --mode webhook

# 使用不同的 tunnel 服務
python main.py --mode webhook --tunnel ngrok

# 測試配置
python test_config.py
```

## 使用範例

### 範例 1：詢問技術問題

在 Telegram 中發送：
```
Python 中如何讀取 JSON 文件？
```

### 範例 2：分析代碼文件

在 Telegram 中發送：
```
請分析 /Users/monica/project/main.py 的代碼結構
```

### 範例 3：列出文件

在 Telegram 中發送：
```
/list /Users/monica/project
```

---

## 🌐 API 模式（付費，更快）

如果你想使用更快更穩定的 API 模式：

### 1. 購買 API Credits
訪問 [Anthropic Console](https://console.anthropic.com/) 購買 credits（最低 $5）

### 2. 獲取 API Key
在 Console 創建 API Key（格式：`sk-ant-api...`）

### 3. 修改配置
```bash
# 編輯 .env
CLAUDE_MODE=api
CLAUDE_API_KEY=sk-ant-api...
```

### 4. 重啟 Bot
```bash
python main.py --mode polling
```

---

## 常見問題

### Q: CLI 模式：「Claude CLI 不可用」
A:
1. 確認已安裝：`claude --version`
2. 確認已登錄：`claude login`
3. 檢查配置：`python test_config.py`

### Q: CLI 模式：Bot 回覆很慢
A: CLI 模式比 API 模式稍慢是正常的。可以：
- 增加 `CLAUDE_CLI_TIMEOUT` 配置
- 或切換到 API 模式以獲得更快速度

### Q: Bot 沒有回應？
A: 檢查：
1. Bot Token 是否正確
2. 網絡連接是否正常
3. 查看終端的日誌輸出

### Q: 無法讀取文件？
A: 確保文件路徑在 `ALLOWED_DIRECTORIES` 中設置的目錄內

### Q: API 模式：餘額不足錯誤
A:
- CLI 模式不需要 API Key！
- 如果要用 API 模式，需要在 Console 購買 credits

## 下一步

- 💻 詳細了解 [CLI 模式使用指南](CLI_MODE_GUIDE.md)
- 📖 閱讀完整的 [README.md](README.md)
- 🔒 設置訪問控制（生產環境）
- 🌐 配置 Webhook 模式（生產環境）
- 🎨 自定義功能和命令

## 需要幫助？

- CLI 模式問題：查看 [CLI_MODE_GUIDE.md](CLI_MODE_GUIDE.md)
- 其他問題：查看 [README.md](README.md)
- 提交 Issue 尋求幫助
