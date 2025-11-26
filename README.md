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
- ✅ 配置簡單，只需設置工作目錄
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

## 🚀 快速開始

詳細的安裝和配置步驟請查看 [SETUP.md](SETUP.md)

```bash
# 1. 安裝依賴
pip install -r requirements.txt

# 2. 配置環境
cp .env.example .env
nano .env  # 編輯配置

# 3. 測試配置
python diagnose.py

# 4. 啟動 Bot
python main.py --mode polling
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
│   ├── prompt_manager.py      # 提示詞管理
│   ├── tunnel_service.py      # Tunnel 服務
│   └── file_manager.py        # 文件管理（安全訪問）
├── tests/                     # 測試工具目錄
│   ├── __init__.py
│   ├── test_config.py         # 配置測試工具
│   ├── test_claude_cli.py     # CLI 測試工具
│   └── test_prompts.py        # 提示詞測試工具
├── .env                       # 環境變量配置
├── .env.example               # 環境變量示例
├── prompts.json               # 提示詞配置文件
├── requirements.txt           # Python 依賴
├── main.py                    # 主程序入口
├── diagnose.py                # 診斷工具
├── setup.sh                   # 快速設置腳本
├── start.sh                   # 快速啟動腳本
├── README.md                  # 項目說明（本文件）
└── SETUP.md                   # 安裝配置步驟
```

## ⚙️ 配置說明

### 核心配置

| 配置項 | 說明 | 範例 |
|-------|------|------|
| `TELEGRAM_BOT_TOKEN` | Telegram Bot Token | `123456:ABC-DEF...` |
| `CLAUDE_MODE` | Claude 模式 | `cli`（免費）或 `api`（付費） |
| `CLAUDE_WORKING_DIR` | Claude 工作目錄（CLI 模式必填） | `/Users/name/project` |

### 工作目錄說明

`CLAUDE_WORKING_DIR` 是 Claude 執行命令的目錄，就像在終端中：

```bash
cd /Users/name/project  # ← CLAUDE_WORKING_DIR
claude "列出當前目錄的文件"
```

Claude 會在這個目錄下執行所有操作，可以訪問該目錄及其子目錄中的文件。

### API 模式額外配置

| 配置項 | 說明 | 預設值 |
|-------|------|--------|
| `CLAUDE_API_KEY` | Claude API Key（必填） | - |
| `CLAUDE_MODEL` | Claude 模型 | `claude-sonnet-4-5-20250929` |

### CLI 模式額外配置

| 配置項 | 說明 | 預設值 |
|-------|------|--------|
| `CLAUDE_CLI_PATH` | CLI 命令路徑 | `claude` |
| `CLAUDE_CLI_TIMEOUT` | CLI 超時時間（秒） | `120` |

### 可選配置

| 配置項 | 說明 | 預設值 |
|-------|------|--------|
| `ALLOWED_USERS` | 允許的用戶 ID（逗號分隔）| 空（允許所有） |
| `ALLOWED_GROUPS` | 允許的群組 ID（逗號分隔）| 空（允許所有） |
| `READ_ONLY_MODE` | 唯讀模式 | `true` |
| `SYSTEM_PROMPT_KEY` | 系統提示詞模板 | `default` |
| `TUNNEL_SERVICE` | Tunnel 服務 | `serveo` |
| `WEBHOOK_PORT` | Webhook 端口 | `8443` |

## 🎨 系統提示詞管理

本專案支持自定義系統提示詞，可以根據不同使用場景切換 Claude 的角色和行為。

### 內建提示詞模板

| Key | 名稱 | 適用場景 |
|-----|------|---------|
| `default` | 預設技術助手 | 一般技術問答 |
| `code_reviewer` | 代碼審查助手 | 代碼審查、質量分析 |
| `documentation` | 文檔助手 | 代碼文檔、API 說明 |
| `debugging` | 調試助手 | 問題排查、錯誤分析 |
| `architect` | 架構助手 | 系統架構、設計模式 |

### 切換提示詞

在 `.env` 中設置：
```bash
SYSTEM_PROMPT_KEY=code_reviewer  # 切換到代碼審查模式
```

### 查看提示詞

```bash
# 列出所有可用的提示詞
python tests/test_prompts.py

# 查看特定提示詞的詳細內容
python tests/test_prompts.py code_reviewer
```

### 自定義提示詞

編輯 `prompts.json` 文件，添加或修改提示詞模板。支持變量替換：
- `{context_info}` - 自動替換為上下文信息（工作目錄、允許的目錄等）

範例：
```json
{
  "my_custom": {
    "name": "我的自定義助手",
    "description": "專門用於我的特定需求",
    "prompt": "你是我的專屬助手...\n\n{context_info}"
  }
}
```

> 💡 提示：最多可以定義 5 個不同的提示詞模板。

## 📖 使用指南

### 基本命令

- `/start` - 開始使用，顯示歡迎訊息
- `/help` - 查看幫助訊息
- `/clear` - 清除對話歷史
- `/list [目錄]` - 列出允許訪問的文件

### 使用範例

