#!/usr/bin/env python3
"""
MyNet - Advanced Network Reconnaissance Tool
Optimized for Linux/Kali with native tool integration
"""

import socket
import os
import subprocess
import threading
import re
import platform
import sys
import json
import shutil
from datetime import datetime
from pathlib import Path

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_banner():
    """Print tool banner"""
    banner = f"""
{Colors.OKCYAN}{'='*60}
███╗   ███╗██╗   ██╗███╗   ██╗███████╗████████╗
████╗ ████║╚██╗ ██╔╝████╗  ██║██╔════╝╚══██╔══╝
██╔████╔██║ ╚████╔╝ ██╔██╗ ██║█████╗     ██║   
██║╚██╔╝██║  ╚██╔╝  ██║╚██╗██║██╔══╝     ██║   
██║ ╚═╝ ██║   ██║   ██║ ╚████║███████╗   ██║   
╚═╝     ╚═╝   ╚═╝   ╚═╝  ╚═══╝╚══════╝   ╚═╝   
                                                
    Advanced Network Reconnaissance Tool
    Optimized for Linux/Kali Platform
{'='*60}{Colors.ENDC}
    """
    print(banner)

def is_root():
    """Check if running with root privileges"""
    return os.geteuid() == 0 if hasattr(os, 'geteuid') else False

def check_tool_installed(tool_name):
    """Check if a command-line tool is installed"""
    return shutil.which(tool_name) is not None

