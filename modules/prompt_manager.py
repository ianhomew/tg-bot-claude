"""
提示詞管理模塊
管理系統提示詞的加載、選擇和變量替換
"""
import json
import logging
from pathlib import Path
from typing import Dict, Optional, List

logger = logging.getLogger(__name__)


class PromptManager:
    """提示詞管理器"""

    def __init__(self, prompts_file: str = "prompts.json"):
        """
        初始化提示詞管理器

        Args:
            prompts_file: 提示詞配置文件路徑
        """
        self.prompts_file = Path(prompts_file)
        self.prompts: Dict[str, Dict] = {}
        self._load_prompts()

    def _load_prompts(self):
        """從 JSON 文件加載提示詞"""
        try:
            if not self.prompts_file.exists():
                logger.warning(f"提示詞文件不存在：{self.prompts_file}，將使用默認提示詞")
                self._create_default_prompts()
                return

            with open(self.prompts_file, 'r', encoding='utf-8') as f:
                self.prompts = json.load(f)

            logger.info(f"成功加載 {len(self.prompts)} 個提示詞模板")

        except json.JSONDecodeError as e:
            logger.error(f"提示詞文件 JSON 格式錯誤：{e}")
            self._create_default_prompts()
        except Exception as e:
            logger.error(f"加載提示詞文件失敗：{e}")
            self._create_default_prompts()

    def _create_default_prompts(self):
        """創建默認提示詞（當文件不存在或加載失敗時）"""
        self.prompts = {
            "default": {
                "name": "預設技術助手",
                "description": "標準的技術助手提示詞",
                "prompt": "你是一個技術助手，專門幫助用戶解答技術問題。\n\n{context_info}\n\n回答要簡潔明瞭。"
            }
        }
        logger.info("使用默認提示詞")

    def get_prompt(self, key: str = "default", **kwargs) -> str:
        """
        獲取指定的提示詞並進行變量替換

        Args:
            key: 提示詞的 key
            **kwargs: 用於替換提示詞中變量的參數

        Returns:
            處理後的提示詞字符串
        """
        if key not in self.prompts:
            logger.warning(f"提示詞 key '{key}' 不存在，使用 'default'")
            key = "default"

        prompt_template = self.prompts[key]["prompt"]

        # 進行變量替換
        try:
            prompt = prompt_template.format(**kwargs)
        except KeyError as e:
            logger.warning(f"提示詞變量替換失敗：{e}，使用原始模板")
            prompt = prompt_template

        return prompt

    def list_prompts(self) -> List[Dict[str, str]]:
        """
        列出所有可用的提示詞

        Returns:
            提示詞列表，每個包含 key, name, description
        """
        return [
            {
                "key": key,
                "name": data.get("name", key),
                "description": data.get("description", "無描述")
            }
            for key, data in self.prompts.items()
        ]

    def get_prompt_info(self, key: str) -> Optional[Dict]:
        """
        獲取指定提示詞的完整信息

        Args:
            key: 提示詞的 key

        Returns:
            提示詞信息字典，如果不存在則返回 None
        """
        return self.prompts.get(key)

    def reload(self):
        """重新加載提示詞文件"""
        logger.info("重新加載提示詞...")
        self._load_prompts()


# 全局單例
_prompt_manager: Optional[PromptManager] = None


def get_prompt_manager() -> PromptManager:
    """獲取全局提示詞管理器實例"""
    global _prompt_manager
    if _prompt_manager is None:
        _prompt_manager = PromptManager()
    return _prompt_manager
