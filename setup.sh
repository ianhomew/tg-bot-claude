#!/bin/bash
# 快速設置腳本

echo "🚀 Telegram Claude Bot 設置向導"
echo "================================"
echo ""

# 檢查 Python 版本
echo "📌 檢查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 python3，請先安裝 Python 3.8+"
    exit 1
fi

python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Python 版本：$python_version"
echo ""

# 檢查 pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ 未找到 pip3，請先安裝 Python 和 pip"
    exit 1
fi

# 創建虛擬環境（可選）
read -p "是否創建虛擬環境？(推薦) (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "📦 創建虛擬環境..."
    python3 -m venv venv
    echo "   ✅ 虛擬環境已創建在 ./venv"
    echo ""

    # 啟動虛擬環境
    source venv/bin/activate
    echo "   ✅ 虛擬環境已激活"
    echo ""
fi

# 安裝依賴
echo "📦 安裝依賴..."
pip3 install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "   ✅ 依賴安裝完成！"
else
    echo "   ❌ 依賴安裝失敗"
    exit 1
fi
echo ""

# 創建 .env 文件
if [ ! -f .env ]; then
    echo "📝 創建 .env 配置文件..."
    cp .env.example .env
    echo "   ✅ .env 文件已創建"
    echo ""
else
    echo "✅ .env 文件已存在"
    echo ""
fi

# 提示配置信息
echo "⚙️  配置說明："
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "請編輯 .env 文件並填寫以下配置："
echo ""
echo "1️⃣  TELEGRAM_BOT_TOKEN（必填）"
echo "   從 @BotFather 獲取你的 Bot Token"
echo ""
echo "2️⃣  CLAUDE_MODE（必填）"
echo "   • cli - 免費模式（推薦）"
echo "   • api - 付費模式"
echo ""
echo "3️⃣  CLAUDE_WORKING_DIR（CLI 模式必填）"
echo "   設置你的項目目錄，例如："
echo "   CLAUDE_WORKING_DIR=/Users/你的用戶名/你的項目"
echo ""
echo "4️⃣  CLAUDE_API_KEY（API 模式必填）"
echo "   從 Anthropic Console 獲取 API Key"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 檢查 Claude CLI（如果選擇 CLI 模式）
echo "💻 檢查 Claude Code CLI..."
if command -v claude &> /dev/null; then
    claude_version=$(claude --version 2>&1)
    echo "   ✅ Claude CLI 已安裝：$claude_version"
    echo "   💡 記得運行 'claude login' 登錄"
else
    echo "   ⚠️  未找到 Claude CLI"
    echo "   如果要使用 CLI 模式（免費），請先安裝："
    echo "   https://claude.ai/download"
fi
echo ""

# 檢查 SSH（用於 Serveo）
if command -v ssh &> /dev/null; then
    echo "✅ SSH 已安裝（可以使用 Serveo tunnel）"
else
    echo "⚠️  未找到 SSH，Serveo tunnel 將無法使用"
fi
echo ""

echo "✨ 基本設置完成！"
echo ""
echo "📋 後續步驟："
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "1. 編輯 .env 文件並填寫配置"
echo "   nano .env"
echo ""
echo "2. 測試配置"
echo "   python diagnose.py"
echo ""
echo "3. 啟動 Bot"
echo "   python main.py --mode polling"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 需要幫助？"
echo "   • 查看 README.md 了解項目詳情"
echo "   • 查看 SETUP.md 了解詳細配置步驟"
echo ""
