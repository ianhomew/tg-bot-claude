"""
Claude 客戶端模塊
統一接口，根據配置選擇使用 API 或 CLI 模式
"""
from typing import Optional, Dict, Any, List
from config import Config
from .claude_api_client import ClaudeAPIClient
from .claude_cli_client import ClaudeCLIClient


class ClaudeClient:
    """
    Claude 客戶端統一接口
    根據 CLAUDE_MODE 配置自動選擇使用 API 或 CLI
    """

    def __init__(self):
        """初始化 Claude 客戶端"""
        self.mode = Config.CLAUDE_MODE

        # 根據模式創建相應的客戶端
        if self.mode == 'api':
            self._client = ClaudeAPIClient()
        elif self.mode == 'cli':
            self._client = ClaudeCLIClient()
        else:
            raise ValueError(f"不支持的 Claude 模式：{self.mode}")

    def get_mode(self) -> str:
        """獲取當前模式"""
        return self.mode

    def ask(
        self,
        question: str,
        context_files: Optional[List[str]] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        max_tokens: int = 4096
    ) -> Dict[str, Any]:
        """
        向 Claude 提問

        Args:
            question: 用戶問題
            context_files: 上下文文件路徑列表
            conversation_history: 對話歷史
            max_tokens: 最大回覆 token 數

        Returns:
            包含回覆內容的字典：
            {
                "success": bool,
                "text": str,
                "error": Optional[str],
                "usage": Optional[dict]
            }
        """
        return self._client.ask(
            question=question,
            context_files=context_files,
            conversation_history=conversation_history,
            max_tokens=max_tokens
        )

    def ask_with_image(
        self,
        question: str,
        image_path: str,
        max_tokens: int = 4096
    ) -> Dict[str, Any]:
        """
        向 Claude 提問並附帶圖片

        Args:
            question: 用戶問題
            image_path: 圖片路徑
            max_tokens: 最大回覆 token 數

        Returns:
            包含回覆內容的字典
        """
        return self._client.ask_with_image(
            question=question,
            image_path=image_path,
            max_tokens=max_tokens
        )

    def list_allowed_files(self, directory: Optional[str] = None) -> Dict[str, Any]:
        """
        列出允許訪問的文件

        Args:
            directory: 目錄路徑（如果為 None，則列出所有允許的根目錄）

        Returns:
            包含文件列表的字典
        """
        return self._client.list_allowed_files(directory)
