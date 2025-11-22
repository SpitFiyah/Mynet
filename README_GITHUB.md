# MyNet - Professional Penetration Testing Framework

<div align="center">

```
███╗   ███╗██╗   ██╗███╗   ██╗███████╗████████╗
████╗ ████║╚██╗ ██╔╝████╗  ██║██╔════╝╚══██╔══╝
██╔████╔██║ ╚████╔╝ ██╔██╗ ██║█████╗     ██║   
██║╚██╔╝██║  ╚██╔╝  ██║╚██╗██║██╔══╝     ██║   
██║ ╚═╝ ██║   ██║   ██║ ╚████║███████╗   ██║   
╚═╝     ╚═╝   ╚═╝   ╚═╝  ╚═══╝╚══════╝   ╚═╝   
```

**Professional Penetration Testing Framework for Kali Linux**

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Linux-green.svg)](https://www.kali.org/)
[![Tools](https://img.shields.io/badge/tools-18+-orange.svg)](#tools-integrated)

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Tools](#tools-integrated) • [Documentation](#documentation)

</div>

---

## 🎯 Overview

**MyNet** is a comprehensive, user-friendly penetration testing framework that integrates 18+ professional security tools into a single, intuitive interface. Designed for Kali Linux, it provides automated workflows for network reconnaissance, exploitation, password cracking, and web application security testing.

### Why MyNet?

- ✅ **All-in-One**: 18+ professional tools in one interface
- ✅ **User-Friendly**: Beautiful UI with progress indicators and helpful hints
- ✅ **Automated**: Pre-built workflows, minimal coding required
- ✅ **Professional**: Industry-standard tools (Metasploit, Nmap, SQLMap, etc.)
- ✅ **Educational**: Built-in help system and guided workflows
- ✅ **Efficient**: Smart defaults and auto-installation

---

## 🚀 Features

### 🔴 Metasploit Integration
- **Payload Generation** (msfvenom) - Windows, Linux, Android backdoors
- **Exploit Search** (msfconsole) - 2000+ exploits database
- **Listener Setup** (multi/handler) - Automatic reverse shell catching

### 💥 Exploitation & Cracking
- **Hydra** - Network login bruteforce (50+ protocols)
- **John the Ripper** - Password hash cracking (100+ hash types)
- **SQLMap** - Automated SQL injection
- **Aircrack-ng** - WiFi WPA/WPA2 cracking
- **SearchSploit** - Offline exploit database (40,000+ exploits)

### 🌐 Network Scanning
- **Nmap** - Comprehensive network/port scanning
- **Masscan** - Ultra-fast port scanning (1000x faster)
- **ARP-scan** - Local network discovery

### 🔍 Web Reconnaissance
- **Nikto** - Web vulnerability scanner
- **Gobuster** - Directory/file bruteforce
- **Whatweb** - Technology fingerprinting

### 📊 Enumeration
- **dnsenum** - DNS enumeration
- **enum4linux** - SMB/Samba enumeration

### 🛠️ Utilities
- **Traceroute** - Network path tracing
- **Whois** - Domain/IP lookup

---

## 📦 Installation

### Prerequisites
- **OS**: Kali Linux (or any Debian-based Linux)
- **Python**: 3.6 or higher
- **Privileges**: Root/sudo for full functionality

### Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/mynet.git
cd mynet

# Install all tools (one command)
sudo apt update && sudo apt install -y \
    metasploit-framework \
    hydra \
    john \
    sqlmap \
    aircrack-ng \
    exploitdb \
    nmap \
    masscan \
    nikto \
    gobuster \
    whatweb \
    arp-scan \
    dnsenum \
    enum4linux \
    traceroute \
    whois

# Make executable
chmod +x mynet_friendly.py

# Run (recommended with sudo)
sudo python3 mynet_friendly.py
```

---

## 🎮 Usage

### Quick Start

```bash
# Run the user-friendly version
sudo python3 mynet_friendly.py

# Or run the professional version
sudo python3 mynet_pro.py

# Or run the original version
sudo python3 mynet.py
```

### Common Workflows

#### 1. Windows Exploitation
```
1. Generate Payload (option 1) → Windows Reverse TCP
2. Start Listener (option 3)
3. Transfer payload to target
4. Execute payload
5. Receive Meterpreter shell!
```

#### 2. Web Application Testing
```
1. Test for SQL Injection (option 6)
2. If vulnerable, enumerate database
3. Dump credentials
4. Gain access
```

#### 3. Network Reconnaissance
```
1. Host Discovery (option 9)
2. Port Scanning (option 11)
3. Service Enumeration
4. Vulnerability Search (option 4)
```

#### 4. WiFi Penetration
```
1. Enable Monitor Mode
2. Scan Networks
3. Capture Handshake
4. Crack Password (option 8)
```

---

## 🛠️ Tools Integrated

| Tool | Purpose | Category |
|------|---------|----------|
| **Metasploit** | Exploitation framework | Exploitation |
| **Hydra** | Network login bruteforce | Password Attacks |
| **John the Ripper** | Hash cracking | Password Attacks |
| **SQLMap** | SQL injection | Web Security |
| **Aircrack-ng** | WiFi cracking | Wireless |
| **SearchSploit** | Exploit database | Research |
| **Nmap** | Port scanning | Scanning |
| **Masscan** | Fast port scanning | Scanning |
| **Nikto** | Web vulnerability scanner | Web Security |
| **Gobuster** | Directory bruteforce | Web Security |
| **Whatweb** | Technology detection | Web Security |
| **ARP-scan** | Local network discovery | Scanning |
| **dnsenum** | DNS enumeration | Enumeration |
| **enum4linux** | SMB enumeration | Enumeration |
| **Traceroute** | Path tracing | Utility |
| **Whois** | Domain lookup | Utility |

---

## 📚 Documentation

- **[README.md](README.md)** - Main documentation
- **[MYNET_PRO_README.md](MYNET_PRO_README.md)** - Professional edition guide
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Quick reference card
- **[TOOLS_SUMMARY.md](TOOLS_SUMMARY.md)** - Complete tools list
- **[UI_UX_FEATURES.md](UI_UX_FEATURES.md)** - UI/UX documentation
- **[CODE_QUALITY_REPORT.md](CODE_QUALITY_REPORT.md)** - Code quality analysis

---

## 🎨 Versions

### 1. **mynet_friendly.py** (Recommended for Beginners)
- ✨ Beautiful UI with colors and emojis
- 📊 Progress indicators
- 💡 Helpful hints and tips
- 🎯 Guided workflows
- ✅ Best for learning

### 2. **mynet_pro.py** (For Advanced Users)
- 🔥 All 18+ tools integrated
- ⚡ Fast and efficient
- 🛠️ Professional workflows
- 📈 Advanced features
- ✅ Best for professionals

### 3. **mynet.py** (Original Version)
- 🎯 Core functionality
- 🔧 10 essential tools
- 📝 Clean and simple
- ✅ Best for quick tasks

---

## ⚠️ Legal Disclaimer

**IMPORTANT**: This tool is for **authorized security testing only**.

### Legal Use Only
- ✅ Your own systems
- ✅ Systems with written permission
- ✅ Authorized penetration testing
- ✅ Educational purposes in controlled environments

### Illegal Use
- ❌ Unauthorized network scanning
- ❌ Hacking without permission
- ❌ Any malicious activities

**Unauthorized use is illegal and may result in criminal prosecution.**

---

## 🎓 Learning Resources

- [Metasploit Unleashed](https://www.offensive-security.com/metasploit-unleashed/)
- [Nmap Documentation](https://nmap.org/book/man.html)
- [SQLMap Wiki](https://github.com/sqlmapproject/sqlmap/wiki)
- [Kali Linux Documentation](https://www.kali.org/docs/)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Metasploit Framework** - Rapid7
- **Nmap** - Gordon Lyon
- **SQLMap** - Bernardo Damele & Miroslav Stampar
- **Hydra** - van Hauser / THC
- **John the Ripper** - Openwall
- **Aircrack-ng** - Thomas d'Otreppe
- All other amazing open-source security tools

---

## 📧 Contact

- **Author**: Your Name
- **GitHub**: [@yourusername](https://github.com/yourusername)
- **Email**: your.email@example.com

---

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

<div align="center">

**Made with ❤️ for the Security Community**

**Happy Ethical Hacking! 🎩🔓**

</div>