#### 1. 詢問技術問題
```
Python 中如何讀取 JSON 文件？
```

#### 2. 分析項目文件
```
請分析 index.php 的代碼
```
Claude 會在你設置的工作目錄中查找並分析 `index.php`。

#### 3. 使用絕對路徑
```
請分析 /Users/monica/project/src/main.py
```

#### 4. 列出目錄內容
```
列出當前目錄的所有 PHP 文件
```

## 🔒 安全性說明

### 唯讀模式

預設啟用唯讀模式（`READ_ONLY_MODE=true`），Claude 只能：
- ✅ 讀取文件
- ✅ 列出目錄
- ✅ 獲取文件信息
- ❌ 創建、修改或刪除文件

### 目錄訪問控制

只能訪問 `CLAUDE_WORKING_DIR` 及其子目錄。任何訪問其他位置的嘗試都會被拒絕。

### 用戶訪問控制

**開發測試**：留空 `ALLOWED_USERS` 和 `ALLOWED_GROUPS`，允許所有人使用

**生產環境**：設置具體的用戶/群組 ID
```bash
ALLOWED_USERS=123456789,987654321
ALLOWED_GROUPS=-1001234567890
```

> 💡 提示：群組 ID 通常是負數，可以通過將 bot 加入群組並查看日誌獲取。

## 🌐 部署模式

### Polling 模式（推薦用於開發）

```bash
python main.py --mode polling
```

- ✅ 配置簡單
- ✅ 無需公網 IP
- ⚠️ 需要保持運行

### Webhook 模式（推薦用於生產）

```bash
python main.py --mode webhook
```

需要配置 tunnel 服務或公網 URL。

#### Serveo（免費，推薦）

```bash
TUNNEL_SERVICE=serveo
SERVEO_SUBDOMAIN=my-bot  # 可選
```

#### Ngrok

```bash
brew install ngrok  # 安裝 ngrok
TUNNEL_SERVICE=ngrok
```

#### 自定義 URL

```bash
TUNNEL_SERVICE=custom
WEBHOOK_URL=https://your-domain.com
```

## 🐛 故障排除

### Bot 無回應

**檢查項目**：
1. Bot Token 是否正確
2. 網絡連接是否正常
3. 查看終端日誌輸出

### Claude CLI 不可用（CLI 模式）

**解決方案**：
```bash
# 1. 檢查 CLI 是否安裝
claude --version

# 2. 檢查是否已登錄
claude login

# 3. 測試 CLI
python tests/test_claude_cli.py

# 4. 運行診斷
python diagnose.py
```

### 無法訪問文件

**原因**：文件不在工作目錄中

**解決方案**：
1. 確認 `CLAUDE_WORKING_DIR` 設置正確
2. 確認文件在工作目錄或其子目錄中
3. 運行診斷：`python diagnose.py`

### Webhook 連接失敗

**解決方案**：
1. 切換到 Polling 模式：`python main.py --mode polling`
2. 嘗試其他 tunnel 服務：`--tunnel ngrok`
3. 檢查防火牆設置

### API 錯誤（API 模式）

**常見錯誤**：
- `403 - credit balance too low`：需要購買 API credits
- `401 - unauthorized`：API Key 無效或過期

**解決方案**：
1. 確認 API Key 有效
2. 檢查 Console 中的額度
3. 查看錯誤日誌詳細信息

## 🛠️ 開發指南

### 添加新命令

在 `modules/telegram_bot.py` 中添加新的 handler：

```python
async def my_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
    """處理自定義命令"""
    await update.message.reply_text("自定義回覆")
```

### 自定義文件處理

修改 `modules/file_manager.py` 中的邏輯。

### 調整 Claude 行為

編輯 `modules/claude_cli_client.py` 或 `modules/claude_api_client.py` 中的 system prompt。

### 添加新的 Tunnel 服務

在 `modules/tunnel_service.py` 中實現新的 `TunnelService` 子類。

## 🧪 測試工具

```bash
# 配置測試
python tests/test_config.py

# CLI 測試
python tests/test_claude_cli.py

# 提示詞測試
python tests/test_prompts.py

# 完整診斷
python diagnose.py
```

## 📝 常見使用場景

### 場景 1：單項目開發

```bash
# 設置項目目錄
CLAUDE_WORKING_DIR=/Users/monica/my-project

# 在 Telegram 中使用相對路徑
"請分析 src/index.js"
"列出 config 目錄下的文件"
```

### 場景 2：多項目切換

如果需要訪問多個項目，有兩種方式：

**方式 1：修改配置**
```bash
# 修改 .env 中的 CLAUDE_WORKING_DIR
# 重啟 Bot
```

**方式 2：使用絕對路徑**
```
請分析 /Users/monica/project2/main.py
```

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📄 授權

MIT License

## 🙏 致謝

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- [Anthropic Claude](https://www.anthropic.com/)
- [Serveo](https://serveo.net/)

---

**享受使用 Claude 的樂趣！🎉**

更多詳細的安裝和配置步驟，請查看 [SETUP.md](SETUP.md)
