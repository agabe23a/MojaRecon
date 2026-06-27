import subprocess
import requests
from colorama import Fore, Style

def get_my_ip():
    result = [Fore.CYAN + "\n[*] Executing Self-Awareness Audit (Footprint Check)..."]
    
    # 1. Check Public (External) IP
    try:
        r = requests.get('https://api.ipify.org', timeout=5)
        public_ip = r.text.strip()
        result.append(Fore.RED + Style.BRIGHT + f"[!] PUBLIC WAN IP: {public_ip} (This is what the target sees)")
    except Exception:
        result.append(Fore.RED + "[-] PUBLIC WAN IP: [Offline/Unreachable]")

    result.append(Fore.CYAN + "\n[*] Local Interfaces (Unrooted Android/Termux):")
    
    # 2. Check Local (Internal) IPs using standard Android networking tools
    try:
        # 'ip -4 addr show' works natively on Android without root
        output = subprocess.check_output(['ip', '-4', 'addr', 'show'], text=True)
        
        for line in output.split('\n'):
            if 'inet ' in line:
                parts = line.split()
                ip_cidr = parts[1]
                interface = parts[-1]
                
                # Color code based on interface type
                if interface.startswith('wlan'): # WiFi
                    result.append(Fore.GREEN + f"    [+] {interface.ljust(10)} : {ip_cidr}")
                elif interface.startswith('tun'): # VPN
                    result.append(Fore.YELLOW + Style.BRIGHT + f"    [+] {interface.ljust(10)} : {ip_cidr} (VPN Active)")
                elif interface == 'lo': # Localhost
                    result.append(Fore.WHITE + f"    [+] {interface.ljust(10)} : {ip_cidr}")
                else:
                    result.append(Fore.WHITE + f"    [+] {interface.ljust(10)} : {ip_cidr}")
                    
    except Exception as e:
        result.append(Fore.RED + f"[-] Failed to read local interfaces: {e}")

    result.append("\n")
    return result

