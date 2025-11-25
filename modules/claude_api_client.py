"""
Claude API 客戶端模塊
通過 Anthropic API 調用 Claude
"""
import anthropic
from typing import Optional, Dict, Any, List
import base64
import mimetypes
from config import Config
from .file_manager import FileManager
from .prompt_manager import get_prompt_manager


class ClaudeAPIClient:
    """Claude API 客戶端"""

    def __init__(self):
        """初始化 Claude API 客戶端"""
        self.client = anthropic.Anthropic(api_key=Config.CLAUDE_API_KEY)
        self.model = Config.CLAUDE_MODEL
        self.file_manager = FileManager()

    def _prepare_system_prompt(self) -> str:
        """準備系統提示詞"""
        # 使用提示詞管理器獲取提示詞
        prompt_manager = get_prompt_manager()

        # 準備上下文信息
        allowed_dirs = ", ".join(Config.ALLOWED_DIRECTORIES)
        context_info = f"你只能訪問以下目錄：{allowed_dirs}"

        # 獲取並替換變量
        prompt = prompt_manager.get_prompt(
            key=Config.SYSTEM_PROMPT_KEY,
            context_info=context_info
        )

        return prompt

    def _read_file_for_context(self, file_path: str) -> Optional[str]:
        """
        讀取文件作為上下文

        Args:
            file_path: 文件路徑

        Returns:
            文件內容或錯誤消息
        """
        content, error = self.file_manager.read_text_file(file_path)
        if error:
            return f"[無法讀取文件 {file_path}: {error}]"
        return f"[文件 {file_path} 的內容]\n{content}"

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
        try:
            # 準備消息
            messages = []

            # 添加對話歷史
            if conversation_history:
                messages.extend(conversation_history)

            # 準備當前問題
            current_message = question

            # 如果有上下文文件，先讀取它們
            if context_files:
                file_contents = []
                for file_path in context_files:
                    content = self._read_file_for_context(file_path)
                    file_contents.append(content)

                if file_contents:
                    context = "\n\n".join(file_contents)
                    current_message = f"{context}\n\n用戶問題：{question}"

            # 添加當前消息
            messages.append({
                "role": "user",
                "content": current_message
            })

            # 調用 Claude API
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=self._prepare_system_prompt(),
                messages=messages
            )

            # 提取文本回覆
            text_response = ""
            for content in response.content:
                if content.type == "text":
                    text_response += content.text

            return {
                "success": True,
                "text": text_response,
                "error": None,
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens
                }
            }

        except anthropic.APIError as e:
            return {
                "success": False,
                "text": "",
                "error": f"Claude API 錯誤：{str(e)}",
                "usage": None
            }
        except Exception as e:
            return {
                "success": False,
                "text": "",
                "error": f"發生錯誤：{str(e)}",
                "usage": None
            }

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
        try:
            # 讀取圖片
            image_data, error = self.file_manager.read_file(image_path, max_size_mb=5)
            if error:
                return {
                    "success": False,
                    "text": "",
                    "error": f"無法讀取圖片：{error}",
                    "usage": None
                }

            # 獲取 MIME 類型
            mime_type, _ = mimetypes.guess_type(image_path)
            if not mime_type or not mime_type.startswith('image/'):
                return {
                    "success": False,
                    "text": "",
                    "error": "文件不是有效的圖片格式",
                    "usage": None
                }

            # 編碼圖片
            image_base64 = base64.b64encode(image_data).decode('utf-8')

            # 調用 Claude API
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=self._prepare_system_prompt(),
                messages=[{
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": mime_type,
                                "data": image_base64
                            }
                        },
                        {
                            "type": "text",
                            "text": question
                        }
                    ]
                }]
            )

            # 提取文本回覆
            text_response = ""
            for content in response.content:
                if content.type == "text":
                    text_response += content.text

            return {
                "success": True,
                "text": text_response,
                "error": None,
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens
                }
            }

        except Exception as e:
            return {
                "success": False,
                "text": "",
                "error": f"處理圖片時發生錯誤：{str(e)}",
                "usage": None
            }

    def list_allowed_files(self, directory: Optional[str] = None) -> Dict[str, Any]:
        """
        列出允許訪問的文件

        Args:
            directory: 目錄路徑（如果為 None，則列出所有允許的根目錄）

        Returns:
            包含文件列表的字典
        """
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
            items, error = self.file_manager.list_directory(directory)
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
