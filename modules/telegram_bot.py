"""
Telegram Bot 模塊
負責處理 Telegram 消息並與 Claude 交互
"""
import logging
from typing import Optional
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)
from config import Config
from .claude_client import ClaudeClient
from md2tgmd import escape

# 設置日誌
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class TelegramBot:
    """Telegram Bot 處理器"""

    def __init__(self):
        """初始化 Telegram Bot"""
        self.claude_client = ClaudeClient()
        self.application = None
        # 用於存儲用戶對話上下文（簡單實現，生產環境建議使用數據庫）
        self.conversations = {}

    def _is_authorized(self, update: Update) -> bool:
        """
        檢查用戶是否有權限使用 bot

        Args:
            update: Telegram 更新對象

        Returns:
            是否授權
        """
        # 檢查是私聊還是群組
        if update.effective_chat.type == "private":
            # 私聊：檢查用戶 ID
            user_id = update.effective_user.id
            return Config.is_user_allowed(user_id)
        else:
            # 群組：檢查群組 ID
            chat_id = update.effective_chat.id
            return Config.is_group_allowed(chat_id)

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理 /start 命令"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        welcome_message = """👋 歡迎使用 Claude 技術助手！

我可以幫助你：
• 解答技術問題
• 分析代碼文件
• 查看項目文件結構

可用命令：
/start - 顯示此幫助消息
/clear - 清除對話歷史
/list [目錄] - 列出允許訪問的文件
/help - 獲取幫助

直接發送問題即可開始對話！

⚠️ 注意：我處於唯讀模式，無法修改任何文件。"""

        await update.message.reply_text(welcome_message)

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理 /help 命令"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        help_text = """📖 使用說明

**基本使用**
直接發送你的問題，我會用 Claude 來回答。

**文件相關**
在問題中提及文件路徑，我會自動讀取文件內容作為上下文。
例如：「請解釋 /path/to/file.py 中的代碼」

**命令列表**
/start - 開始使用
/clear - 清除對話歷史
/list [目錄] - 列出文件
/help - 顯示此幫助

**限制**
• 僅能訪問配置中指定的目錄
• 唯讀模式，無法修改文件
• 單個文件最大 10MB"""

        await update.message.reply_text(help_text)

    async def clear_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理 /clear 命令"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        user_id = update.effective_user.id
        if user_id in self.conversations:
            del self.conversations[user_id]

        await update.message.reply_text("✅ 對話歷史已清除！")

    async def list_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理 /list 命令"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        # 獲取目錄參數
        directory = None
        if context.args:
            directory = " ".join(context.args)

        # 列出文件
        result = self.claude_client.list_allowed_files(directory)

        if not result["success"]:
            await update.message.reply_text(f"❌ {result['error']}")
            return

        # 格式化輸出
        if not result["items"]:
            await update.message.reply_text("📁 目錄為空")
            return

        response = "📁 文件列表：\n\n"
        for item in result["items"]:
            icon = "📁" if item["type"] == "dir" else "📄"
            response += f"{icon} {item['name']}\n"

        await update.message.reply_text(response)

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理用戶消息"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        user_id = update.effective_user.id
        question = update.message.text

        # 發送「正在思考」的提示
        thinking_msg = await update.message.reply_text("🤔 正在思考...")

        try:
            # 獲取對話歷史
            conversation_history = self.conversations.get(user_id, [])

            # 檢查消息中是否包含文件路徑（簡單實現）
            # 更複雜的實現可以使用正則表達式提取路徑
            context_files = []
            words = question.split()
            for word in words:
                if "/" in word and not word.startswith("http"):
                    # 可能是文件路徑
                    context_files.append(word.strip("'\""))

            # 調用 Claude
            response = self.claude_client.ask(
                question=question,
                context_files=context_files if context_files else None,
                conversation_history=conversation_history[-10:]  # 只保留最近 10 輪對話
            )

            if not response["success"]:
                await thinking_msg.edit_text(f"❌ {response['error']}")
                return

            # 更新對話歷史
            conversation_history.append({"role": "user", "content": question})
            conversation_history.append({"role": "assistant", "content": response["text"]})
            self.conversations[user_id] = conversation_history

            # 發送回覆（如果太長則分段發送）
            reply_text = response["text"]

            # 將 Markdown 轉換為 Telegram MarkdownV2 格式
            reply_text = escape(reply_text)

            if len(reply_text) > 4096:
                # Telegram 消息長度限制
                await thinking_msg.delete()
                for i in range(0, len(reply_text), 4096):
                    await update.message.reply_text(reply_text[i:i+4096], parse_mode='MarkdownV2')
            else:
                await thinking_msg.edit_text(reply_text, parse_mode='MarkdownV2')

            # 顯示 token 使用情況（可選）
            if response["usage"]:
                usage_text = f"\n\n📊 Token 使用：輸入 {response['usage']['input_tokens']} | 輸出 {response['usage']['output_tokens']}"
                # 如果想顯示使用情況，可以在這裡添加

        except Exception as e:
            logger.error(f"處理消息時發生錯誤：{str(e)}")
            await thinking_msg.edit_text(f"❌ 發生錯誤：{str(e)}")

    async def handle_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理圖片消息"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        await update.message.reply_text("📷 圖片分析功能暫不支持。請發送文件路徑或文本問題。")

    async def handle_document(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """處理文檔消息"""
        if not self._is_authorized(update):
            await update.message.reply_text("⛔ 抱歉，您沒有權限使用此 bot。")
            return

        await update.message.reply_text("📎 文檔上傳功能暫不支持。請發送本地文件路徑。")

    def setup_handlers(self):
        """設置消息處理器"""
        # 命令處理器
        self.application.add_handler(CommandHandler("start", self.start_command))
        self.application.add_handler(CommandHandler("help", self.help_command))
        self.application.add_handler(CommandHandler("clear", self.clear_command))
        self.application.add_handler(CommandHandler("list", self.list_command))

        # 消息處理器
        self.application.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message)
        )
        self.application.add_handler(MessageHandler(filters.PHOTO, self.handle_photo))
        self.application.add_handler(MessageHandler(filters.Document.ALL, self.handle_document))

    async def post_init(self, application: Application):
        """初始化後的回調"""
        logger.info("Bot 已啟動")

    async def post_shutdown(self, application: Application):
        """關閉前的回調"""
        logger.info("Bot 正在關閉")

    def run(self, use_webhook: bool = False, webhook_url: Optional[str] = None):
        """
        運行 bot

        Args:
            use_webhook: 是否使用 webhook 模式
            webhook_url: webhook URL（使用 webhook 時必須提供）
        """
        # 創建 Application
        self.application = Application.builder().token(Config.TELEGRAM_BOT_TOKEN).build()

        # 設置處理器
        self.setup_handlers()

        # 設置初始化和關閉回調
        self.application.post_init = self.post_init
        self.application.post_shutdown = self.post_shutdown

        if use_webhook:
            # Webhook 模式
            if not webhook_url:
                raise ValueError("使用 webhook 模式時必須提供 webhook_url")

            logger.info(f"使用 Webhook 模式，URL: {webhook_url}")
            self.application.run_webhook(
                listen="0.0.0.0",
                port=Config.WEBHOOK_PORT,
                url_path=Config.TELEGRAM_BOT_TOKEN,
                webhook_url=f"{webhook_url}/{Config.TELEGRAM_BOT_TOKEN}"
            )
        else:
            # Polling 模式
            logger.info("使用 Polling 模式")
            self.application.run_polling()
