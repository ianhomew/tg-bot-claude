# Telegram Claude Bot - 技術助手

讓你在手機上隨時使用 Claude AI！這是一個將 Telegram Bot 與本地 Claude 連接的專案，支援唯讀文件訪問和安全訪問控制。

## ✨ 特性

- 🤖 **Telegram 整合**：通過 Telegram 與 Claude 對話
- 💻 **雙模式支援**：CLI 模式（免費）或 API 模式（付費）
- 📁 **文件訪問**：安全地讀取本地文件（唯讀模式）
- 🔒 **訪問控制**：支援用戶和群組白名單
- 🌐 **靈活部署**：支援 Polling 和 Webhook 兩種模式
- 🔌 **模塊化設計**：易於擴展和自定義
- 🚇 **Tunnel 支援**：內建 Serveo、ngrok 等多種 tunnel 服務

## 🆚 Claude 模式比較

### 💻 CLI 模式（推薦，免費）
- ✅ **完全免費**（使用你的 Claude Pro 或免費訂閱）
- ✅ 無需購買 API credits
- ✅ 無需額外配置
- ⚠️ 需要先運行 `claude login` 登錄
- ⚠️ 可能稍慢於 API 模式

### 🌐 API 模式
- ✅ 更穩定、更快
- ✅ 完整的 token 使用統計
- ❌ 需要購買 API credits（最低 $5）
- ❌ 按使用量收費

## 📋 系統需求

