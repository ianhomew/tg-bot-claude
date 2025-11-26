#!/usr/bin/env python3
"""
測試 md2tgmd 庫的功能
驗證 Markdown 到 Telegram MarkdownV2 的轉換
"""

# 測試導入
try:
    from md2tgmd import escape
    print("✅ md2tgmd 導入成功")
except ImportError as e:
    print(f"❌ 導入失敗：{e}")
    print("\n請運行：pip install md2tgmd")
    exit(1)

# 測試用例
test_cases = [
    ("# 標題測試", "標題"),
    ("**粗體文字**", "粗體"),
    ("*斜體文字*", "斜體"),
    ("`code`", "行內代碼"),
    ("```python\nprint('hello')\n```", "代碼塊"),
    ("[連結](https://google.com)", "連結"),
    ("列表：\n- 項目1\n- 項目2", "列表"),
]

print("\n" + "=" * 60)
print("md2tgmd 轉換測試")
print("=" * 60)

for i, (markdown, description) in enumerate(test_cases, 1):
    print(f"\n{i}. {description}")
    print("-" * 60)
    print(f"原始：{repr(markdown)}")
    try:
        converted = escape(markdown)
        print(f"轉換：{repr(converted)}")
    except Exception as e:
        print(f"❌ 轉換失敗：{e}")

print("\n" + "=" * 60)
print("✅ 測試完成！")
print("=" * 60)
