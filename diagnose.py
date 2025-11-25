#!/usr/bin/env python3
"""
診斷工具 - 檢查配置和常見問題
"""
import os
import sys
from pathlib import Path

def check_env_file():
    """檢查 .env 文件"""
    print("\n" + "=" * 60)
    print("1️⃣ 檢查 .env 文件")
    print("=" * 60)

    env_path = Path(".env")

    if not env_path.exists():
        print("❌ .env 文件不存在！")
        print("\n解決方案：")
        print("  cp .env.example .env")
        return False

    print("✅ .env 文件存在")

    # 讀取並顯示關鍵配置
    print("\n📋 當前配置：")
    with open(env_path, 'r') as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):
                if 'TOKEN' in line or 'KEY' in line:
                    # 隱藏敏感信息
                    key, value = line.split('=', 1) if '=' in line else (line, '')
                    if value:
                        masked = value[:10] + '...' if len(value) > 10 else value
                        print(f"  {key}={masked}")
                else:
                    print(f"  {line}")

    return True


def check_working_directory():
    """檢查工作目錄配置"""
    print("\n" + "=" * 60)
    print("2️⃣ 檢查工作目錄")
    print("=" * 60)

    # 重新加載環境變量
    from dotenv import load_dotenv
    load_dotenv(override=True)

    working_dir = os.getenv('CLAUDE_WORKING_DIR', '')

    if not working_dir:
        print("❌ CLAUDE_WORKING_DIR 未設置！")
        print("\n💡 這是必須的配置，請在 .env 中設置：")
        print("   CLAUDE_WORKING_DIR=/path/to/your/project")
        return False

    print(f"📁 工作目錄：{working_dir}")

    # 移除可能的引號
    working_dir = working_dir.strip('"').strip("'")

    # 展開 ~ 和環境變量
    expanded = os.path.expanduser(os.path.expandvars(working_dir))
    if expanded != working_dir:
        print(f"  展開後：{expanded}")
        working_dir = expanded

    # 檢查是否存在
    if not os.path.exists(working_dir):
        print(f"  ❌ 目錄不存在！")
        return False

    if not os.path.isdir(working_dir):
        print(f"  ❌ 路徑存在但不是目錄")
        return False

    print(f"  ✅ 目錄存在")

    # 測試讀取權限
    try:
        os.listdir(working_dir)
        print(f"  ✅ 有讀取權限")
    except PermissionError:
        print(f"  ❌ 沒有讀取權限！")
        return False

    # 列出目錄內容示例
    try:
        files = os.listdir(working_dir)[:5]  # 只顯示前 5 個
        if files:
            print(f"\n  📂 目錄內容示例：")
            for f in files:
                print(f"     - {f}")
            if len(os.listdir(working_dir)) > 5:
                print(f"     ... 還有 {len(os.listdir(working_dir)) - 5} 個文件/目錄")
    except:
        pass

    return True


def check_config_loading():
    """檢查配置加載"""
    print("\n" + "=" * 60)
    print("3️⃣ 檢查配置加載")
    print("=" * 60)

    try:
        # 強制重新加載
        if 'config' in sys.modules:
            del sys.modules['config']
        if 'config.config' in sys.modules:
            del sys.modules['config.config']

        from config import Config

        print("✅ 配置模塊加載成功")

        # 顯示加載的配置
        print(f"\n📋 加載的配置：")
        print(f"  Claude 模式：{Config.CLAUDE_MODE}")
        print(f"  唯讀模式：{Config.READ_ONLY_MODE}")
        print(f"  允許的目錄數量：{len(Config.ALLOWED_DIRECTORIES)}")

        if Config.ALLOWED_DIRECTORIES:
            print(f"\n  允許的目錄：")
            for i, directory in enumerate(Config.ALLOWED_DIRECTORIES, 1):
                print(f"    {i}. {directory}")
        else:
            print(f"  ❌ 沒有加載到任何允許的目錄！")
            return False

        return True

    except Exception as e:
        print(f"❌ 配置加載失敗：{str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_path_check():
    """測試路徑檢查功能"""
    print("\n" + "=" * 60)
    print("4️⃣ 測試路徑檢查功能")
    print("=" * 60)

    try:
        from config import Config

        # 測試一些路徑
        test_paths = [
            "/Users/monica/Documents/temp/tg-bot-claude",
            "/Users/monica/Documents/dnmp/www/open_api",
            "/etc/passwd"  # 應該被拒絕
        ]

        print("\n測試路徑：")
        for path in test_paths:
            is_allowed = Config.is_path_allowed(path)
            status = "✅ 允許" if is_allowed else "❌ 拒絕"
            print(f"  {status} - {path}")

        return True

    except Exception as e:
        print(f"❌ 測試失敗：{str(e)}")
        return False


def suggest_fixes():
    """提供修復建議"""
    print("\n" + "=" * 60)
    print("💡 修復建議")
    print("=" * 60)

    print("\n如果你想切換到其他工作目錄（例如 /Users/monica/Documents/dnmp/www/open_api）：")
    print("\n1. 編輯 .env 文件：")
    print("   nano .env")
    print("\n2. 找到 CLAUDE_WORKING_DIR 這一行，修改為：")
    print("   CLAUDE_WORKING_DIR=/Users/monica/Documents/dnmp/www/open_api")
    print("\n3. 保存並退出")
    print("\n4. 重啟 Bot（如果正在運行）：")
    print("   按 Ctrl+C 停止")
    print("   python main.py --mode polling")
    print("\n5. 重新運行診斷：")
    print("   python diagnose.py")
    print("\n💡 提示：CLAUDE_WORKING_DIR 就是 Claude 執行命令的目錄，就像你在終端中先 cd 到該目錄再運行 claude 命令。")


def main():
    print("\n🔍 Telegram Claude Bot - 診斷工具\n")

    results = {
        ".env 文件": check_env_file(),
        "工作目錄": check_working_directory(),
        "配置加載": check_config_loading(),
        "路徑檢查": test_path_check()
    }

    # 總結
    print("\n" + "=" * 60)
    print("📊 診斷結果")
    print("=" * 60)

    for name, passed in results.items():
        status = "✅" if passed else "❌"
        print(f"{status} {name}")

    all_passed = all(results.values())

    if all_passed:
        print("\n🎉 所有檢查通過！")
        print("\n如果 Bot 還是報錯，請：")
        print("1. 確保已經重啟 Bot")
        print("2. 把完整的錯誤訊息發給我")
    else:
        print("\n⚠️ 發現問題！")
        suggest_fixes()

    print("\n" + "=" * 60)


if __name__ == '__main__':
    main()
