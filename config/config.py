"""
配置管理模塊
負責加載和驗證所有配置項
"""
import os
from typing import List, Optional
from dotenv import load_dotenv

# 加載環境變量
load_dotenv()


class Config:
    """應用配置類"""

    # Telegram 配置
    TELEGRAM_BOT_TOKEN: str = os.getenv('TELEGRAM_BOT_TOKEN', '')

    # Claude 模式配置
    CLAUDE_MODE: str = os.getenv('CLAUDE_MODE', 'cli').lower()  # 'cli' 或 'api'

    # Claude API 配置（CLAUDE_MODE=api 時使用）
    CLAUDE_API_KEY: str = os.getenv('CLAUDE_API_KEY', '')
    CLAUDE_MODEL: str = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-5-20250929')

    # Claude CLI 配置（CLAUDE_MODE=cli 時使用）
    CLAUDE_CLI_PATH: str = os.getenv('CLAUDE_CLI_PATH', 'claude')
    CLAUDE_CLI_TIMEOUT: int = int(os.getenv('CLAUDE_CLI_TIMEOUT', '120'))

    # Claude 工作目錄（CLI 模式必填）
    CLAUDE_WORKING_DIR: str = os.getenv('CLAUDE_WORKING_DIR', '')

    # 訪問控制
    ALLOWED_USERS: List[int] = []
    ALLOWED_GROUPS: List[int] = []

    # 文件訪問配置（自動從工作目錄設置）
    ALLOWED_DIRECTORIES: List[str] = []
    READ_ONLY_MODE: bool = os.getenv('READ_ONLY_MODE', 'true').lower() == 'true'

    # 系統提示詞配置
    SYSTEM_PROMPT_KEY: str = os.getenv('SYSTEM_PROMPT_KEY', 'default')

    # Webhook 配置
    WEBHOOK_PORT: int = int(os.getenv('WEBHOOK_PORT', '8443'))
    WEBHOOK_URL: str = os.getenv('WEBHOOK_URL', '')

    # Tunnel 配置
    TUNNEL_SERVICE: str = os.getenv('TUNNEL_SERVICE', 'serveo')
    SERVEO_SUBDOMAIN: str = os.getenv('SERVEO_SUBDOMAIN', 'my-tg-bot')

    @classmethod
    def load(cls):
        """加載並驗證配置"""
        # 解析允許的用戶 ID
        users_str = os.getenv('ALLOWED_USERS', '')
        if users_str:
            cls.ALLOWED_USERS = [int(uid.strip()) for uid in users_str.split(',') if uid.strip()]

        # 解析允許的群組 ID
        groups_str = os.getenv('ALLOWED_GROUPS', '')
        if groups_str:
            cls.ALLOWED_GROUPS = [int(gid.strip()) for gid in groups_str.split(',') if gid.strip()]

        # 自動設置允許的目錄（從工作目錄）
        if cls.CLAUDE_WORKING_DIR:
            cls.ALLOWED_DIRECTORIES = [cls.CLAUDE_WORKING_DIR]
        else:
            # 如果沒有設置工作目錄，嘗試從舊的 ALLOWED_DIRECTORIES 讀取（向後兼容）
            dirs_str = os.getenv('ALLOWED_DIRECTORIES', '')
            if dirs_str:
                cls.ALLOWED_DIRECTORIES = [d.strip() for d in dirs_str.split(',') if d.strip()]

        # 驗證必要配置
        cls.validate()

    @classmethod
    def validate(cls):
        """驗證配置的有效性"""
        errors = []

        # 驗證 Telegram Bot Token
        if not cls.TELEGRAM_BOT_TOKEN:
            errors.append("TELEGRAM_BOT_TOKEN 未設置")

        # 驗證 Claude 模式
        if cls.CLAUDE_MODE not in ['cli', 'api']:
            errors.append(f"CLAUDE_MODE 必須是 'cli' 或 'api'，當前值：{cls.CLAUDE_MODE}")

        # 根據模式驗證相應的配置
        if cls.CLAUDE_MODE == 'api':
            if not cls.CLAUDE_API_KEY:
                errors.append("CLAUDE_MODE=api 時，CLAUDE_API_KEY 必須設置")
        elif cls.CLAUDE_MODE == 'cli':
            # CLI 模式：檢查工作目錄和 CLI 命令
            if not cls.CLAUDE_WORKING_DIR:
                errors.append("CLAUDE_MODE=cli 時，CLAUDE_WORKING_DIR 必須設置")
                errors.append("請在 .env 中設置：CLAUDE_WORKING_DIR=/path/to/your/project")
            else:
                # 檢查目錄是否存在
                if not os.path.exists(cls.CLAUDE_WORKING_DIR):
                    errors.append(f"CLAUDE_WORKING_DIR 指定的目錄不存在：{cls.CLAUDE_WORKING_DIR}")
                elif not os.path.isdir(cls.CLAUDE_WORKING_DIR):
                    errors.append(f"CLAUDE_WORKING_DIR 不是一個目錄：{cls.CLAUDE_WORKING_DIR}")

            # 檢查 CLI 命令
            import shutil
            if not shutil.which(cls.CLAUDE_CLI_PATH):
                errors.append(f"找不到 Claude CLI 命令：{cls.CLAUDE_CLI_PATH}")
                errors.append("請運行 'claude --version' 檢查 Claude Code 是否已安裝")

        if errors:
            raise ValueError(f"配置錯誤：\n" + "\n".join(f"  - {e}" for e in errors))

    @classmethod
    def is_user_allowed(cls, user_id: int) -> bool:
        """檢查用戶是否被允許"""
        # 如果沒有設置白名單，則允許所有用戶
        if not cls.ALLOWED_USERS:
            return True
        return user_id in cls.ALLOWED_USERS

    @classmethod
    def is_group_allowed(cls, group_id: int) -> bool:
        """檢查群組是否被允許"""
        # 如果沒有設置白名單，則允許所有群組
        if not cls.ALLOWED_GROUPS:
            return True
        return group_id in cls.ALLOWED_GROUPS

    @classmethod
    def is_path_allowed(cls, path: str) -> bool:
        """檢查路徑是否在允許的目錄內"""
        abs_path = os.path.abspath(path)
        for allowed_dir in cls.ALLOWED_DIRECTORIES:
            allowed_abs = os.path.abspath(allowed_dir)
            if abs_path.startswith(allowed_abs):
                return True
        return False


# 在模塊導入時加載配置
Config.load()
