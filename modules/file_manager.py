"""
文件管理模塊
負責安全地讀取文件，確保僅在允許的目錄內訪問
"""
import os
from typing import Optional, Tuple
from config import Config


class FileManager:
    """文件管理器，提供安全的文件訪問"""

    @staticmethod
    def is_path_safe(path: str) -> Tuple[bool, str]:
        """
        檢查路徑是否安全

        Args:
            path: 要檢查的路徑

        Returns:
            (是否安全, 錯誤消息)
        """
        # 獲取絕對路徑
        try:
            abs_path = os.path.abspath(path)
        except Exception as e:
            return False, f"無效的路徑：{str(e)}"

        # 檢查路徑是否存在
        if not os.path.exists(abs_path):
            return False, f"路徑不存在：{path}"

        # 檢查是否在允許的目錄內
        if not Config.is_path_allowed(abs_path):
            return False, f"訪問被拒絕：此路徑不在允許的目錄列表中"

        return True, ""

    @staticmethod
    def read_file(file_path: str, max_size_mb: int = 10) -> Tuple[Optional[bytes], Optional[str]]:
        """
        安全地讀取文件內容

        Args:
            file_path: 文件路徑
            max_size_mb: 最大文件大小（MB）

        Returns:
            (文件內容, 錯誤消息)
        """
        # 檢查路徑安全性
        is_safe, error_msg = FileManager.is_path_safe(file_path)
        if not is_safe:
            return None, error_msg

        abs_path = os.path.abspath(file_path)

        # 檢查是否為文件
        if not os.path.isfile(abs_path):
            return None, f"不是文件：{file_path}"

        # 檢查文件大小
        file_size = os.path.getsize(abs_path)
        max_size = max_size_mb * 1024 * 1024
        if file_size > max_size:
            return None, f"文件過大：{file_size / 1024 / 1024:.2f}MB (最大 {max_size_mb}MB)"

        # 讀取文件
        try:
            with open(abs_path, 'rb') as f:
                content = f.read()
            return content, None
        except Exception as e:
            return None, f"讀取文件失敗：{str(e)}"

    @staticmethod
    def read_text_file(file_path: str, encoding: str = 'utf-8', max_size_mb: int = 10) -> Tuple[Optional[str], Optional[str]]:
        """
        安全地讀取文本文件

        Args:
            file_path: 文件路徑
            encoding: 文件編碼
            max_size_mb: 最大文件大小（MB）

        Returns:
            (文件內容, 錯誤消息)
        """
        content, error = FileManager.read_file(file_path, max_size_mb)
        if error:
            return None, error

        try:
            text = content.decode(encoding)
            return text, None
        except UnicodeDecodeError:
            return None, f"無法以 {encoding} 編碼解碼文件"
        except Exception as e:
            return None, f"解碼失敗：{str(e)}"

    @staticmethod
    def list_directory(dir_path: str) -> Tuple[Optional[list], Optional[str]]:
        """
        列出目錄內容

        Args:
            dir_path: 目錄路徑

        Returns:
            (目錄內容列表, 錯誤消息)
        """
        # 檢查路徑安全性
        is_safe, error_msg = FileManager.is_path_safe(dir_path)
        if not is_safe:
            return None, error_msg

        abs_path = os.path.abspath(dir_path)

        # 檢查是否為目錄
        if not os.path.isdir(abs_path):
            return None, f"不是目錄：{dir_path}"

        # 列出目錄內容
        try:
            items = []
            for item in os.listdir(abs_path):
                item_path = os.path.join(abs_path, item)
                item_type = "dir" if os.path.isdir(item_path) else "file"
                items.append({
                    "name": item,
                    "type": item_type,
                    "path": item_path
                })
            return items, None
        except Exception as e:
            return None, f"列出目錄失敗：{str(e)}"

    @staticmethod
    def get_file_info(file_path: str) -> Tuple[Optional[dict], Optional[str]]:
        """
        獲取文件信息

        Args:
            file_path: 文件路徑

        Returns:
            (文件信息, 錯誤消息)
        """
        # 檢查路徑安全性
        is_safe, error_msg = FileManager.is_path_safe(file_path)
        if not is_safe:
            return None, error_msg

        abs_path = os.path.abspath(file_path)

        try:
            stat = os.stat(abs_path)
            info = {
                "path": abs_path,
                "name": os.path.basename(abs_path),
                "size": stat.st_size,
                "size_mb": stat.st_size / 1024 / 1024,
                "is_file": os.path.isfile(abs_path),
                "is_dir": os.path.isdir(abs_path),
                "modified": stat.st_mtime
            }
            return info, None
        except Exception as e:
            return None, f"獲取文件信息失敗：{str(e)}"
