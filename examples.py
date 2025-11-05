"""
Examples of using zola-vpn Python package

Install first: pip install -e .

These examples show how to use the VPN-enabled HTTP client.
"""

import os
import sys
from pathlib import Path

# Import from installed package
from zola_vpn import VPNRequests, VPNContextManager


# Example 1: Basic usage with auto-connect
def example_basic():
    """Basic usage - auto-connects when making requests"""
    print("Example 1: Basic Usage")
    print("=" * 50)
    
    # Initialize VPN client
    vpn = VPNRequests(config_path="./zola-vpn-client.conf")
    
    # Make request (auto-connects if needed)
    response = vpn.get("https://ifconfig.me")
    print(f"Your IP: {response.text.strip()}")
    
    # Check status
    status = vpn.get_status()
    print(f"VPN Status: {status}")
    
    # Disconnect when done
    vpn.disconnect()


# Example 2: Manual connection control
def example_manual():
    """Manual connection control"""
    print("\nExample 2: Manual Connection")
    print("=" * 50)
    
    vpn = VPNRequests(config_path="./zola-vpn-client.conf", auto_connect=False)
    
    # Connect manually
    if vpn.connect():
        print("✅ VPN connected")
        
        # Make requests
        response = vpn.get("https://httpbin.org/ip")
        print(f"Response: {response.json()}")
        
        # Get current IP
        ip = vpn.get_ip()
        print(f"Current IP: {ip}")
        
        # Disconnect
        vpn.disconnect()
        print("✅ VPN disconnected")
    else:
        print("❌ Failed to connect")


# Example 3: Using context manager
def example_context_manager():
    """Using context manager (automatic connect/disconnect)"""
    print("\nExample 3: Context Manager")
    print("=" * 50)
    
    with VPNContextManager(config_path="./zola-vpn-client.conf") as vpn:
        # VPN is automatically connected
        print("✅ VPN connected (via context manager)")
        
        # Make requests
        response = vpn.get("https://httpbin.org/get")
        print(f"Status: {response.status_code}")
        
        # Get IP
        ip = vpn.get_ip()
        print(f"Current IP: {ip}")
        
        # VPN automatically disconnects when exiting context
    print("✅ VPN disconnected (context exited)")


# Example 4: Scraping Reddit through VPN
def example_reddit_scraping():
    """Example: Scraping Reddit through VPN"""
    print("\nExample 4: Reddit Scraping")
    print("=" * 50)
    
    vpn = VPNRequests(config_path="./zola-vpn-client.conf")
    
    try:
        # Connect to VPN
        if vpn.connect():
            print("✅ VPN connected")
            print(f"VPN IP: {vpn.get_ip()}")
            
            # Make request to Reddit API
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }
            
            response = vpn.get(
                "https://www.reddit.com/r/cybersecurity/hot.json",
                headers=headers,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                posts = data.get("data", {}).get("children", [])
                print(f"✅ Fetched {len(posts)} posts from Reddit")
                print(f"First post: {posts[0]['data']['title'][:50]}...")
            else:
                print(f"❌ Error: {response.status_code}")
        
    finally:
        vpn.disconnect()


# Example 5: Async requests with httpx
async def example_async():
    """Async requests with httpx"""
    print("\nExample 5: Async Requests")
    print("=" * 50)
    
    vpn = VPNRequests(config_path="./zola-vpn-client.conf")
    
    if vpn.connect():
        print("✅ VPN connected")
        
        # Async GET request
        response = await vpn.get_async("https://ifconfig.me")
        print(f"IP: {response.text.strip()}")
        
        # Async POST request
        response = await vpn.post_async(
            "https://httpbin.org/post",
            json={"test": "data"}
        )
        print(f"POST Status: {response.status_code}")
        
        # Async get IP
        ip = await vpn.get_ip_async()
        print(f"Current IP: {ip}")
        
        vpn.disconnect()

# Example 6: Async context manager
async def example_async_context():
    """Async context manager"""
    print("\nExample 6: Async Context Manager")
    print("=" * 50)
    
    from zola_vpn import VPNAsyncContextManager
    
    async with VPNAsyncContextManager(config_path="./zola-vpn-client.conf") as vpn:
        print("✅ VPN connected (async context)")
        
        # Make async requests
        response = await vpn.get_async("https://ifconfig.me")
        print(f"IP: {response.text.strip()}")
        
        # VPN auto-disconnects when exiting context
    print("✅ VPN disconnected (context exited)")


# Example 7: Integration with existing code
def example_integration():
    """How to integrate with existing requests code"""
    print("\nExample 7: Integration")
    print("=" * 50)
    
    # Instead of:
    # import requests
    # response = requests.get("https://api.example.com")
    
    # Use:
    from vpn_requests import VPNRequests
    
    vpn = VPNRequests(config_path="./zola-vpn-client.conf")
    
    # Now use vpn.get() instead of requests.get()
    response = vpn.get("https://api.example.com")
    
    # All other requests methods work the same
    # vpn.post(), vpn.put(), vpn.delete(), etc.
    
    print("✅ Using VPN-enabled requests")


if __name__ == "__main__":
    print("ZOLA VPN - Python Requests Examples")
    print("=" * 50)
    
    # Check if config exists
    config_path = "./zola-vpn-client.conf"
    if not os.path.exists(config_path):
        print(f"⚠️  Config file not found: {config_path}")
        print("Please download it from your droplet:")
        print("scp root@152.42.203.150:/root/zola-vpn-client.conf ./zola-vpn-client.conf")
        sys.exit(1)
    
    # Run examples
    try:
        example_basic()
        example_manual()
        example_context_manager()
        example_reddit_scraping()
        example_integration()
        
        # Async examples
        import asyncio
        asyncio.run(example_async())
        asyncio.run(example_async_context())
        
    except KeyboardInterrupt:
        print("\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

