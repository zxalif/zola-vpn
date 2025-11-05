"""
ZOLA VPN - Python Package

VPN-enabled HTTP client for Python using WireGuard.

Usage:
    from zola_vpn import VPNRequests
    
    vpn = VPNRequests(config_path="./zola-vpn-client.conf")
    vpn.connect()
    response = vpn.get("https://ifconfig.me")
    print(response.text)  # Shows VPN IP
    vpn.disconnect()
"""

from .vpn_requests import (
    VPNRequests,
    VPNContextManager,
    VPNAsyncContextManager
)

__version__ = "1.0.0"
__all__ = ["VPNRequests", "VPNContextManager", "VPNAsyncContextManager"]

