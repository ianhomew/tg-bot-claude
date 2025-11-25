# 工作目錄功能說明

## 🎯 什麼是工作目錄？

工作目錄是 Claude CLI 執行時所在的目錄，就像你在終端中使用 `cd` 命令切換目錄一樣。

### 為什麼重要？

當你執行 `claude` 命令時，它會在當前目錄下運行。這意味著：
- 相對路徑會相對於當前目錄解析
- Claude 可以「看到」當前目錄的文件結構
- 就像你在那個目錄中工作一樣

### 例子

**場景 1：錯誤的工作目錄**
```bash
# Bot 在這裡運行
pwd  # /Users/monica/Documents/temp/tg-bot-claude

# 你想要 Claude 查看的項目
ls /Users/monica/Documents/dnmp/www/open_api

# ❌ Claude 看不到你的項目文件
claude "列出當前目錄的文件"  # 只能看到 Bot 目錄的文件
```

**場景 2：正確的工作目錄**
```bash
# 先切換到項目目錄
cd /Users/monica/Documents/dnmp/www/open_api

# ✅ Claude 可以看到項目文件
claude "列出當前目錄的文件"  # 可以看到項目文件了！
```

## 🚀 如何使用

### 自動檢測（推薦）

Bot 會智能檢測工作目錄，檢測優先級：

1. **從文件路徑檢測**
   ```
   你：請分析 /Users/monica/Documents/dnmp/www/open_api/index.php
   Bot：✅ 檢測到工作目錄：/Users/monica/Documents/dnmp/www/open_api
   ```

2. **從問題中提取**
   ```
   你：/Users/monica/Documents/dnmp/www/open_api 目錄中有什麼文件？
   Bot：✅ 檢測到工作目錄：/Users/monica/Documents/dnmp/www/open_api
   ```

3. **使用默認目錄**
   ```
   你：列出當前目錄的文件
   Bot：✅ 使用默認工作目錄：/Users/monica/Documents/dnmp/www/open_api
   ```

### 手動設置默認工作目錄

在 `.env` 中設置：

```bash
# 設置你最常用的項目目錄作為默認工作目錄
CLAUDE_CLI_WORKING_DIR=/Users/monica/Documents/dnmp/www/open_api
```

這樣，當 Bot 無法從問題中檢測目錄時，就會使用這個默認目錄。

## 📝 配置方法

### 方法 1：設置多個允許的目錄（自動檢測）

```bash
# .env
ALLOWED_DIRECTORIES=/Users/monica/Documents/project1,/Users/monica/Documents/project2
```

Bot 會：
- 自動檢測問題中提到的目錄
- 如果沒有明確指定，使用第一個目錄（project1）作為默認

### 方法 2：設置特定的默認工作目錄

```bash
# .env
ALLOWED_DIRECTORIES=/Users/monica/Documents/project1,/Users/monica/Documents/project2
CLAUDE_CLI_WORKING_DIR=/Users/monica/Documents/project2
```

Bot 會：
- 自動檢測問題中提到的目錄
- 如果沒有明確指定，使用 project2 作為默認（而不是 project1）

## 🎭 使用示例

### 示例 1：自動檢測文件路徑

```
你：請分析 /Users/monica/Documents/dnmp/www/open_api/src/index.php 的代碼

Bot 日誌：
  ℹ️ 從文件路徑檢測到工作目錄：/Users/monica/Documents/dnmp/www/open_api
  ℹ️ 工作目錄: /Users/monica/Documents/dnmp/www/open_api
  ℹ️ 執行 Claude CLI: claude

Bot 回覆：
  [分析 index.php 的內容...]
```

### 示例 2：目錄相關問題

```
你：/Users/monica/Documents/dnmp/www/open_api 這個項目使用了什麼技術棧？

Bot 日誌：
  ℹ️ 從問題中檢測到工作目錄：/Users/monica/Documents/dnmp/www/open_api
  ℹ️ 工作目錄: /Users/monica/Documents/dnmp/www/open_api

Bot 回覆：
  [分析項目結構，列出技術棧...]
```

### 示例 3：相對路徑查詢

```
# 假設 CLAUDE_CLI_WORKING_DIR=/Users/monica/Documents/dnmp/www/open_api

你：列出 src 目錄下的所有 PHP 文件

Bot 日誌：
  ℹ️ 使用默認工作目錄：/Users/monica/Documents/dnmp/www/open_api
  ℹ️ 工作目錄: /Users/monica/Documents/dnmp/www/open_api

Claude 會理解：
  - 工作目錄：/Users/monica/Documents/dnmp/www/open_api
  - src 目錄：/Users/monica/Documents/dnmp/www/open_api/src
```

### 示例 4：使用 /list 命令

```
你：/list /Users/monica/Documents/dnmp/www/open_api

Bot 會：
  1. 檢測到目錄：/Users/monica/Documents/dnmp/www/open_api
  2. 在該目錄下執行
  3. 列出該目錄的文件
```

## 🔍 查看當前工作目錄

在 Telegram 中詢問：
```
當前工作目錄是什麼？
```

Claude 會告訴你它當前在哪個目錄下運行。

## 💡 最佳實踐

### 1. 單項目場景

如果你主要使用一個項目：

```bash
ALLOWED_DIRECTORIES=/Users/monica/Documents/my-project
CLAUDE_CLI_WORKING_DIR=/Users/monica/Documents/my-project
```

### 2. 多項目場景

如果你有多個項目：

```bash
# 列出所有項目
ALLOWED_DIRECTORIES=/Users/monica/Documents/project1,/Users/monica/Documents/project2,/Users/monica/Documents/project3

# 設置最常用的項目為默認
CLAUDE_CLI_WORKING_DIR=/Users/monica/Documents/project1
```

在 Telegram 中使用時，明確指定項目路徑：
```
請分析 /Users/monica/Documents/project2/main.py
```

### 3. 開發環境

如果你的項目在特定目錄：

```bash
# 所有項目都在這裡
ALLOWED_DIRECTORIES=/Users/monica/workspace

# 設置為默認工作目錄
CLAUDE_CLI_WORKING_DIR=/Users/monica/workspace/current-project
```

## ⚠️ 注意事項

1. **安全性**：工作目錄必須在 `ALLOWED_DIRECTORIES` 中
2. **路徑格式**：使用絕對路徑，不要使用 `~` 或相對路徑
3. **目錄存在**：確保配置的目錄真實存在
4. **重啟 Bot**：修改 `.env` 後需要重啟 Bot

## 🧪 測試工作目錄

運行診斷工具：
```bash
python diagnose.py
```

查看「默認工作目錄」的配置是否正確。

## 🐛 故障排除

### 問題：Claude 看不到項目文件

**原因**：工作目錄不對

**解決方案**：
1. 在問題中明確包含完整路徑
2. 設置 `CLAUDE_CLI_WORKING_DIR`
3. 查看 Bot 日誌確認工作目錄

### 問題：相對路徑無法識別

**原因**：沒有設置工作目錄

**解決方案**：
```bash
# 設置默認工作目錄
CLAUDE_CLI_WORKING_DIR=/path/to/your/project
```

### 問題：無法切換項目

**解決方案**：
在問題中使用完整路徑：
```
請分析 /Users/monica/Documents/project2/main.py
```

Bot 會自動切換到 project2 目錄。

## 📚 相關文檔

- [快速開始](QUICKSTART.md)
- [CLI 模式指南](CLI_MODE_GUIDE.md)
- [完整文檔](README.md)
