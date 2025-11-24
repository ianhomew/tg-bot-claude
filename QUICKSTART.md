# 快速開始指南

## 5 分鐘快速上手

### 第一步：獲取必要的 Token

#### 1. Telegram Bot Token
1. 在 Telegram 中找到 [@BotFather](https://t.me/botfather)
2. 發送 `/newbot` 命令
3. 按提示設置 bot 名稱和用戶名
4. 複製獲得的 Token（格式：`123456:ABC-DEF...`）

#### 2. Claude API Key
1. 訪問 [Anthropic Console](https://console.anthropic.com/)
2. 登錄或註冊帳號
3. 進入 API Keys 頁面
4. 創建新的 API Key 並複製（格式：`sk-ant-api...`）

### 第二步：安裝和配置

```bash
# 1. 進入項目目錄
cd tg-bot-claude

# 2. 運行安裝腳本
./setup.sh

# 3. 編輯 .env 文件
nano .env  # 或使用你喜歡的編輯器

# 4. 填寫必要配置
# TELEGRAM_BOT_TOKEN=你的_bot_token
# CLAUDE_API_KEY=你的_api_key
# ALLOWED_DIRECTORIES=你允許訪問的目錄（例如：/Users/monica/Documents）
```

### 第三步：測試配置

```bash
python test_config.py
```

如果所有測試通過，繼續下一步！

### 第四步：啟動 Bot

```bash
python main.py --mode polling
```

看到 "✅ Bot 已啟動！" 就成功了！

### 第五步：在 Telegram 中使用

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

## 常見問題

### Q: Bot 沒有回應？
A: 檢查：
1. Bot Token 是否正確
2. 網絡連接是否正常
3. 查看終端的日誌輸出

### Q: 無法讀取文件？
A: 確保文件路徑在 `ALLOWED_DIRECTORIES` 中設置的目錄內

### Q: Claude API 錯誤？
A: 檢查：
1. API Key 是否有效
2. 帳戶是否有足夠的額度
3. 查看詳細錯誤信息

## 下一步

- 📖 閱讀完整的 [README.md](README.md)
- 🔒 設置訪問控制（生產環境）
- 🌐 配置 Webhook 模式（生產環境）
- 🎨 自定義功能和命令

## 需要幫助？

查看 README.md 獲取詳細文檔，或提交 Issue 尋求幫助。