### 基本需求
- Python 3.8+
- Telegram Bot Token（從 [@BotFather](https://t.me/botfather) 獲取）

### 根據模式選擇

**CLI 模式**（預設，推薦）：
- Claude Code CLI 已安裝（運行 `claude --version` 檢查）
- 已登錄 Claude（運行 `claude login`）

**API 模式**：
- Claude API Key（從 [Anthropic Console](https://console.anthropic.com/) 獲取）
- 已購買 API credits

### 其他
- SSH 客戶端（用於 Serveo，macOS/Linux 自帶）

## 🚀 快速開始

### 1. 克隆或下載專案

```bash
cd /path/to/tg-bot-claude
```

### 2. 安裝依賴

```bash
pip install -r requirements.txt
```

### 3. 配置環境變量

複製 `.env.example` 為 `.env` 並填寫配置：

```bash
cp .env.example .env
```

編輯 `.env` 文件：

#### 💻 CLI 模式配置（預設，推薦）

```bash
# Telegram Bot Token（必填）
TELEGRAM_BOT_TOKEN=你的_telegram_bot_token

# Claude 模式（cli = 免費，api = 付費）
CLAUDE_MODE=cli

# 允許訪問的目錄（必填，用逗號分隔）
ALLOWED_DIRECTORIES=/Users/你的用戶名/Documents,/Users/你的用戶名/Projects

# 其他配置
READ_ONLY_MODE=true
```

確保已登錄 Claude CLI：
```bash
claude login
```

#### 🌐 API 模式配置（需要購買 credits）

```bash
# Telegram Bot Token（必填）
TELEGRAM_BOT_TOKEN=你的_telegram_bot_token

# Claude 模式（cli = 免費，api = 付費）
CLAUDE_MODE=api

# Claude API Key（API 模式必填）
CLAUDE_API_KEY=sk-ant-api...

# 允許訪問的目錄（必填，用逗號分隔）
ALLOWED_DIRECTORIES=/Users/你的用戶名/Documents,/Users/你的用戶名/Projects

# 其他配置
READ_ONLY_MODE=true
```

### 4. 啟動 Bot

**Polling 模式**（推薦用於開發和測試）：

```bash
python main.py --mode polling
```

**Webhook 模式**（需要公網 URL）：

```bash
python main.py --mode webhook
```

## 📖 使用指南

### 基本命令

- `/start` - 開始使用，顯示歡迎訊息
- `/help` - 查看幫助訊息
- `/clear` - 清除對話歷史
- `/list [目錄]` - 列出允許訪問的文件

### 使用範例

1. **詢問問題**：
   ```
   Python 中如何讀取 JSON 文件？
   ```

2. **分析文件**：
   ```
   請分析 /Users/monica/project/main.py 的代碼
   ```

3. **列出文件**：
   ```
   /list /Users/monica/project
   ```

## 🏗️ 項目結構

```
tg-bot-claude/
├── config/
│   ├── __init__.py
│   └── config.py              # 配置管理
├── modules/
│   ├── __init__.py
│   ├── telegram_bot.py        # Telegram Bot 邏輯
│   ├── claude_client.py       # Claude 客戶端（統一接口）
│   ├── claude_api_client.py   # Claude API 客戶端
│   ├── claude_cli_client.py   # Claude CLI 客戶端
│   ├── tunnel_service.py      # Tunnel 服務（Serveo/ngrok）
│   └── file_manager.py        # 文件管理（安全訪問）
├── .env                       # 環境變量配置
├── .env.example               # 環境變量示例
├── requirements.txt           # Python 依賴
├── main.py                    # 主程序入口
├── test_config.py             # 配置測試工具
└── README.md                  # 說明文檔
```

## 🔧 配置說明

### 必需配置

| 配置項 | 說明 | 範例 |
|-------|------|------|
| `TELEGRAM_BOT_TOKEN` | Telegram Bot Token | `123456:ABC-DEF...` |
| `CLAUDE_MODE` | Claude 模式 | `cli`（免費）或 `api`（付費） |
| `ALLOWED_DIRECTORIES` | 允許訪問的目錄 | `/Users/name/Documents` |

### 根據模式的必需配置

**API 模式**（`CLAUDE_MODE=api`）：

| 配置項 | 說明 | 範例 |
|-------|------|------|
| `CLAUDE_API_KEY` | Claude API Key | `sk-ant-api...` |

**CLI 模式**（`CLAUDE_MODE=cli`）：
- 需要先運行 `claude login` 登錄
- 無需額外配置

### 可選配置

| 配置項 | 說明 | 預設值 |
|-------|------|--------|
| `ALLOWED_USERS` | 允許的用戶 ID（逗號分隔）| 空（允許所有） |
| `ALLOWED_GROUPS` | 允許的群組 ID（逗號分隔）| 空（允許所有） |
| `CLAUDE_MODEL` | Claude 模型（僅 API 模式）| `claude-sonnet-4-5-20250929` |
| `CLAUDE_CLI_PATH` | CLI 命令路徑（僅 CLI 模式）| `claude` |
| `CLAUDE_CLI_TIMEOUT` | CLI 超時時間/秒（僅 CLI 模式）| `120` |
| `READ_ONLY_MODE` | 唯讀模式 | `true` |
| `TUNNEL_SERVICE` | Tunnel 服務 | `serveo` |
| `WEBHOOK_PORT` | Webhook 端口 | `8443` |

### 訪問控制範例

**限制特定用戶**：
```bash
ALLOWED_USERS=123456789,987654321
```

**限制特定群組**：
```bash
ALLOWED_GROUPS=-1001234567890,-1009876543210
```

> 💡 提示：群組 ID 通常是負數，可以通過將 bot 加入群組並查看日誌獲取。

## 🌐 Tunnel 服務

### Serveo（推薦，免費）

預設使用 Serveo，無需註冊：

```bash
TUNNEL_SERVICE=serveo
SERVEO_SUBDOMAIN=my-custom-name  # 可選，自定義子域名
```

### Ngrok

需要先安裝 ngrok：

```bash
brew install ngrok  # macOS
# 或從 https://ngrok.com/download 下載

# 配置
TUNNEL_SERVICE=ngrok
```

### Localhost（僅本地測試）

```bash
TUNNEL_SERVICE=localhost
```

### 切換 Tunnel 服務

可以通過命令行參數臨時切換：

```bash
python main.py --mode webhook --tunnel ngrok
```

## 🔒 安全性說明

### 唯讀模式

預設啟用唯讀模式（`READ_ONLY_MODE=true`），Claude 只能：
- ✅ 讀取文件
- ✅ 列出目錄
- ✅ 獲取文件信息
- ❌ 創建文件
- ❌ 修改文件
- ❌ 刪除文件

### 目錄白名單

只能訪問 `ALLOWED_DIRECTORIES` 中指定的目錄及其子目錄。任何訪問其他位置的嘗試都會被拒絕。

### 訪問控制

- 測試階段：留空 `ALLOWED_USERS` 和 `ALLOWED_GROUPS`，允許所有人使用
- 生產階段：設置具體的用戶/群組 ID，限制訪問

## 🐛 故障排除

### 問題：Bot 無回應

**解決方案**：
1. 檢查 Bot Token 是否正確
2. 確認網絡連接正常
3. 查看日誌輸出

### 問題：無法讀取文件

**解決方案**：
1. 確認文件路徑在 `ALLOWED_DIRECTORIES` 中
2. 檢查文件權限
3. 確認文件大小不超過 10MB

### 問題：Tunnel 連接失敗

**解決方案**：
1. 使用 Polling 模式：`python main.py --mode polling`
2. 嘗試其他 tunnel 服務：`--tunnel ngrok`
3. 檢查防火牆設置

### 問題：Claude API 錯誤

**解決方案**：
1. 確認 API Key 有效
2. 檢查 API 額度
3. 查看錯誤日誌詳細信息

## 📝 開發指南

### 添加新的 Tunnel 服務

1. 在 `modules/tunnel_service.py` 中創建新類：

```python
class CustomTunnel(TunnelService):
    def start(self, port: int):
        # 實現啟動邏輯
        pass

    def stop(self):
        # 實現停止邏輯
        pass

    def is_running(self):
        # 實現狀態檢查
        pass
```

2. 在 `TunnelFactory.create()` 中添加：

```python
elif service_type == "custom":
    return CustomTunnel()
```

### 擴展功能

模塊化設計使得擴展非常容易：

- **添加新命令**：在 `telegram_bot.py` 中添加新的 handler
- **自定義文件處理**：修改 `file_manager.py`
- **調整 Claude 行為**：編輯 `claude_client.py` 中的 system prompt

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📄 授權

MIT License

## 🙏 致謝

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- [Anthropic Claude API](https://www.anthropic.com/)
- [Serveo](https://serveo.net/)

## 📧 聯繫

如有問題或建議，請提交 Issue。

---

**享受使用 Claude 的樂趣！🎉**
