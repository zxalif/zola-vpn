"""
VPN-enabled HTTP Client for Python

Use this module to make HTTP requests through your WireGuard VPN connection.
"""

import os
import subprocess
import logging
from typing import Optional, Dict, Any
import requests
import httpx

logger = logging.getLogger(__name__)


class VPNRequests:
    """
    HTTP client that routes requests through WireGuard VPN
    
    Usage:
        vpn = VPNRequests(config_path="/path/to/wg0.conf")
        vpn.connect()
        response = vpn.get("https://api.example.com")
        vpn.disconnect()
    """
    
    def __init__(self, config_path: Optional[str] = None, auto_connect: bool = True):
        """
        Initialize VPN-enabled requests client
        
        Args:
            config_path: Path to WireGuard config file (default: ./zola-vpn-client.conf)
            auto_connect: Automatically connect when making requests
        """
        self.config_path = config_path or os.getenv("VPN_CONFIG_PATH", "./zola-vpn-client.conf")
        self.auto_connect = auto_connect
        self.connected = False
        self.interface = "wg0"
        
        # Check if VPN is enabled
        self.vpn_enabled = os.getenv("VPN_ENABLED", "false").lower() == "true"
        
        logger.info(f"VPNRequests initialized: config={self.config_path}, enabled={self.vpn_enabled}")
    
    def is_connected(self) -> bool:
        """Check if VPN is connected"""
        if not self.vpn_enabled:
            return False
        
        try:
            result = subprocess.run(
                ["wg", "show", self.interface],
                capture_output=True,
                timeout=2
            )
            self.connected = result.returncode == 0
            return self.connected
        except Exception as e:
            logger.error(f"Error checking VPN status: {e}")
            return False
    
    def connect(self) -> bool:
        """Connect to VPN"""
        if not self.vpn_enabled:
            logger.warning("VPN not enabled, skipping connection")
            return False
        
        if self.is_connected():
            logger.info("VPN already connected")
            return True
        
        try:
            logger.info(f"Connecting to VPN: {self.config_path}")
            result = subprocess.run(
                ["sudo", "wg-quick", "up", self.config_path],
                capture_output=True,
                timeout=30
            )
            
            if result.returncode == 0:
                self.connected = True
                logger.info("VPN connected successfully")
                return True
            else:
                logger.error(f"VPN connection failed: {result.stderr.decode()}")
                return False
        except Exception as e:
            logger.error(f"Error connecting to VPN: {e}")
            return False
    
    def disconnect(self) -> bool:
        """Disconnect from VPN"""
        if not self.vpn_enabled:
            return False
        
        try:
            result = subprocess.run(
                ["sudo", "wg-quick", "down", self.config_path],
                capture_output=True,
                timeout=10
            )
            self.connected = False
            logger.info("VPN disconnected")
            return result.returncode == 0
        except Exception as e:
            logger.error(f"Error disconnecting VPN: {e}")
            return False
    
    def get(self, url: str, **kwargs) -> requests.Response:
        """GET request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        return requests.get(url, **kwargs)
    
    def post(self, url: str, **kwargs) -> requests.Response:
        """POST request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        return requests.post(url, **kwargs)
    
    def put(self, url: str, **kwargs) -> requests.Response:
        """PUT request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        return requests.put(url, **kwargs)
    
    def delete(self, url: str, **kwargs) -> requests.Response:
        """DELETE request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        return requests.delete(url, **kwargs)
    
    # Async methods using httpx
    async def get_async(self, url: str, **kwargs) -> httpx.Response:
        """Async GET request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        async with httpx.AsyncClient() as client:
            return await client.get(url, **kwargs)
    
    async def post_async(self, url: str, **kwargs) -> httpx.Response:
        """Async POST request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        async with httpx.AsyncClient() as client:
            return await client.post(url, **kwargs)
    
    async def put_async(self, url: str, **kwargs) -> httpx.Response:
        """Async PUT request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        async with httpx.AsyncClient() as client:
            return await client.put(url, **kwargs)
    
    async def delete_async(self, url: str, **kwargs) -> httpx.Response:
        """Async DELETE request through VPN"""
        if self.auto_connect and not self.is_connected():
            self.connect()
        
        async with httpx.AsyncClient() as client:
            return await client.delete(url, **kwargs)
    
    async def get_ip_async(self) -> Optional[str]:
        """Get current IP address asynchronously (should show VPN IP if connected)"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get("https://ifconfig.me", timeout=5.0)
                return response.text.strip()
        except Exception as e:
            logger.error(f"Error getting IP: {e}")
            return None
    
    def get_ip(self) -> Optional[str]:
        """Get current IP address (should show VPN IP if connected)"""
        try:
            response = requests.get("https://ifconfig.me", timeout=5)
            return response.text.strip()
        except Exception as e:
            logger.error(f"Error getting IP: {e}")
            return None
    
    def get_status(self) -> Dict[str, Any]:
        """Get VPN status"""
        return {
            "enabled": self.vpn_enabled,
            "connected": self.is_connected(),
            "config_path": self.config_path,
            "current_ip": self.get_ip() if self.is_connected() else None
        }


class VPNContextManager:
    """
    Synchronous context manager for VPN connection
    
    Usage:
        with VPNContextManager(config_path="./zola-vpn-client.conf") as vpn:
            response = vpn.get("https://api.example.com")
            print(vpn.get_ip())
    """
    
    def __init__(self, config_path: Optional[str] = None):
        self.vpn = VPNRequests(config_path=config_path, auto_connect=False)
    
    def __enter__(self):
        self.vpn.connect()
        return self.vpn
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.vpn.disconnect()
        return False


class VPNAsyncContextManager:
    """
    Asynchronous context manager for VPN connection
    
    Usage:
        async with VPNAsyncContextManager(config_path="./zola-vpn-client.conf") as vpn:
            response = await vpn.get_async("https://api.example.com")
            print(await vpn.get_ip_async())
    """
    
    def __init__(self, config_path: Optional[str] = None):
        self.vpn = VPNRequests(config_path=config_path, auto_connect=False)
    
    async def __aenter__(self):
        self.vpn.connect()
        return self.vpn
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.vpn.disconnect()
        return False


def check_vpn_status():
    """CLI function to check VPN status"""
    vpn = VPNRequests(auto_connect=False)
    status = vpn.get_status()
    print(f"VPN Enabled: {status['enabled']}")
    print(f"VPN Connected: {status['connected']}")
    print(f"Current IP: {status['current_ip'] or 'Not connected'}")
    print(f"Config Path: {status['config_path']}")

