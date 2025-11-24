"""
Tunnel 服務模塊
提供抽象接口，支持多種 tunnel 服務（Serveo、ngrok 等）
方便未來替換或擴展
"""
import subprocess
import logging
import time
import re
from abc import ABC, abstractmethod
from typing import Optional, Tuple
from config import Config

logger = logging.getLogger(__name__)


class TunnelService(ABC):
    """Tunnel 服務抽象基類"""

    @abstractmethod
    def start(self, port: int) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        啟動 tunnel 服務

        Args:
            port: 本地端口號

        Returns:
            (是否成功, 公網 URL, 錯誤消息)
        """
        pass

    @abstractmethod
    def stop(self):
        """停止 tunnel 服務"""
        pass

    @abstractmethod
    def is_running(self) -> bool:
        """檢查服務是否正在運行"""
        pass


class ServeoTunnel(TunnelService):
    """Serveo Tunnel 服務（免費）"""

    def __init__(self, subdomain: Optional[str] = None):
        """
        初始化 Serveo tunnel

        Args:
            subdomain: 自定義子域名（可選）
        """
        self.subdomain = subdomain
        self.process = None
        self.public_url = None

    def start(self, port: int) -> Tuple[bool, Optional[str], Optional[str]]:
        """啟動 Serveo tunnel"""
        try:
            # 構建 SSH 命令
            if self.subdomain:
                cmd = [
                    "ssh",
                    "-o", "StrictHostKeyChecking=no",
                    "-o", "ServerAliveInterval=60",
                    "-R", f"{self.subdomain}:80:localhost:{port}",
                    "serveo.net"
                ]
                expected_url = f"https://{self.subdomain}.serveo.net"
            else:
                cmd = [
                    "ssh",
                    "-o", "StrictHostKeyChecking=no",
                    "-o", "ServerAliveInterval=60",
                    "-R", f"80:localhost:{port}",
                    "serveo.net"
                ]
                expected_url = None

            logger.info(f"啟動 Serveo tunnel: {' '.join(cmd)}")

            # 啟動進程
            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            # 等待並解析 URL
            timeout = 30  # 30 秒超時
            start_time = time.time()

            while time.time() - start_time < timeout:
                if self.process.poll() is not None:
                    # 進程已結束
                    stderr = self.process.stderr.read()
                    return False, None, f"Serveo 進程意外結束：{stderr}"

                # 檢查是否有輸出
                try:
                    output = self.process.stderr.readline()
                    if output:
                        logger.info(f"Serveo 輸出：{output.strip()}")

                        # 解析 URL
                        match = re.search(r'Forwarding HTTP traffic from (https://[^\s]+)', output)
                        if match:
                            self.public_url = match.group(1)
                            logger.info(f"✅ Serveo tunnel 已建立：{self.public_url}")
                            return True, self.public_url, None

                except Exception as e:
                    logger.error(f"讀取 Serveo 輸出時發生錯誤：{str(e)}")

                time.sleep(0.5)

            # 超時
            self.stop()
            return False, None, "啟動 Serveo tunnel 超時"

        except FileNotFoundError:
            return False, None, "未找到 SSH 命令，請確保已安裝 OpenSSH"
        except Exception as e:
            return False, None, f"啟動 Serveo 時發生錯誤：{str(e)}"

    def stop(self):
        """停止 Serveo tunnel"""
        if self.process:
            logger.info("正在停止 Serveo tunnel...")
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
            self.process = None
            self.public_url = None

    def is_running(self) -> bool:
        """檢查 Serveo 是否正在運行"""
        return self.process is not None and self.process.poll() is None


class NgrokTunnel(TunnelService):
    """Ngrok Tunnel 服務（需要安裝 ngrok）"""

    def __init__(self, auth_token: Optional[str] = None):
        """
        初始化 Ngrok tunnel

        Args:
            auth_token: Ngrok 認證 token（可選）
        """
        self.auth_token = auth_token
        self.process = None
        self.public_url = None

    def start(self, port: int) -> Tuple[bool, Optional[str], Optional[str]]:
        """啟動 Ngrok tunnel"""
        try:
            # 檢查 ngrok 是否已安裝
            check_cmd = ["ngrok", "version"]
            result = subprocess.run(check_cmd, capture_output=True, text=True)
            if result.returncode != 0:
                return False, None, "未找到 ngrok，請先安裝 ngrok"

            # 如果提供了 auth token，先設置
            if self.auth_token:
                auth_cmd = ["ngrok", "authtoken", self.auth_token]
                subprocess.run(auth_cmd, capture_output=True)

            # 啟動 ngrok
            cmd = ["ngrok", "http", str(port)]
            logger.info(f"啟動 Ngrok tunnel: {' '.join(cmd)}")

            self.process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            # 等待 ngrok 啟動並獲取 URL
            time.sleep(3)

            # 通過 ngrok API 獲取 URL
            try:
                import requests
                response = requests.get("http://localhost:4040/api/tunnels")
                tunnels = response.json()["tunnels"]
                if tunnels:
                    self.public_url = tunnels[0]["public_url"]
                    logger.info(f"✅ Ngrok tunnel 已建立：{self.public_url}")
                    return True, self.public_url, None
            except Exception as e:
                logger.error(f"獲取 ngrok URL 失敗：{str(e)}")

            return False, None, "無法獲取 ngrok URL"

        except FileNotFoundError:
            return False, None, "未找到 ngrok 命令，請先安裝 ngrok"
        except Exception as e:
            return False, None, f"啟動 Ngrok 時發生錯誤：{str(e)}"

    def stop(self):
        """停止 Ngrok tunnel"""
        if self.process:
            logger.info("正在停止 Ngrok tunnel...")
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
            self.process = None
            self.public_url = None

    def is_running(self) -> bool:
        """檢查 Ngrok 是否正在運行"""
        return self.process is not None and self.process.poll() is None


class LocalhostTunnel(TunnelService):
    """本地服務（不使用 tunnel）"""

    def __init__(self, host: str = "localhost"):
        """
        初始化本地服務

        Args:
            host: 主機地址
        """
        self.host = host
        self.public_url = None

    def start(self, port: int) -> Tuple[bool, Optional[str], Optional[str]]:
        """啟動本地服務（實際上不做任何事）"""
        self.public_url = f"http://{self.host}:{port}"
        logger.info(f"使用本地地址：{self.public_url}")
        return True, self.public_url, None

    def stop(self):
        """停止本地服務（不做任何事）"""
        self.public_url = None

    def is_running(self) -> bool:
        """本地服務始終運行"""
        return True


class TunnelFactory:
    """Tunnel 服務工廠"""

    @staticmethod
    def create(service_type: str = None) -> TunnelService:
        """
        創建 Tunnel 服務實例

        Args:
            service_type: 服務類型（serveo, ngrok, localhost）
                        如果為 None，則從配置讀取

        Returns:
            Tunnel 服務實例
        """
        if service_type is None:
            service_type = Config.TUNNEL_SERVICE.lower()

        if service_type == "serveo":
            subdomain = Config.SERVEO_SUBDOMAIN if Config.SERVEO_SUBDOMAIN else None
            return ServeoTunnel(subdomain=subdomain)
        elif service_type == "ngrok":
            return NgrokTunnel()
        elif service_type == "localhost":
            return LocalhostTunnel()
        else:
            raise ValueError(f"不支持的 tunnel 服務類型：{service_type}")
