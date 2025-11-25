#!/usr/bin/env python3
"""
Telegram Claude Bot 主程序
連接 Telegram Bot 與本地 Claude API
"""
import sys
import logging
import argparse
import signal
from config import Config
from modules import TelegramBot, TunnelFactory

# 設置日誌
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def print_banner():
    """打印啟動橫幅"""
    banner = """
╔══════════════════════════════════════════════════════╗
║       Telegram Claude Bot - 技術助手               ║
║       讓你在手機上隨時使用 Claude                    ║
╚══════════════════════════════════════════════════════╝
    """
    print(banner)


def print_config_info():
    """打印配置信息"""
    print("\n📋 當前配置：")

    # Claude 模式
    mode_emoji = "💻" if Config.CLAUDE_MODE == "cli" else "🌐"
    mode_text = "CLI (免費)" if Config.CLAUDE_MODE == "cli" else "API (付費)"
    print(f"  {mode_emoji} Claude 模式：{mode_text}")

    if Config.CLAUDE_MODE == "api":
        print(f"  • Claude 模型：{Config.CLAUDE_MODEL}")

    print(f"  • 唯讀模式：{'✅ 是' if Config.READ_ONLY_MODE else '❌ 否'}")
    print(f"  • 允許的目錄：{', '.join(Config.ALLOWED_DIRECTORIES) if Config.ALLOWED_DIRECTORIES else '未設置'}")

    if Config.ALLOWED_USERS:
        print(f"  • 允許的用戶：{len(Config.ALLOWED_USERS)} 個用戶")
    else:
        print(f"  • 允許的用戶：所有用戶")

    if Config.ALLOWED_GROUPS:
        print(f"  • 允許的群組：{len(Config.ALLOWED_GROUPS)} 個群組")
    else:
        print(f"  • 允許的群組：所有群組")

    print(f"  • Tunnel 服務：{Config.TUNNEL_SERVICE}")
    print()


def main():
    """主函數"""
    # 解析命令行參數
    parser = argparse.ArgumentParser(description='Telegram Claude Bot')
    parser.add_argument(
        '--mode',
        choices=['polling', 'webhook'],
        default='polling',
        help='運行模式：polling（輪詢）或 webhook'
    )
    parser.add_argument(
        '--tunnel',
        choices=['serveo', 'ngrok', 'localhost'],
        help='Tunnel 服務類型（覆蓋配置文件）'
    )
    args = parser.parse_args()

    # 打印啟動信息
    print_banner()

    try:
        # 加載並驗證配置
        logger.info("正在加載配置...")
        Config.load()
        Config.validate()
        print_config_info()

    except ValueError as e:
        logger.error(f"配置錯誤：{e}")
        print(f"\n❌ {e}")
        print("\n請檢查 .env 文件並確保所有必需的配置項都已正確設置。")
        print("參考 .env.example 文件了解配置格式。")
        sys.exit(1)

    # 創建 Telegram Bot
    logger.info("正在初始化 Telegram Bot...")
    bot = TelegramBot()

    # 根據模式運行
    if args.mode == 'polling':
        # Polling 模式（推薦用於開發和測試）
        logger.info("🚀 使用 Polling 模式啟動...")
        print("✅ Bot 已啟動！(Polling 模式)")
        print("💡 提示：按 Ctrl+C 停止 Bot\n")

        try:
            bot.run(use_webhook=False)
        except KeyboardInterrupt:
            logger.info("收到停止信號，正在關閉...")
            print("\n👋 Bot 已停止")

    else:
        # Webhook 模式（需要公網 URL）
        logger.info("🚀 使用 Webhook 模式啟動...")

        # 創建 Tunnel 服務
        tunnel_type = args.tunnel if args.tunnel else None
        tunnel = TunnelFactory.create(tunnel_type)

        # 停止 Tunnel 的函數
        def stop_tunnel(signum=None, frame=None):
            logger.info("正在停止 Tunnel 服務...")
            tunnel.stop()
            sys.exit(0)

        # 註冊信號處理
        signal.signal(signal.SIGINT, stop_tunnel)
        signal.signal(signal.SIGTERM, stop_tunnel)

        try:
            # 啟動 Tunnel
            logger.info(f"正在啟動 {Config.TUNNEL_SERVICE} tunnel...")
            success, public_url, error = tunnel.start(Config.WEBHOOK_PORT)

            if not success:
                logger.error(f"啟動 Tunnel 失敗：{error}")
                print(f"\n❌ 啟動 Tunnel 失敗：{error}")
                print("\n💡 建議：")
                print("  1. 使用 Polling 模式：python main.py --mode polling")
                print("  2. 檢查網絡連接")
                print("  3. 嘗試其他 Tunnel 服務：--tunnel ngrok 或 --tunnel localhost")
                sys.exit(1)

            print(f"✅ Tunnel 已建立：{public_url}")
            print(f"✅ Bot 已啟動！(Webhook 模式)")
            print("💡 提示：按 Ctrl+C 停止 Bot\n")

            # 運行 Bot
            bot.run(use_webhook=True, webhook_url=public_url)

        except KeyboardInterrupt:
            logger.info("收到停止信號，正在關閉...")
            tunnel.stop()
            print("\n👋 Bot 已停止")
        except Exception as e:
            logger.error(f"運行時發生錯誤：{str(e)}")
            tunnel.stop()
            print(f"\n❌ 發生錯誤：{str(e)}")
            sys.exit(1)


if __name__ == '__main__':
    main()
