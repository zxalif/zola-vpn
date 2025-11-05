# ZOLA VPN - Python Package

**VPN-enabled HTTP client for Python using WireGuard**

Installable Python package for making HTTP requests through your WireGuard VPN connection.

---

## 📦 Installation

### From Source (Recommended)

```bash
cd zola-vpn/python
pip install -e .
```

### Regular Installation

```bash
pip install /path/to/zola-vpn/python
```

### With Development Dependencies

```bash
pip install -e ".[dev]"
```

---

## 🚀 Quick Start

```python
from zola_vpn import VPNRequests

# Initialize VPN client
vpn = VPNRequests(config_path="./zola-vpn-client.conf")

# Connect to VPN
vpn.connect()

# Make requests (all go through VPN)
response = vpn.get("https://ifconfig.me")
print(response.text)  # Shows 152.42.203.150

# Disconnect when done
vpn.disconnect()
```

---

## 📝 Usage Examples

### Basic Usage

```python
from zola_vpn import VPNRequests

vpn = VPNRequests(config_path="./zola-vpn-client.conf")
vpn.connect()

# GET request
response = vpn.get("https://api.example.com")
print(response.json())

# POST request
response = vpn.post("https://api.example.com/data", json={"key": "value"})

vpn.disconnect()
```

### Context Manager (Auto Connect/Disconnect)

```python
from zola_vpn import VPNContextManager

# Automatically connects and disconnects
with VPNContextManager(config_path="./zola-vpn-client.conf") as vpn:
    response = vpn.get("https://ifconfig.me")
    print(f"IP: {response.text.strip()}")
    # VPN automatically disconnects when exiting context
```

### Auto-Connect Mode

```python
from zola_vpn import VPNRequests

# Auto-connects when making requests
vpn = VPNRequests(config_path="./zola-vpn-client.conf", auto_connect=True)

# Automatically connects if not already connected
response = vpn.get("https://ifconfig.me")
print(f"IP: {response.text.strip()}")

# Disconnect manually when done
vpn.disconnect()
```

### Check VPN Status

```python
from zola_vpn import VPNRequests

vpn = VPNRequests(config_path="./zola-vpn-client.conf")
status = vpn.get_status()

print(status)
# {
#   "enabled": true,
#   "connected": true,
#   "config_path": "./zola-vpn-client.conf",
#   "current_ip": "152.42.203.150"
# }
```

### CLI Command

After installation, you can check VPN status from command line:

```bash
zola-vpn-check
```

---

## 🔧 Configuration

### Environment Variables

```bash
export VPN_ENABLED=true
export VPN_CONFIG_PATH=/path/to/zola-vpn-client.conf
```

### In Code

```python
from zola_vpn import VPNRequests

# Specify config path
vpn = VPNRequests(config_path="/path/to/wg0.conf")

# Or use environment variable
import os
os.environ["VPN_CONFIG_PATH"] = "/path/to/wg0.conf"
vpn = VPNRequests()  # Uses VPN_CONFIG_PATH from env
```

---

## 📚 API Reference

### `VPNRequests`

Main class for VPN-enabled HTTP requests.

**Methods:**
- `connect()` - Connect to VPN
- `disconnect()` - Disconnect from VPN
- `is_connected()` - Check connection status
- `get(url, **kwargs)` - GET request
- `post(url, **kwargs)` - POST request
- `put(url, **kwargs)` - PUT request
- `delete(url, **kwargs)` - DELETE request
- `get_async(url, **kwargs)` - Async GET request
- `get_ip()` - Get current IP address
- `get_status()` - Get VPN status

### `VPNContextManager`

Context manager for automatic connect/disconnect.

**Usage:**
```python
with VPNContextManager(config_path="./config.conf") as vpn:
    # VPN is connected
    response = vpn.get("https://api.example.com")
    # VPN automatically disconnects
```

---

## 🧪 Testing

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Run examples
python examples.py
```

---

## 📦 Package Structure

```
zola-vpn/python/
├── zola_vpn/              # Main package
│   ├── __init__.py        # Package exports
│   └── vpn_requests.py    # VPN client code
├── setup.py               # Setuptools config
├── pyproject.toml         # Modern packaging
├── requirements.txt       # Dependencies
├── README.md              # This file
├── examples.py            # Usage examples
└── .gitignore             # Git ignore
```

---

## 🔗 Integration

### With Regular Requests

Once VPN is connected, **all** Python requests use VPN automatically:

```python
from zola_vpn import VPNRequests
import requests

# Connect VPN once
vpn = VPNRequests(config_path="./zola-vpn-client.conf")
vpn.connect()

# Now ALL requests go through VPN
response = requests.get("https://ifconfig.me")
print(response.text)  # Shows VPN IP

vpn.disconnect()
```

---

## ⚠️ Requirements

- Python 3.8+
- WireGuard installed on system
- VPN client config file (`zola-vpn-client.conf`)
- Sudo privileges for VPN connection

---

## 📝 License

MIT License

---

## 🔗 Repository

- **GitHub:** https://github.com/zxalif/zola-vpn
- **Install:** `pip install git+https://github.com/zxalif/zola-vpn.git#subdirectory=python`

---

**Install as a Python package and use VPN with Python requests easily!** 🚀
