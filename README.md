# MyNet - Advanced Network Reconnaissance Tool

A powerful, feature-rich network reconnaissance tool optimized for Kali Linux with native tool integration.

## 🚀 Features (15 Tools Integrated!)

### 📡 Host Discovery
1. **Nmap Host Discovery** - Fast subnet scanning with ping sweeps
2. **ARP Scan** - Lightning-fast local network discovery (requires root)

### 🔓 Port Scanning
3. **Fast Port Scan** - Top 100 ports (nmap -F)
4. **Full Port Scan** - All 65535 ports (nmap -p-)
5. **Aggressive Scan** - OS detection, version detection, scripts (nmap -A)
6. **Stealth SYN Scan** - Stealthy SYN scanning (nmap -sS, requires root)
7. **UDP Scan** - UDP port scanning (nmap -sU, requires root)
8. **Ultra-Fast Scan** - Masscan for blazing-fast discovery (requires root)

### 🌐 Web Reconnaissance
9. **Web Vulnerability Scan** - Nikto integration for comprehensive web testing
10. **Directory Bruteforce** - Gobuster for finding hidden directories/files
11. **Web Technology Detection** - Whatweb for fingerprinting web technologies

### 🔍 Enumeration
12. **DNS Enumeration** - Comprehensive DNS recon with dnsenum
13. **SMB Enumeration** - Windows/Samba enumeration with enum4linux

### 🛠️ Network Utilities
14. **Traceroute** - Network path discovery
15. **Whois Lookup** - Domain/IP registration information

## 🛡️ Integrated Tools

| Tool | Purpose | Requires Root |
|------|---------|---------------|
| **nmap** | Network mapper & port scanner | Some features |
| **masscan** | Ultra-fast port scanner | ✓ |
| **nikto** | Web vulnerability scanner | ✗ |
| **gobuster** | Directory/file bruteforcer | ✗ |
| **arp-scan** | ARP-based host discovery | ✓ |
| **dnsenum** | DNS enumeration | ✗ |
| **enum4linux** | SMB/Samba enumeration | ✗ |
| **whatweb** | Web technology fingerprinting | ✗ |
| **traceroute** | Route tracing | ✗ |
| **whois** | Domain/IP lookup | ✗ |

## 📋 Requirements

- **Platform**: Linux (optimized for Kali Linux)
- **Python**: 3.6+
- **Privileges**: Root/sudo recommended for full functionality
- **Tools**: Auto-installed if missing (requires root)

## 🚀 Installation & Usage

### Quick Start
```bash
# Clone/download to your Kali Linux system
cd /path/to/mynet

# Make executable
chmod +x mynet.py

# Run with sudo for full features
sudo ./mynet.py
```

### Without Root
```bash
# Some features will be limited
python3 mynet.py
```

## 💡 Usage Examples

### 1. Discover All Hosts on Network
```
Select option: 1
Enter subnet: 192.168.1.0/24
```

### 2. Fast ARP Scan (Fastest!)
```
Select option: 2
(Automatically uses your active interface)
```

### 3. Aggressive Port Scan with OS Detection
```
Select option: 5
Enter target IP: 192.168.1.1
```

### 4. Ultra-Fast Masscan
```
Select option: 8
Enter target IP: 192.168.1.1
Enter port range: 1-10000
Enter scan rate: 10000
```

### 5. Web Vulnerability Scan
```
Select option: 9
Enter target: 192.168.1.100
Enter port: 80
```

### 6. Directory Bruteforce
```
Select option: 10
Enter target: 192.168.1.100
Enter wordlist: /usr/share/wordlists/dirb/big.txt
```

### 7. SMB Enumeration
```
Select option: 13
Enter target: 192.168.1.50
```

## 🎯 Code Quality & Safety

### ✅ Static Analysis Verified
- **Syntax**: Python 3 compliant
- **Error Handling**: Comprehensive try-except blocks
- **Timeouts**: All subprocess calls have timeouts
- **Input Validation**: User inputs are validated
- **Safe Defaults**: Sensible defaults for all prompts

### 🔒 Safety Features
- **Root Detection**: Warns when elevated privileges needed
- **Tool Detection**: Checks before running commands
- **Graceful Failures**: Continues even if tools fail
- **User Confirmation**: Asks before installing packages
- **Timeout Protection**: Prevents hanging on network issues

### 🐛 Error Handling
- `subprocess.TimeoutExpired` - Handles hung processes
- `subprocess.CalledProcessError` - Handles command failures
- `json.JSONDecodeError` - Handles malformed output
- `KeyboardInterrupt` - Graceful exit on Ctrl+C
- Generic `Exception` - Catches unexpected errors

## 📊 Feature Comparison

| Feature | Basic Python | MyNet (Linux) |
|---------|--------------|---------------|
| Host Discovery | Slow ping sweep | ✓✓✓ Nmap + ARP |
| Port Scanning | Basic socket | ✓✓✓ Nmap + Masscan |
| OS Detection | TTL only | ✓✓✓ Nmap fingerprinting |
| Service Detection | None | ✓✓✓ Nmap version detection |
| Web Scanning | None | ✓✓✓ Nikto + Gobuster + Whatweb |
| DNS Enum | Basic | ✓✓✓ dnsenum |
| SMB Enum | None | ✓✓✓ enum4linux |
| Stealth Scanning | None | ✓✓✓ Nmap SYN scan |
| Speed | Slow | ✓✓✓ Masscan (1000x faster) |

## 🎨 User Interface

- **Colorized Output**: Easy-to-read color-coded results
- **Clear Menus**: Organized by function category
- **Progress Indicators**: Shows what's happening
- **Error Messages**: Helpful, actionable error messages
- **Root Warnings**: Clear indicators for privileged features

## ⚠️ Legal & Ethical Use

**IMPORTANT**: Only use this tool on:
- Networks you own
- Systems you have explicit permission to test
- Authorized penetration testing engagements

Unauthorized network scanning is illegal in most jurisdictions.

## 🔧 Troubleshooting

### Tool Not Found
```bash
# Manually install missing tools
sudo apt update
sudo apt install nmap masscan nikto gobuster arp-scan dnsenum enum4linux whatweb
```

### Permission Denied
```bash
# Run with sudo
sudo python3 mynet.py
```

### Timeout Errors
- Increase timeout values in code if needed
- Check network connectivity
- Try smaller scan ranges

## 📝 Technical Details

### Architecture
- **Modular Design**: Each tool has its own function
- **Error Isolation**: Tool failures don't crash the program
- **Resource Management**: Proper cleanup of subprocesses
- **Type Safety**: Uses `shutil.which()` for reliable tool detection

### Performance
- **Parallel Scanning**: Nmap/Masscan use multi-threading
- **Optimized Defaults**: Sensible scan rates and timeouts
- **Efficient Parsing**: Regex-based output parsing

## 🎓 Learning Resources

This tool integrates industry-standard tools. Learn more:
- [Nmap Documentation](https://nmap.org/book/man.html)
- [Masscan GitHub](https://github.com/robertdavidgraham/masscan)
- [Nikto Documentation](https://cirt.net/Nikto2)
- [Gobuster GitHub](https://github.com/OJ/gobuster)

## 📜 License

Educational and authorized security testing only. Use responsibly.

---

**Happy Ethical Hacking! 🎩🔓**
