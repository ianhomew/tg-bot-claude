# 安裝配置指南

本指南將引導你完成 Telegram Claude Bot 的安裝和配置。

## 📋 目錄

- [前置準備](#前置準備)
- [安裝步驟](#安裝步驟)
- [CLI 模式配置](#cli-模式配置推薦免費)
- [API 模式配置](#api-模式配置付費)
- [啟動和測試](#啟動和測試)
- [常見問題](#常見問題)

## 前置準備

### 1. Python 環境

確保已安裝 Python 3.8 或更高版本：

```bash
python3 --version
```

### 2. 獲取 Telegram Bot Token

1. 在 Telegram 中找到 [@BotFather](https://t.me/botfather)
2. 發送 `/newbot` 命令
3. 按提示設置 bot 名稱和用戶名
4. 複製獲得的 Token（格式：`123456:ABC-DEF...`）
5. 保存好這個 Token，稍後需要用到

### 3. 根據模式選擇

選擇以下其中一種模式：

**CLI 模式**（推薦，免費）：
- 安裝 Claude Code CLI
- 登錄 Claude 帳號

**API 模式**（付費）：
- 訪問 [Anthropic Console](https://console.anthropic.com/)
- 購買 API credits（最低 $5）
- 創建 API Key

---

## 安裝步驟

### 1. 下載項目

```bash
# 克隆或下載項目到本地
cd /path/to/your/projects
git clone <repository-url>
cd tg-bot-claude
```

或直接解壓下載的 zip 文件。

### 2. 創建虛擬環境（推薦）

```bash
# 創建虛擬環境
python3 -m venv venv

# 激活虛擬環境
# macOS/Linux:
source venv/bin/activate

# Windows:
# venv\Scripts\activate
```

### 3. 安裝依賴

```bash
pip install -r requirements.txt
```

如果遇到安裝問題，嘗試：
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## CLI 模式配置（推薦，免費）

### 步驟 1：安裝 Claude Code CLI

如果還沒有安裝：

1. 訪問 [Claude Code 下載頁面](https://claude.ai/download)
2. 下載並安裝適合你系統的版本
3. 驗證安裝：

```bash
claude --version
```

應該看到類似輸出：
```
Claude CLI version 0.x.x
```

### 步驟 2：登錄 Claude

```bash
claude login
```

這會打開瀏覽器，讓你登錄 Claude.ai 帳號（可以使用免費帳號）。

驗證登錄成功：
```bash
claude "你好"
```

應該看到 Claude 的回覆。

### 步驟 3：創建配置文件

```bash
cp .env.example .env
```

### 步驟 4：編輯配置

使用你喜歡的編輯器打開 `.env`：

```bash
nano .env
# 或
vim .env
# 或
code .env
```

**最簡配置**（只需要修改這三個配置）：

```bash
# 1. 你的 Telegram Bot Token（必填）
TELEGRAM_BOT_TOKEN=你的_telegram_bot_token_粘貼在這裡

# 2. 選擇 CLI 模式（免費）
CLAUDE_MODE=cli

# 3. 設置工作目錄（必填）
# 這是 Claude 執行命令的目錄，就像你 cd 到這個目錄然後運行 claude 命令
CLAUDE_WORKING_DIR=/Users/你的用戶名/你的項目目錄
```

**完整配置範例**：

```bash
# Telegram Bot
TELEGRAM_BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11

# Claude 模式
CLAUDE_MODE=cli

# 工作目錄（你的項目所在目錄）
CLAUDE_WORKING_DIR=/Users/monica/Documents/my-project

# 可選配置（一般不需要改）
CLAUDE_CLI_PATH=claude
CLAUDE_CLI_TIMEOUT=120
READ_ONLY_MODE=true
```

### 步驟 5：測試配置

運行診斷工具：

```bash
python diagnose.py
```

如果所有檢查都通過（✅），說明配置成功！

如果有錯誤（❌），按照提示修復。

### 步驟 6：啟動 Bot

```bash
python main.py --mode polling
```

看到以下輸出說明成功：
```
╔══════════════════════════════════════════════════════╗
║       Telegram Claude Bot - 技術助手               ║
╚══════════════════════════════════════════════════════╝

📋 當前配置：
  💻 Claude 模式：CLI (免費)
  📁 工作目錄：/Users/monica/Documents/my-project
  ✅ 唯讀模式：是

✅ Bot 已啟動！(Polling 模式)
```

### 步驟 7：在 Telegram 中測試

1. 在 Telegram 中搜索你的 bot 用戶名
2. 點擊 "Start" 或發送 `/start`
3. 發送一個問題測試：
   ```
   Python 中如何讀取文件？
   ```

如果 Bot 正常回覆，配置成功！🎉

---

## API 模式配置（付費）

### 步驟 1：購買 API Credits

1. 訪問 [Anthropic Console](https://console.anthropic.com/)
2. 註冊或登錄帳號
3. 在 "Billing" 中購買 credits（最低 $5）

### 步驟 2：創建 API Key

1. 在 Console 中找到 "API Keys"
2. 點擊 "Create Key"
3. 複製生成的 API Key（格式：`sk-ant-api...`）
4. **重要**：保存好這個 Key，無法再次查看

### 步驟 3：創建配置文件

```bash
cp .env.example .env
```

### 步驟 4：編輯配置

```bash
nano .env
```

**API 模式配置**：

```bash
# 1. Telegram Bot Token（必填）
TELEGRAM_BOT_TOKEN=你的_telegram_bot_token

# 2. 選擇 API 模式
CLAUDE_MODE=api

# 3. Claude API Key（必填）
CLAUDE_API_KEY=sk-ant-api...你的_api_key

# 4. 工作目錄（可選，API 模式下用於文件訪問）
CLAUDE_WORKING_DIR=/Users/你的用戶名/你的項目目錄

# 可選配置
CLAUDE_MODEL=claude-sonnet-4-5-20250929
READ_ONLY_MODE=true
```

### 步驟 5：測試配置

```bash
python tests/test_config.py
```

應該看到：
```
✅ 通過 - Claude
   🌐 當前模式：API (付費)
   ✅ API Key 已設置
   ✅ 模型：claude-sonnet-4-5-20250929
```

### 步驟 6：啟動 Bot

```bash
python main.py --mode polling
```

看到 "🌐 Claude 模式：API (付費)" 說明配置成功。

---

## 啟動和測試

### 啟動方式

#### Polling 模式（推薦用於開發）

```bash
python main.py --mode polling
```

- ✅ 簡單易用
- ✅ 無需公網 IP
- ✅ 適合開發和個人使用

#### Webhook 模式（適合生產環境）

```bash
python main.py --mode webhook
```

需要額外配置 tunnel 服務或公網 URL。

**使用 Serveo（免費）**：
```bash
# .env 中設置
TUNNEL_SERVICE=serveo
SERVEO_SUBDOMAIN=my-custom-bot  # 可選

# 啟動
python main.py --mode webhook
```

**使用 Ngrok**：
```bash
# 安裝 ngrok
brew install ngrok

# .env 中設置
TUNNEL_SERVICE=ngrok

# 啟動
python main.py --mode webhook
```

### 測試工具

#### 1. 配置測試
```bash
python tests/test_config.py
```
檢查所有配置是否正確。

#### 2. CLI 測試（僅 CLI 模式）
```bash
python tests/test_claude_cli.py
```
測試 Claude CLI 是否正常工作。

#### 3. 完整診斷
```bash
python diagnose.py
```
全面檢查配置、目錄、權限等。

### 基本使用

在 Telegram 中：

**命令列表**：
- `/start` - 開始使用
- `/help` - 查看幫助
- `/clear` - 清除對話歷史
- `/list [目錄]` - 列出文件

**使用範例**：

1. **一般提問**：
   ```
   Python 中如何處理異常？
   ```

2. **分析項目文件**（使用相對路徑）：
   ```
   請分析 src/index.js 的代碼
   ```

3. **使用絕對路徑**：
   ```
   請分析 /Users/monica/project/main.py
   ```

4. **列出目錄**：
   ```
   列出當前目錄的所有 Python 文件
   ```

---

## 常見問題

### Q1: 如何確認我的配置正確？

**A:** 依次運行以下命令：

```bash
# 1. 測試配置
python tests/test_config.py

# 2. 測試 CLI（CLI 模式）
python tests/test_claude_cli.py

# 3. 完整診斷
python diagnose.py
```

所有檢查都應該顯示 ✅。

### Q2: CLI 模式：Bot 回覆「Claude CLI 不可用」

**A:** 按順序檢查：

```bash
# 1. 檢查是否安裝
claude --version

# 2. 檢查是否登錄
claude login

# 3. 測試 CLI
claude "你好"

# 4. 測試 CLI 工具
python tests/test_claude_cli.py

# 5. 檢查配置
python diagnose.py
```

### Q3: 如何切換不同的提示詞模板？

**A:** 修改 `.env` 文件中的 `SYSTEM_PROMPT_KEY`：

```bash
# 編輯 .env
nano .env

# 修改提示詞 key
SYSTEM_PROMPT_KEY=code_reviewer  # 切換到代碼審查模式

# 保存後重啟 Bot
python main.py --mode polling
```

可用的提示詞：
- `default` - 預設技術助手
- `code_reviewer` - 代碼審查助手
- `documentation` - 文檔助手
- `debugging` - 調試助手
- `architect` - 架構助手

查看所有提示詞：`python tests/test_prompts.py`

### Q4: 如何自定義提示詞？

**A:** 編輯 `prompts.json` 文件：

```bash
# 編輯提示詞配置
nano prompts.json
```

添加自定義提示詞：
```json
{
  "my_custom": {
    "name": "我的自定義助手",
    "description": "專門用於我的特定需求",
    "prompt": "你是我的專屬助手...\n\n{context_info}"
  }
}
```

在 `.env` 中使用：
```bash
SYSTEM_PROMPT_KEY=my_custom
```

### Q5: 如何修改工作目錄？

**A:** 修改 `.env` 文件：

```bash
# 編輯 .env
nano .env

# 找到這一行並修改
CLAUDE_WORKING_DIR=/新的/項目/目錄

# 保存後重啟 Bot
python main.py --mode polling
```

### Q6: API 模式：餘額不足錯誤

**A:**

```bash
# 檢查 Console 中的 credits 餘額
# 如果餘額不足，需要充值

# 或切換到免費的 CLI 模式
CLAUDE_MODE=cli
```

### Q7: Bot 沒有回應

**A:** 檢查：

1. **Token 是否正確**：
   ```bash
   # 在 .env 中確認 TELEGRAM_BOT_TOKEN
   ```

2. **Bot 是否在運行**：
   ```bash
   # 終端應該顯示 "Bot 已啟動"
   ```

3. **網絡連接**：
   ```bash
   # 確保能訪問 Telegram API
   curl https://api.telegram.org
   ```

4. **查看日誌**：
   終端中會顯示詳細的錯誤信息

### Q8: 無法訪問項目文件

**A:**

```bash
# 1. 確認工作目錄設置正確
python diagnose.py

# 2. 確認文件在工作目錄中
ls /你的/工作/目錄

# 3. 在 Telegram 中使用完整路徑測試
請列出 /完整/路徑/到/文件
```

### Q9: 如何設置訪問控制？

**A:** 在 `.env` 中設置：

```bash
# 只允許特定用戶
ALLOWED_USERS=123456789,987654321

# 只允許特定群組
ALLOWED_GROUPS=-1001234567890,-1009876543210
```

獲取用戶/群組 ID：
1. 暫時允許所有人（留空配置）
2. 啟動 Bot
3. 在 Telegram 中發送消息
4. 查看終端日誌，會顯示 user_id 和 chat_id

### Q8: Webhook 模式連接失敗

**A:**

1. **先用 Polling 模式測試**：
   ```bash
   python main.py --mode polling
   ```

2. **如果 Polling 正常，再配置 Webhook**：
   ```bash
   # 使用 Serveo（免費）
   TUNNEL_SERVICE=serveo
   python main.py --mode webhook
   ```

3. **查看錯誤日誌**：
   終端會顯示連接錯誤的詳細信息

### Q9: 如何更新 Bot？

**A:**

```bash
# 1. 停止 Bot（Ctrl+C）

# 2. 拉取更新（如果使用 git）
git pull

# 3. 更新依賴
pip install -r requirements.txt --upgrade

# 4. 重新啟動
python main.py --mode polling
```

### Q10: 如何在後台運行 Bot？

**A:**

使用 `nohup` 或 `screen`：

```bash
# 使用 nohup
nohup python main.py --mode polling > bot.log 2>&1 &

# 查看日誌
tail -f bot.log

# 停止
ps aux | grep main.py
kill <進程ID>
```

或使用 `screen`：

```bash
# 創建 screen 會話
screen -S telegram-bot

# 啟動 Bot
python main.py --mode polling

# 分離會話（Ctrl+A, D）

# 重新連接
screen -r telegram-bot
```

---

## 進階配置

### 環境變量完整列表

```bash
# === 必需配置 ===
TELEGRAM_BOT_TOKEN=          # Telegram Bot Token
CLAUDE_MODE=cli              # cli 或 api

# === CLI 模式必需 ===
CLAUDE_WORKING_DIR=          # 工作目錄

# === API 模式必需 ===
CLAUDE_API_KEY=              # Claude API Key

# === 可選配置 ===
# Claude API
CLAUDE_MODEL=claude-sonnet-4-5-20250929

# Claude CLI
CLAUDE_CLI_PATH=claude
CLAUDE_CLI_TIMEOUT=120

# 訪問控制
ALLOWED_USERS=
ALLOWED_GROUPS=
READ_ONLY_MODE=true

# Webhook
WEBHOOK_PORT=8443
WEBHOOK_URL=

# Tunnel
TUNNEL_SERVICE=serveo
SERVEO_SUBDOMAIN=
```

### 日誌級別

修改代碼中的日誌級別：

```python
# main.py
logging.basicConfig(
    level=logging.DEBUG,  # 改為 DEBUG 查看詳細日誌
    # level=logging.INFO,  # 默認級別
    # level=logging.WARNING,  # 只顯示警告
)
```

---

## 獲取幫助

- 📖 查看 [README.md](README.md) 了解項目詳情
- 🐛 遇到問題請提交 Issue
- 💡 查看終端日誌獲取詳細錯誤信息

---

**配置完成！開始享受 Claude Bot 吧！🎉**
