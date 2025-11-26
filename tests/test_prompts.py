#!/usr/bin/env python3
"""
提示詞測試工具
查看和測試不同的提示詞模板
"""
import sys
import json
import os
from pathlib import Path

# 添加父目錄到 Python 路徑
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def print_separator():
    """打印分隔線"""
    print("\n" + "=" * 60 + "\n")


def load_prompts(prompts_file=None):
    """加載提示詞文件"""
    # 如果沒有指定文件，使用父目錄的 prompts.json
    if prompts_file is None:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(current_dir)
        prompts_file = os.path.join(parent_dir, "prompts.json")
    try:
        with open(prompts_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ 找不到文件：{prompts_file}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ JSON 格式錯誤：{e}")
        sys.exit(1)


def list_prompts(prompts):
    """列出所有提示詞"""
    print("📋 可用的提示詞模板：")
    print_separator()

    for i, (key, data) in enumerate(prompts.items(), 1):
        print(f"{i}. Key: {key}")
        print(f"   名稱：{data.get('name', key)}")
        print(f"   說明：{data.get('description', '無描述')}")
        print()


def show_prompt_detail(prompts, key):
    """顯示提示詞詳情"""
    if key not in prompts:
        print(f"❌ 提示詞 '{key}' 不存在")
        print(f"\n可用的 key：{', '.join(prompts.keys())}")
        return

    data = prompts[key]
    print(f"📝 提示詞詳情：{key}")
    print_separator()
    print(f"名稱：{data.get('name', key)}")
    print(f"說明：{data.get('description', '無描述')}")
    print_separator()
    print("提示詞內容：")
    print(data.get('prompt', '無內容'))
    print_separator()


def preview_prompt(prompts, key):
    """預覽替換變量後的提示詞"""
    if key not in prompts:
        return

    print(f"🔍 預覽提示詞（替換變量後）：{key}")
    print_separator()

    # 使用示例上下文信息
    context_info = "你當前的工作目錄是：/Users/example/project\n當用戶提到相對路徑時，它們是相對於此目錄"

    try:
        prompt_template = prompts[key].get('prompt', '')
        prompt = prompt_template.format(context_info=context_info)
        print(prompt)
    except Exception as e:
        print(f"❌ 預覽失敗：{str(e)}")

    print_separator()


def main():
    """主函數"""
    print("\n🎯 Telegram Claude Bot - 提示詞測試工具\n")

    # 加載提示詞
    prompts = load_prompts()

    # 如果有命令行參數，顯示特定提示詞
    if len(sys.argv) > 1:
        key = sys.argv[1]
        show_prompt_detail(prompts, key)
        preview_prompt(prompts, key)
    else:
        # 否則列出所有提示詞
        list_prompts(prompts)

        print("💡 使用方法：")
        print(f"   python {sys.argv[0]} <key>  # 查看特定提示詞")
        print()
        print("📖 示例：")
        print(f"   python {sys.argv[0]} default")
        print(f"   python {sys.argv[0]} code_reviewer")
        print()


if __name__ == '__main__':
    main()
