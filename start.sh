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
MISSING_DEPS=0

# 檢查關鍵依賴
for package in python-telegram-bot md2tgmd python-dotenv; do
    if ! pip list | grep -q "^${package}"; then
        MISSING_DEPS=1
        break
    fi
done

if [ $MISSING_DEPS -eq 1 ]; then
    echo "⚠️  依賴未完整安裝，正在安裝..."
    pip install -r requirements.txt
else
    echo "✓ 依賴已安裝"
fi

echo ""
echo "✅ 環境準備完成"
echo ""

# 啟動 Bot
python main.py --mode polling

# 腳本結束時自動退出虛擬環境
deactivate
