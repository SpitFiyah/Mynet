# MyNet - Quick Reference Card

## 🚀 Quick Start
```bash
sudo python3 mynet.py
```

## 📋 Menu Options

### Host Discovery
```
1 - Nmap Host Discovery    → Find all devices on subnet
2 - ARP Scan (root)         → Fastest local network scan
```

### Port Scanning
```
3 - Fast Scan               → Top 100 ports (quick)
4 - Full Scan               → All 65535 ports (thorough)
5 - Aggressive Scan         → OS + version + scripts
6 - Stealth SYN (root)      → Stealthy scanning
7 - UDP Scan (root)         → UDP port discovery
8 - Masscan (root)          → Ultra-fast (1000x faster)
```

### Web Recon
```
9  - Nikto                  → Web vulnerability scanner
10 - Gobuster               → Directory bruteforce
11 - Whatweb                → Technology fingerprinting
```

### Enumeration
```
12 - DNS Enum               → Subdomain discovery
13 - SMB Enum               → Windows/Samba enumeration
```

### Utilities
```
14 - Traceroute             → Network path tracing
15 - Whois                  → Domain/IP lookup
```

## 💡 Common Workflows

### 1. Network Discovery
```
Step 1: Option 1 (Nmap host discovery)
Step 2: Option 2 (ARP scan for verification)
```

### 2. Target Reconnaissance
```
Step 1: Option 5 (Aggressive scan for OS/services)
Step 2: Option 11 (Whatweb if web server found)
Step 3: Option 9 (Nikto for vulnerabilities)
```

### 3. Web Application Testing
```
Step 1: Option 11 (Whatweb - identify tech stack)
Step 2: Option 10 (Gobuster - find hidden dirs)
Step 3: Option 9 (Nikto - find vulnerabilities)
```

### 4. Windows Target
```
Step 1: Option 5 (Aggressive scan)
Step 2: Option 13 (enum4linux for SMB)
```

## ⚡ Speed Comparison

| Scan Type | Speed | Accuracy | Use Case |
|-----------|-------|----------|----------|
| ARP Scan | ⚡⚡⚡⚡⚡ | ✓✓✓ | Local network only |
| Masscan | ⚡⚡⚡⚡ | ✓✓ | Quick port discovery |
| Nmap Fast | ⚡⚡⚡ | ✓✓✓ | Balanced |
| Nmap Full | ⚡ | ✓✓✓✓ | Thorough scan |
| Nmap Aggressive | ⚡ | ✓✓✓✓✓ | Complete recon |

## 🎯 Default Values

| Prompt | Default |
|--------|---------|
| Subnet | Your_IP.0/24 |
| Target IP | Gateway IP |
| Port Range | 0-65535 |
| Masscan Rate | 1000 pps |
| Nikto Port | 80 |
| Wordlist | /usr/share/wordlists/dirb/common.txt |

## 🔑 Keyboard Shortcuts

```
Ctrl+C  → Interrupt current scan
Enter   → Use default value
0       → Exit program
```

## ⚠️ Root Required For

- ARP Scan (option 2)
- Stealth SYN Scan (option 6)
- UDP Scan (option 7)
- Masscan (option 8)
- Tool installation

## 📁 Common Wordlists (Kali)

```
/usr/share/wordlists/dirb/common.txt        → Small (4614 entries)
/usr/share/wordlists/dirb/big.txt           → Large (20469 entries)
/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt → Huge
```

## 🐛 Troubleshooting

### "Tool not found"
```bash
sudo apt install nmap masscan nikto gobuster arp-scan dnsenum enum4linux whatweb
```

### "Permission denied"
```bash
sudo python3 mynet.py
```

### Scan hangs
```
Press Ctrl+C to interrupt
Reduce scan range or rate
```

### No results
```
Check target is reachable: ping <target>
Verify network connectivity
Try different scan type
```

## 📊 Output Interpretation

### Nmap Port States
```
open       → Service is listening
closed     → Port is accessible but no service
filtered   → Firewall blocking
```

### OS Detection Accuracy
```
90-100%    → Very confident
70-89%     → Likely correct
<70%       → Uncertain
```

### Masscan Output
```
open       → Port responded
```

## 🎓 Pro Tips

1. **Start Fast, Go Deep**
   - Begin with fast scans (option 3)
   - Follow up with targeted scans on interesting hosts

2. **Combine Tools**
   - Use multiple tools for verification
   - Cross-reference results

3. **Save Output**
   - Redirect output: `sudo python3 mynet.py > scan_results.txt`
   - Or use `tee`: `sudo python3 mynet.py | tee scan.log`

4. **Stealth vs Speed**
   - Stealth scan (option 6) → Slower, harder to detect
   - Masscan (option 8) → Faster, more noticeable

5. **Web Scanning**
   - Always start with whatweb (option 11)
   - Use gobuster (option 10) before nikto (option 9)

## 🔒 Legal Reminder

**ONLY scan networks you own or have permission to test!**

Unauthorized scanning is illegal. Always get written permission.

## 📞 Quick Help

```
Tool stuck?     → Ctrl+C
Need root?      → sudo python3 mynet.py
Install tools?  → sudo apt install <tool>
Read docs?      → cat README.md
```

---

**Happy Ethical Hacking! 🎩**
