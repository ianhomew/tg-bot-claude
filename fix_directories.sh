#!/bin/bash
# 快速修復目錄配置腳本

echo "🔧 目錄配置修復工具"
echo "===================="
echo ""

# 檢查 .env 文件是否存在
if [ ! -f .env ]; then
    echo "❌ .env 文件不存在"
    echo "正在創建..."
    cp .env.example .env
    echo "✅ 已創建 .env 文件"
    echo ""
fi

# 顯示當前配置
echo "📋 當前的 ALLOWED_DIRECTORIES 配置："
grep "^ALLOWED_DIRECTORIES=" .env || echo "  (未設置)"
echo ""

# 詢問用戶想要添加的目錄
echo "請輸入你想要 Claude 訪問的目錄（多個目錄用逗號分隔）："
echo "例如：/Users/monica/Documents/project1,/Users/monica/work"
echo ""
read -p "目錄路徑: " user_dirs

if [ -z "$user_dirs" ]; then
    echo "❌ 未輸入目錄，取消操作"
    exit 1
fi

# 驗證目錄是否存在
echo ""
echo "🔍 驗證目錄..."
IFS=',' read -ra DIRS <<< "$user_dirs"
all_valid=true
for dir in "${DIRS[@]}"; do
    dir=$(echo "$dir" | xargs)  # 去除空格
    if [ -d "$dir" ]; then
        echo "  ✅ $dir"
    else
        echo "  ❌ $dir (不存在)"
        all_valid=false
    fi
done

if [ "$all_valid" = false ]; then
    echo ""
    read -p "有目錄不存在，是否繼續？(y/N): " confirm
    if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
        echo "取消操作"
        exit 1
    fi
fi

# 更新 .env 文件
echo ""
echo "📝 更新 .env 文件..."

# 備份原文件
cp .env .env.backup
echo "  ✅ 已備份為 .env.backup"

# 更新配置
if grep -q "^ALLOWED_DIRECTORIES=" .env; then
    # 已存在，替換
    sed -i.tmp "s|^ALLOWED_DIRECTORIES=.*|ALLOWED_DIRECTORIES=$user_dirs|" .env
    rm .env.tmp 2>/dev/null
    echo "  ✅ 已更新 ALLOWED_DIRECTORIES"
else
    # 不存在，添加
    echo "ALLOWED_DIRECTORIES=$user_dirs" >> .env
    echo "  ✅ 已添加 ALLOWED_DIRECTORIES"
fi

echo ""
echo "✅ 配置已更新！"
echo ""
echo "📋 新的配置："
grep "^ALLOWED_DIRECTORIES=" .env
echo ""
echo "⚠️  重要：如果 Bot 正在運行，請重啟 Bot："
echo "   1. 按 Ctrl+C 停止 Bot"
echo "   2. 運行：python main.py --mode polling"
echo ""
echo "💡 驗證配置："
echo "   python diagnose.py"
