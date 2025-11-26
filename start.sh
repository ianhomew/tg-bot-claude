#!/bin/bash
# Telegram Claude Bot 啟動腳本

cd "$(dirname "$0")"

echo "🚀 啟動 Telegram Claude Bot"
echo ""

# 檢查虛擬環境
if [ ! -d "venv" ]; then
    echo "❌ 虛擬環境不存在"
    echo "請先運行：python3 -m venv venv"
    exit 1
fi

# 激活虛擬環境
echo "📦 激活虛擬環境..."
source venv/bin/activate

# 檢查依賴
echo "🔍 檢查依賴..."
pip list | grep -q python-telegram-bot
if [ $? -ne 0 ]; then
    echo "⚠️  依賴未安裝，正在安裝..."
    pip install -r requirements.txt
fi

echo ""
echo "✅ 環境準備完成"
echo ""

# 啟動 Bot
python main.py --mode polling

# 腳本結束時自動退出虛擬環境
deactivate
