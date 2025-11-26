#!/usr/bin/env python3
"""
配置測試腳本
檢查所有配置是否正確設置
"""
import sys
import os

# 添加父目錄到 Python 路徑
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Config


def test_telegram():
    """測試 Telegram 配置"""
    print("\n🤖 測試 Telegram Bot Token...")
    if not Config.TELEGRAM_BOT_TOKEN:
        print("   ❌ TELEGRAM_BOT_TOKEN 未設置")
        return False

    if len(Config.TELEGRAM_BOT_TOKEN) < 40:
        print(f"   ⚠️  Token 長度異常：{len(Config.TELEGRAM_BOT_TOKEN)} 字符")
        return False

    print(f"   ✅ Token 已設置（{len(Config.TELEGRAM_BOT_TOKEN)} 字符）")
    return True


def test_claude():
    """測試 Claude 配置"""
    print("\n🧠 測試 Claude 配置...")

    # 顯示當前模式
    mode_emoji = "💻" if Config.CLAUDE_MODE == "cli" else "🌐"
    mode_text = "CLI (免費)" if Config.CLAUDE_MODE == "cli" else "API (付費)"
    print(f"   {mode_emoji} 當前模式：{mode_text}")

    if Config.CLAUDE_MODE == "api":
        # 測試 API 模式
        if not Config.CLAUDE_API_KEY:
            print("   ❌ CLAUDE_API_KEY 未設置")
            return False

        if not Config.CLAUDE_API_KEY.startswith('sk-ant-'):
            print("   ⚠️  API Key 格式可能不正確（應以 'sk-ant-' 開頭）")
            return False

        print(f"   ✅ API Key 已設置")
        print(f"   📌 模型：{Config.CLAUDE_MODEL}")
        return True

    elif Config.CLAUDE_MODE == "cli":
        # 測試 CLI 模式
        import shutil
        if not shutil.which(Config.CLAUDE_CLI_PATH):
            print(f"   ❌ 找不到 Claude CLI：{Config.CLAUDE_CLI_PATH}")
            print("      請運行 'claude --version' 檢查是否已安裝")
            return False

        # 檢查是否已登錄
        import subprocess
        try:
            result = subprocess.run(
                [Config.CLAUDE_CLI_PATH, "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                print(f"   ✅ Claude CLI 已安裝：{result.stdout.strip()}")
                print(f"   💡 請確保已運行 'claude login' 登錄")
                return True
            else:
                print(f"   ❌ Claude CLI 執行失敗")
                return False
        except Exception as e:
            print(f"   ❌ 測試 Claude CLI 時發生錯誤：{str(e)}")
            return False

    else:
        print(f"   ❌ 不支持的模式：{Config.CLAUDE_MODE}")
        return False


def test_directories():
    """測試目錄配置"""
    print("\n📁 測試允許的目錄...")
    if not Config.ALLOWED_DIRECTORIES:
        print("   ❌ ALLOWED_DIRECTORIES 未設置")
        print("      Claude 將無法訪問任何文件")
        return False

    all_valid = True
    for directory in Config.ALLOWED_DIRECTORIES:
        if os.path.exists(directory):
            if os.path.isdir(directory):
                print(f"   ✅ {directory}")
            else:
                print(f"   ⚠️  {directory} (不是目錄)")
                all_valid = False
        else:
            print(f"   ❌ {directory} (不存在)")
            all_valid = False

    return all_valid


def test_access_control():
    """測試訪問控制"""
    print("\n🔒 測試訪問控制...")

    if Config.ALLOWED_USERS:
        print(f"   📌 允許的用戶：{len(Config.ALLOWED_USERS)} 個")
        for user_id in Config.ALLOWED_USERS[:3]:  # 只顯示前 3 個
            print(f"      - {user_id}")
        if len(Config.ALLOWED_USERS) > 3:
            print(f"      ... 還有 {len(Config.ALLOWED_USERS) - 3} 個")
    else:
        print("   ⚠️  ALLOWED_USERS 未設置（允許所有用戶）")

    if Config.ALLOWED_GROUPS:
        print(f"   📌 允許的群組：{len(Config.ALLOWED_GROUPS)} 個")
        for group_id in Config.ALLOWED_GROUPS[:3]:
            print(f"      - {group_id}")
        if len(Config.ALLOWED_GROUPS) > 3:
            print(f"      ... 還有 {len(Config.ALLOWED_GROUPS) - 3} 個")
    else:
        print("   ⚠️  ALLOWED_GROUPS 未設置（允許所有群組）")

    return True


def test_security():
    """測試安全設置"""
    print("\n🔐 測試安全設置...")
    print(f"   {'✅' if Config.READ_ONLY_MODE else '⚠️ '} 唯讀模式：{Config.READ_ONLY_MODE}")

    if not Config.READ_ONLY_MODE:
        print("      ⚠️  建議啟用唯讀模式以提高安全性")

    return True


def test_tunnel():
    """測試 Tunnel 配置"""
    print("\n🌐 測試 Tunnel 配置...")
    print(f"   📌 Tunnel 服務：{Config.TUNNEL_SERVICE}")

    if Config.TUNNEL_SERVICE == "serveo":
        # 檢查 SSH
        import shutil
        if shutil.which("ssh"):
            print("   ✅ SSH 已安裝（Serveo 可用）")
            if Config.SERVEO_SUBDOMAIN:
                print(f"   📌 子域名：{Config.SERVEO_SUBDOMAIN}")
        else:
            print("   ❌ SSH 未安裝（Serveo 不可用）")
            return False

    elif Config.TUNNEL_SERVICE == "ngrok":
        import shutil
        if shutil.which("ngrok"):
            print("   ✅ ngrok 已安裝")
        else:
            print("   ⚠️  ngrok 未安裝")
            print("      從 https://ngrok.com/download 下載")
            return False

    return True


def main():
    """主測試函數"""
    print("=" * 60)
    print("🧪 Telegram Claude Bot - 配置測試")
    print("=" * 60)

    try:
        # 加載配置
        Config.load()
    except Exception as e:
        print(f"\n❌ 加載配置失敗：{e}")
        print("\n💡 請確保 .env 文件存在並格式正確")
        sys.exit(1)

    # 運行測試
    results = {
        "Telegram": test_telegram(),
        "Claude API": test_claude(),
        "目錄配置": test_directories(),
        "訪問控制": test_access_control(),
        "安全設置": test_security(),
        "Tunnel": test_tunnel()
    }

    # 顯示結果
    print("\n" + "=" * 60)
    print("📊 測試結果")
    print("=" * 60)

    all_passed = True
    for name, passed in results.items():
        status = "✅ 通過" if passed else "❌ 失敗"
        print(f"{status} - {name}")
        if not passed:
            all_passed = False

    print("=" * 60)

    if all_passed:
        print("\n🎉 所有測試通過！可以啟動 Bot 了")
        print("\n▶️  運行命令：")
        print("   python main.py --mode polling")
    else:
        print("\n⚠️  部分測試失敗，請檢查配置")
        print("\n💡 提示：")
        print("   1. 確保 .env 文件已正確配置")
        print("   2. 查看 README.md 了解配置說明")
        print("   3. 檢查必需的目錄是否存在")

    print()


if __name__ == '__main__':
    main()