def install_tool(tool_name, package_name=None):
    """Attempt to install a missing tool using apt"""
    if package_name is None:
        package_name = tool_name
    
    print(f"{Colors.WARNING}[!] {tool_name} not found. Attempting to install...{Colors.ENDC}")
    
    if not is_root():
        print(f"{Colors.FAIL}[!] Root privileges required for installation.{Colors.ENDC}")
        print(f"    Please run: sudo apt install {package_name}")
        return False
    
    try:
        print(f"{Colors.OKBLUE}[*] Updating package lists...{Colors.ENDC}")
        subprocess.run(['apt', 'update'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"{Colors.OKBLUE}[*] Installing {package_name}...{Colors.ENDC}")
        subprocess.run(['apt', 'install', '-y', package_name], check=True)
        print(f"{Colors.OKGREEN}[+] {tool_name} installed successfully!{Colors.ENDC}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"{Colors.FAIL}[!] Failed to install {tool_name}: {e}{Colors.ENDC}")
        return False
    except Exception as e:
        print(f"{Colors.FAIL}[!] Unexpected error: {e}{Colors.ENDC}")
        return False

def get_local_ip():
    """Get local IP address"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def get_gateway():
    """Get default gateway IP"""
    try:
        result = subprocess.run(['ip', 'route'], capture_output=True, text=True, timeout=5)
        for line in result.stdout.splitlines():
            if 'default' in line:
                parts = line.split()
                if 'via' in parts:
                    return parts[parts.index('via') + 1]
        return "Not found"
    except Exception as e:
        return f"Error: {e}"

def get_interface():
    """Get active network interface"""
    try:
        result = subprocess.run(['ip', 'route'], capture_output=True, text=True, timeout=5)
        for line in result.stdout.splitlines():
            if 'default' in line:
                parts = line.split()
                if 'dev' in parts:
                    return parts[parts.index('dev') + 1]
        return None
    except Exception:
        return None

# --- Advanced Scanning with Nmap ---

def nmap_host_discovery(subnet):
    """Use nmap for fast host discovery"""
    if not check_tool_installed('nmap'):
        if not install_tool('nmap'):
            return None
    
    print(f"{Colors.OKBLUE}[*] Running nmap host discovery on {subnet}...{Colors.ENDC}")
    try:
        cmd = ['nmap', '-sn', '-T4', subnet, '-oG', '-']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        
        hosts = []
        for line in result.stdout.splitlines():
            if 'Host:' in line and 'Status: Up' in line:
                parts = line.split()
                ip_idx = parts.index('Host:') + 1
                hosts.append(parts[ip_idx])
        
        if hosts:
            print(f"\n{Colors.OKGREEN}[+] Found {len(hosts)} active hosts:{Colors.ENDC}")
            for host in hosts:
                print(f"    {host}")
        else:
            print(f"{Colors.WARNING}[!] No hosts found{Colors.ENDC}")
        
        return hosts
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Nmap scan timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Nmap scan failed: {e}{Colors.ENDC}")
        return None

def nmap_port_scan(target, scan_type='fast'):
    """Advanced port scanning with nmap"""
    if not check_tool_installed('nmap'):
        if not install_tool('nmap'):
            return None
    
    scan_options = {
        'fast': (['-F', '-T4'], 'Fast scan (top 100 ports)'),
        'common': (['-T4', '--top-ports', '1000'], 'Top 1000 ports'),
        'full': (['-p-', '-T4'], 'All 65535 ports'),
        'aggressive': (['-A', '-T4', '-p-'], 'OS detection, version detection, scripts'),
        'stealth': (['-sS', '-T2', '-f'], 'SYN stealth scan'),
        'udp': (['-sU', '--top-ports', '100'], 'UDP scan (top 100 ports)'),
    }
    
    opts, description = scan_options.get(scan_type, scan_options['fast'])
    print(f"{Colors.OKBLUE}[*] Running nmap {description} on {target}...{Colors.ENDC}")
    
    cmd = ['nmap'] + opts + [target, '-oX', '-']
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Nmap scan timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Nmap scan failed: {e}{Colors.ENDC}")
        return None

def parse_nmap_xml(xml_output):
    """Parse nmap XML output and display results"""
    if not xml_output:
        return
    
    # Parse ports
    ports = re.findall(r'portid="(\d+)".*?protocol="(\w+)".*?state="open".*?name="([^"]*)"', xml_output, re.DOTALL)
    os_matches = re.findall(r'<osmatch name="([^"]*)" accuracy="(\d+)"', xml_output)
    hostnames = re.findall(r'<hostname name="([^"]*)"', xml_output)
    
    if hostnames:
        print(f"\n{Colors.OKGREEN}[+] Hostname(s):{Colors.ENDC}")
        for hostname in hostnames:
            print(f"    {hostname}")
    
    if ports:
        print(f"\n{Colors.OKGREEN}[+] Open Ports:{Colors.ENDC}")
        for port, protocol, service in ports:
            print(f"    {port}/{protocol} - {service}")
    else:
        print(f"{Colors.WARNING}[!] No open ports found{Colors.ENDC}")
    
    if os_matches:
        print(f"\n{Colors.OKGREEN}[+] OS Detection:{Colors.ENDC}")
        for os_name, accuracy in os_matches[:3]:
            print(f"    {os_name} ({accuracy}% accuracy)")

# --- Masscan Integration ---

def masscan_port_scan(target, ports='0-65535', rate='1000'):
    """Ultra-fast port scanning with masscan"""
    if not check_tool_installed('masscan'):
        if not install_tool('masscan'):
            return None
    
    if not is_root():
        print(f"{Colors.WARNING}[!] Masscan requires root privileges{Colors.ENDC}")
        return None
    
    print(f"{Colors.OKBLUE}[*] Running masscan on {target} (rate: {rate} pps)...{Colors.ENDC}")
    print(f"{Colors.WARNING}[!] This may take a while depending on the port range and rate{Colors.ENDC}")
    
    try:
        cmd = ['masscan', target, '-p', ports, '--rate', rate, '-oJ', '-']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        # Parse JSON output
        if result.stdout.strip():
            try:
                # Masscan outputs one JSON object per line
                lines = [line for line in result.stdout.strip().split('\n') if line.strip() and not line.strip().startswith('#')]
                if lines:
                    print(f"\n{Colors.OKGREEN}[+] Masscan Results:{Colors.ENDC}")
                    for line in lines:
                        try:
                            data = json.loads(line)
                            if 'ports' in data:
                                for port_info in data['ports']:
                                    print(f"    {port_info['port']}/{port_info.get('proto', 'tcp')} - {port_info.get('status', 'open')}")
                        except json.JSONDecodeError:
                            continue
                else:
                    print(f"{Colors.WARNING}[!] No open ports found{Colors.ENDC}")
            except Exception as e:
                print(f"{Colors.WARNING}[!] Could not parse masscan output: {e}{Colors.ENDC}")
        else:
            print(f"{Colors.WARNING}[!] No results from masscan{Colors.ENDC}")
        
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Masscan timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Masscan failed: {e}{Colors.ENDC}")
        return None

# --- Nikto Web Scanner ---

def nikto_scan(target, port=80):
    """Web vulnerability scanning with Nikto"""
    if not check_tool_installed('nikto'):
        if not install_tool('nikto'):
            return None
    
    print(f"{Colors.OKBLUE}[*] Running Nikto web scan on {target}:{port}...{Colors.ENDC}")
    print(f"{Colors.WARNING}[!] This may take several minutes{Colors.ENDC}")
    
    try:
        cmd = ['nikto', '-h', f"{target}:{port}", '-Format', 'txt']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Nikto scan timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Nikto scan failed: {e}{Colors.ENDC}")
        return None

# --- DNS Enumeration ---

def dns_enum(domain):
    """DNS enumeration with dnsenum"""
    if not check_tool_installed('dnsenum'):
        if not install_tool('dnsenum'):
            return None
    
    print(f"{Colors.OKBLUE}[*] Running DNS enumeration on {domain}...{Colors.ENDC}")
    
    try:
        cmd = ['dnsenum', '--noreverse', domain]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] DNS enumeration timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] DNS enumeration failed: {e}{Colors.ENDC}")
        return None

# --- ARP Scanning ---

def arp_scan(interface=None):
    """Fast ARP scanning with arp-scan"""
    if not check_tool_installed('arp-scan'):
        if not install_tool('arp-scan'):
            return None
    
    if not is_root():
        print(f"{Colors.WARNING}[!] arp-scan requires root privileges{Colors.ENDC}")
        return None
    
    if interface is None:
        interface = get_interface()
    
    if not interface:
        print(f"{Colors.FAIL}[!] Could not determine network interface{Colors.ENDC}")
        return None
    
    print(f"{Colors.OKBLUE}[*] Running ARP scan on interface {interface}...{Colors.ENDC}")
    
    try:
        cmd = ['arp-scan', '--interface', interface, '--localnet']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] ARP scan timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] ARP scan failed: {e}{Colors.ENDC}")
        return None

# --- Gobuster Directory Bruteforce ---

def gobuster_scan(target, wordlist='/usr/share/wordlists/dirb/common.txt'):
    """Directory/file bruteforcing with gobuster"""
    if not check_tool_installed('gobuster'):
        if not install_tool('gobuster'):
            return None
    
    if not os.path.exists(wordlist):
        print(f"{Colors.WARNING}[!] Wordlist not found: {wordlist}{Colors.ENDC}")
        print(f"    Using default wordlist if available...")
        wordlist = '/usr/share/wordlists/dirb/common.txt'
    
    print(f"{Colors.OKBLUE}[*] Running gobuster on {target}...{Colors.ENDC}")
    
    try:
        cmd = ['gobuster', 'dir', '-u', f"http://{target}", '-w', wordlist, '-q']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Gobuster scan timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Gobuster scan failed: {e}{Colors.ENDC}")
        return None

# --- Enum4linux (SMB Enumeration) ---

def enum4linux_scan(target):
    """SMB/Samba enumeration with enum4linux"""
    if not check_tool_installed('enum4linux'):
        if not install_tool('enum4linux'):
            return None
    
    print(f"{Colors.OKBLUE}[*] Running enum4linux on {target}...{Colors.ENDC}")
    
    try:
        cmd = ['enum4linux', '-a', target]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] enum4linux timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] enum4linux failed: {e}{Colors.ENDC}")
        return None

# --- Whatweb (Web Technology Detection) ---

def whatweb_scan(target):
    """Web technology fingerprinting with whatweb"""
    if not check_tool_installed('whatweb'):
        if not install_tool('whatweb'):
            return None
    
    print(f"{Colors.OKBLUE}[*] Running whatweb on {target}...{Colors.ENDC}")
    
    try:
        cmd = ['whatweb', '-v', target]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] whatweb timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] whatweb failed: {e}{Colors.ENDC}")
        return None

# --- Traceroute ---

def traceroute(target):
    """Trace route to target"""
    tool = 'traceroute' if check_tool_installed('traceroute') else 'tracepath'
    
    print(f"{Colors.OKBLUE}[*] Tracing route to {target}...{Colors.ENDC}")
    
    try:
        cmd = [tool, target]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Traceroute timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Traceroute failed: {e}{Colors.ENDC}")
        return None

# --- Whois Lookup ---

def whois_lookup(target):
    """Whois lookup for domain/IP"""
    if not check_tool_installed('whois'):
        if not install_tool('whois'):
            return None
    
    print(f"{Colors.OKBLUE}[*] Running whois lookup on {target}...{Colors.ENDC}")
    
    try:
        cmd = ['whois', target]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        print(result.stdout)
        return result.stdout
    except subprocess.TimeoutExpired:
        print(f"{Colors.FAIL}[!] Whois lookup timed out{Colors.ENDC}")
        return None
    except Exception as e:
        print(f"{Colors.FAIL}[!] Whois lookup failed: {e}{Colors.ENDC}")
        return None

# --- Main Menu ---

def display_menu():
    """Display the main menu"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}")
    print(f"                    MAIN MENU")
    print(f"{'='*60}{Colors.ENDC}")
    
    print(f"\n{Colors.BOLD}HOST DISCOVERY{Colors.ENDC}")
    print(f"{Colors.OKCYAN}1.{Colors.ENDC}  Host Discovery (nmap ping sweep)")
    print(f"{Colors.OKCYAN}2.{Colors.ENDC}  ARP Scan (arp-scan) {Colors.WARNING}[requires root]{Colors.ENDC}")
    
    print(f"\n{Colors.BOLD}PORT SCANNING{Colors.ENDC}")
    print(f"{Colors.OKCYAN}3.{Colors.ENDC}  Fast Port Scan (nmap -F)")
    print(f"{Colors.OKCYAN}4.{Colors.ENDC}  Full Port Scan (nmap all ports)")
    print(f"{Colors.OKCYAN}5.{Colors.ENDC}  Aggressive Scan (nmap -A)")
    print(f"{Colors.OKCYAN}6.{Colors.ENDC}  Stealth SYN Scan (nmap -sS) {Colors.WARNING}[requires root]{Colors.ENDC}")
    print(f"{Colors.OKCYAN}7.{Colors.ENDC}  UDP Scan (nmap -sU) {Colors.WARNING}[requires root]{Colors.ENDC}")
    print(f"{Colors.OKCYAN}8.{Colors.ENDC}  Ultra-Fast Scan (masscan) {Colors.WARNING}[requires root]{Colors.ENDC}")
    
    print(f"\n{Colors.BOLD}WEB RECONNAISSANCE{Colors.ENDC}")
    print(f"{Colors.OKCYAN}9.{Colors.ENDC}  Web Vulnerability Scan (nikto)")
    print(f"{Colors.OKCYAN}10.{Colors.ENDC} Directory Bruteforce (gobuster)")
    print(f"{Colors.OKCYAN}11.{Colors.ENDC} Web Technology Detection (whatweb)")
    
    print(f"\n{Colors.BOLD}ENUMERATION{Colors.ENDC}")
    print(f"{Colors.OKCYAN}12.{Colors.ENDC} DNS Enumeration (dnsenum)")
    print(f"{Colors.OKCYAN}13.{Colors.ENDC} SMB Enumeration (enum4linux)")
    
    print(f"\n{Colors.BOLD}NETWORK UTILITIES{Colors.ENDC}")
    print(f"{Colors.OKCYAN}14.{Colors.ENDC} Traceroute")
    print(f"{Colors.OKCYAN}15.{Colors.ENDC} Whois Lookup")
    
    print(f"\n{Colors.OKCYAN}0.{Colors.ENDC}  Exit")
    print(f"\n{Colors.HEADER}{'='*60}{Colors.ENDC}")

def main():
    print_banner()
    
    # Check if running on Linux
    if platform.system() != 'Linux':
        print(f"{Colors.WARNING}[!] This tool is optimized for Linux/Kali.{Colors.ENDC}")
        print(f"    Some features may not work on {platform.system()}")
        response = input(f"\n{Colors.BOLD}Continue anyway? (y/n): {Colors.ENDC}").strip().lower()
        if response != 'y':
            sys.exit(0)
    
    # Display system info
    local_ip = get_local_ip()
    gateway_ip = get_gateway()
    interface = get_interface()
    
    print(f"\n{Colors.OKGREEN}[+] System Information:{Colors.ENDC}")
    print(f"    Local IP    : {local_ip}")
    print(f"    Gateway     : {gateway_ip}")
    print(f"    Interface   : {interface}")
    print(f"    Root Access : {'Yes' if is_root() else 'No'}")
    
    if not is_root():
        print(f"\n{Colors.WARNING}[!] Some features require root. Run with sudo for full functionality.{Colors.ENDC}")
    
    # Main menu loop
    while True:
        display_menu()
        choice = input(f"\n{Colors.BOLD}Select option: {Colors.ENDC}").strip()
        
        if choice == '0':
            print(f"\n{Colors.OKGREEN}[+] Exiting. Happy hacking!{Colors.ENDC}")
            break
        
        elif choice == '1':
            subnet = input(f"Enter subnet (default {local_ip.rsplit('.', 1)[0]}.0/24): ").strip()
            if not subnet:
                subnet = f"{local_ip.rsplit('.', 1)[0]}.0/24"
            nmap_host_discovery(subnet)
        
        elif choice == '2':
            arp_scan(interface)
        
        elif choice in ['3', '4', '5', '6', '7']:
            target = input(f"Enter target IP (default {gateway_ip}): ").strip() or gateway_ip
            scan_types = {'3': 'fast', '4': 'full', '5': 'aggressive', '6': 'stealth', '7': 'udp'}
            xml_output = nmap_port_scan(target, scan_types[choice])
            if xml_output:
                parse_nmap_xml(xml_output)
        
        elif choice == '8':
            target = input(f"Enter target IP (default {gateway_ip}): ").strip() or gateway_ip
            ports = input("Enter port range (default 0-65535): ").strip() or '0-65535'
            rate = input("Enter scan rate in pps (default 1000): ").strip() or '1000'
            masscan_port_scan(target, ports, rate)
        
        elif choice == '9':
            target = input(f"Enter target IP/domain (default {gateway_ip}): ").strip() or gateway_ip
            port = input("Enter port (default 80): ").strip() or '80'
            nikto_scan(target, port)
        
        elif choice == '10':
            target = input(f"Enter target IP/domain (default {gateway_ip}): ").strip() or gateway_ip
            wordlist = input("Enter wordlist path (default /usr/share/wordlists/dirb/common.txt): ").strip()
            if wordlist:
                gobuster_scan(target, wordlist)
            else:
                gobuster_scan(target)
        
        elif choice == '11':
            target = input(f"Enter target URL (e.g., http://{gateway_ip}): ").strip()
            if target:
                whatweb_scan(target)
        
        elif choice == '12':
            domain = input("Enter domain to enumerate: ").strip()
            if domain:
                dns_enum(domain)
        
        elif choice == '13':
            target = input(f"Enter target IP (default {gateway_ip}): ").strip() or gateway_ip
            enum4linux_scan(target)
        
        elif choice == '14':
            target = input(f"Enter target IP (default {gateway_ip}): ").strip() or gateway_ip
            traceroute(target)
        
        elif choice == '15':
            target = input("Enter domain or IP: ").strip()
            if target:
                whois_lookup(target)
        
        else:
            print(f"{Colors.FAIL}[!] Invalid option{Colors.ENDC}")
        
        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}[!] Interrupted by user{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.FAIL}[!] Unexpected error: {e}{Colors.ENDC}")
        sys.exit(1)
