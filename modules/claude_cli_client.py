"""
Claude CLI 客戶端模塊
通過本地 Claude Code CLI 調用 Claude
"""
import subprocess
import logging
from typing import Optional, Dict, Any, List
from config import Config
from .prompt_manager import get_prompt_manager

logger = logging.getLogger(__name__)


class ClaudeCLIClient:
    """Claude CLI 客戶端"""

    def __init__(self):
        """初始化 Claude CLI 客戶端"""
        self.cli_path = Config.CLAUDE_CLI_PATH
        self.timeout = Config.CLAUDE_CLI_TIMEOUT
        # 工作目錄：Claude 命令在這裡執行
        self.working_dir = Config.CLAUDE_WORKING_DIR

    def _check_cli_available(self) -> bool:
        """檢查 CLI 是否可用"""
        try:
            result = subprocess.run(
                [self.cli_path, "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except Exception as e:
            logger.error(f"檢查 Claude CLI 失敗：{str(e)}")
            return False

    def _prepare_system_prompt(self) -> str:
        """準備系統提示詞"""
        # 使用提示詞管理器獲取提示詞
        prompt_manager = get_prompt_manager()

        # 準備上下文信息
        context_info = f"你當前的工作目錄是：{self.working_dir}\n當用戶提到相對路徑時，它們是相對於此目錄"

        # 獲取並替換變量
        prompt = prompt_manager.get_prompt(
            key=Config.SYSTEM_PROMPT_KEY,
            context_info=context_info
        )

        return prompt

    def _escape_for_shell(self, text: str) -> str:
        """
        為 shell 轉義字符串
        使用臨時文件來避免複雜的轉義問題
        """
        # 直接返回文本，稍後使用臨時文件
        return text

    def ask(
        self,
        question: str,
        context_files: Optional[List[str]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        max_tokens: int = 4096
    ) -> Dict[str, Any]:
        """
        通過 CLI 向 Claude 提問

        Args:
            question: 用戶問題
            context_files: 上下文文件路徑列表（CLI 模式下會嘗試內聯內容）
            conversation_history: 對話歷史（CLI 模式下不完全支持）
            max_tokens: 最大回覆 token 數（CLI 模式下可能無效）

        Returns:
            包含回覆內容的字典
        """
        try:
            # 檢查 CLI 是否可用
            if not self._check_cli_available():
                return {
                    "success": False,
                    "text": "",
                    "error": "Claude CLI 不可用，請確保已安裝並登錄（運行 'claude login'）",
                    "usage": None
                }

            # 構建完整的問題（包含上下文）
            full_question = self._build_question_with_context(
                question, context_files, conversation_history
            )

            logger.info(f"執行 Claude CLI: {self.cli_path}")
            logger.info(f"工作目錄: {self.working_dir}")
            logger.debug(f"問題長度：{len(full_question)} 字符")

            try:
                # 在工作目錄下執行 Claude CLI
                # 就像在終端中：cd /path/to/working_dir && claude
                result = subprocess.run(
                    [self.cli_path],
                    input=full_question,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout,
                    encoding='utf-8',
                    cwd=self.working_dir  # 在工作目錄下執行
                )

                logger.debug(f"CLI 返回碼：{result.returncode}")
                logger.debug(f"CLI stdout 長度：{len(result.stdout)}")
                logger.debug(f"CLI stderr 長度：{len(result.stderr)}")

                if result.returncode != 0:
                    error_msg = result.stderr if result.stderr else "CLI 執行失敗"
                    logger.error(f"Claude CLI 錯誤：{error_msg}")

                    # 提供更友好的錯誤提示
                    if "login" in error_msg.lower() or "authentication" in error_msg.lower():
                        error_msg = "Claude CLI 未登錄。請運行 'claude login' 登錄"

                    return {
                        "success": False,
                        "text": "",
                        "error": f"Claude CLI 錯誤：{error_msg}",
                        "usage": None
                    }

                # 獲取輸出
                response_text = result.stdout.strip()

                if not response_text:
                    return {
                        "success": False,
                        "text": "",
                        "error": "Claude CLI 沒有返回任何內容",
                        "usage": None
                    }

                return {
                    "success": True,
                    "text": response_text,
                    "error": None,
                    "usage": None  # CLI 模式無法獲取 token 使用情況
                }

            except subprocess.TimeoutExpired:
                return {
                    "success": False,
                    "text": "",
                    "error": f"Claude CLI 超時（{self.timeout}秒）",
                    "usage": None
                }

        except Exception as e:
            logger.error(f"調用 Claude CLI 時發生錯誤：{str(e)}")
            return {
                "success": False,
                "text": "",
                "error": f"發生錯誤：{str(e)}",
                "usage": None
            }

    def _build_question_with_context(
        self,
        question: str,
        context_files: Optional[List[str]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        """
        構建包含上下文的完整問題

        Args:
            question: 用戶問題
            context_files: 上下文文件
            conversation_history: 對話歷史
        """
        parts = []

        # 添加系統提示（包含工作目錄信息）
        parts.append(self._prepare_system_prompt())
        parts.append("\n---\n")

        # 添加對話歷史（簡化版本）
        if conversation_history:
            parts.append("對話歷史：\n")
            for msg in conversation_history[-3:]:  # 只保留最近 3 輪對話
                role = "用戶" if msg["role"] == "user" else "助手"
                content = msg["content"][:200]  # 限制長度
                parts.append(f"{role}：{content}\n")
            parts.append("\n---\n")

        # 添加文件內容
        if context_files:
            from .file_manager import FileManager
            file_manager = FileManager()

            parts.append("相關文件內容：\n")
            for file_path in context_files:
                content, error = file_manager.read_text_file(file_path, max_size_mb=5)
                if error:
                    parts.append(f"\n[無法讀取文件 {file_path}: {error}]\n")
                else:
                    parts.append(f"\n[文件：{file_path}]\n")
                    # 限制文件內容長度，避免超出 CLI 限制
                    if len(content) > 10000:
                        content = content[:10000] + "\n...(內容過長，已截斷)"
                    parts.append(content)
                    parts.append("\n")
            parts.append("\n---\n")

        # 添加當前問題
        parts.append(f"用戶問題：{question}")

        return "".join(parts)

    def ask_with_image(
        self,
        question: str,
        image_path: str,
        max_tokens: int = 4096
    ) -> Dict[str, Any]:
        """
        通過 CLI 向 Claude 提問並附帶圖片
        注意：CLI 模式可能不支持圖片

        Args:
            question: 用戶問題
            image_path: 圖片路徑
            max_tokens: 最大回覆 token 數

        Returns:
            包含回覆內容的字典
        """
        return {
            "success": False,
            "text": "",
            "error": "CLI 模式暫不支持圖片分析，請使用 API 模式",
            "usage": None
        }

    def list_allowed_files(self, directory: Optional[str] = None) -> Dict[str, Any]:
        """
        列出允許訪問的文件

        Args:
            directory: 目錄路徑

        Returns:
            包含文件列表的字典
        """
        from .file_manager import FileManager
        file_manager = FileManager()

        if directory is None:
            # 列出所有允許的根目錄
            items = []
            for dir_path in Config.ALLOWED_DIRECTORIES:
                items.append({
                    "name": dir_path,
                    "type": "dir",
                    "path": dir_path
                })
            return {
                "success": True,
                "items": items,
                "error": None
            }
        else:
            # 列出指定目錄
            items, error = file_manager.list_directory(directory)
            if error:
                return {
                    "success": False,
                    "items": [],
                    "error": error
                }
            return {
                "success": True,
                "items": items,
                "error": None
            }
