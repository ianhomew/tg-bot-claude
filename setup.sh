#!/bin/bash
# 快速設置腳本

echo "🚀 Telegram Claude Bot 設置向導"
echo "================================"
echo ""

# 檢查 Python 版本
echo "📌 檢查 Python 版本..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Python 版本：$python_version"

# 檢查 pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ 未找到 pip3，請先安裝 Python 和 pip"
    exit 1
fi

# 創建虛擬環境（可選）
read -p "是否創建虛擬環境？(y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "📦 創建虛擬環境..."
    python3 -m venv venv
    echo "   虛擬環境已創建在 ./venv"
    echo "   使用 'source venv/bin/activate' 啟動虛擬環境"
    echo ""

    # 啟動虛擬環境
    source venv/bin/activate
fi

# 安裝依賴
echo "📦 安裝依賴..."
pip3 install -r requirements.txt
echo "   依賴安裝完成！"
echo ""

# 創建 .env 文件
if [ ! -f .env ]; then
    echo "📝 創建 .env 配置文件..."
    cp .env.example .env
    echo "   .env 文件已創建"
    echo ""
    echo "⚠️  請編輯 .env 文件並填寫以下配置："
    echo "   1. TELEGRAM_BOT_TOKEN（從 @BotFather 獲取）"
    echo "   2. CLAUDE_API_KEY（從 Anthropic Console 獲取）"
    echo "   3. ALLOWED_DIRECTORIES（允許訪問的目錄）"
    echo ""
else
    echo "✅ .env 文件已存在"
    echo ""
fi

# 檢查 SSH（用於 Serveo）
if command -v ssh &> /dev/null; then
    echo "✅ SSH 已安裝（可以使用 Serveo）"
else
    echo "⚠️  未找到 SSH，Serveo tunnel 將無法使用"
fi
echo ""

echo "✨ 設置完成！"
echo ""
echo "📋 後續步驟："
echo "   1. 編輯 .env 文件並填寫必要配置"
echo "   2. 運行 'python main.py --mode polling' 啟動 Bot"
echo ""
echo "💡 需要幫助？查看 README.md"
