#!/usr/bin/env python3
"""
測試 Claude CLI 是否正常工作
"""
import subprocess
import sys

def test_claude_cli():
    """測試 Claude CLI"""
    print("=" * 60)
    print("測試 Claude CLI")
    print("=" * 60)

    # 測試1：檢查 Claude CLI 是否安裝
    print("\n1️⃣ 檢查 Claude CLI 是否安裝...")
    try:
        result = subprocess.run(
            ["claude", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print(f"   ✅ Claude CLI 已安裝：{result.stdout.strip()}")
        else:
            print(f"   ❌ Claude CLI 執行失敗")
            print(f"      錯誤：{result.stderr}")
            return False
    except FileNotFoundError:
        print("   ❌ 找不到 Claude CLI")
        print("      請從 https://claude.ai/download 下載並安裝")
        return False
    except Exception as e:
        print(f"   ❌ 錯誤：{str(e)}")
        return False

    # 測試2：測試簡單的問題
    print("\n2️⃣ 測試 Claude CLI（通過 stdin）...")
    test_question = "請用一句話回答：1+1等於多少？"

    try:
        result = subprocess.run(
            ["claude"],
            input=test_question,
            capture_output=True,
            text=True,
            timeout=30,
            encoding='utf-8'
        )

        print(f"   返回碼：{result.returncode}")

        if result.returncode == 0:
            response = result.stdout.strip()
            if response:
                print(f"   ✅ Claude CLI 正常工作！")
                print(f"\n   問題：{test_question}")
                print(f"   回答：{response[:200]}{'...' if len(response) > 200 else ''}")
                return True
            else:
                print(f"   ⚠️  Claude CLI 沒有返回內容")
                if result.stderr:
                    print(f"   錯誤輸出：{result.stderr}")
                return False
        else:
            print(f"   ❌ Claude CLI 執行失敗")
            print(f"   錯誤：{result.stderr}")

            # 檢查是否是登錄問題
            if "login" in result.stderr.lower() or "authentication" in result.stderr.lower():
                print("\n   💡 提示：請運行 'claude login' 登錄")

            return False

    except subprocess.TimeoutExpired:
        print(f"   ❌ 超時（30秒）")
        return False
    except Exception as e:
        print(f"   ❌ 錯誤：{str(e)}")
        return False

def main():
    print("\n🧪 Claude CLI 測試工具\n")

    success = test_claude_cli()

    print("\n" + "=" * 60)
    if success:
        print("✅ 測試通過！Claude CLI 可以正常使用")
        print("\n下一步：")
        print("  1. 確保 .env 中設置了 CLAUDE_MODE=cli")
        print("  2. 運行 'python main.py --mode polling' 啟動 Bot")
    else:
        print("❌ 測試失敗！")
        print("\n解決方案：")
        print("  1. 確保已安裝 Claude Code CLI")
        print("  2. 運行 'claude login' 登錄")
        print("  3. 重新運行此測試")
    print("=" * 60)
    print()

if __name__ == '__main__':
    main()
