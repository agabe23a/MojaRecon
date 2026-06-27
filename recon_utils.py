import socket
import base64
import os
import platform
from colorama import Fore, Style

def dig(domain):
    result = [Fore.CYAN + f"\n[*] Resolving DNS for: {domain}"]
    try:
        hostname, aliases, ips = socket.gethostbyname_ex(domain)
        result.append(Fore.GREEN + f"[+] Primary Hostname: {hostname}")
        for ip in ips:
            result.append(Fore.YELLOW + f"[+] IP Address: {ip}")
    except socket.gaierror:
        result.append(Fore.RED + f"[!] Failed to resolve {domain}.")
    result.append("\n")
    return result

def b64enc(text):
    encoded = base64.b64encode(text.encode()).decode()
    return [Fore.CYAN + "\n[*] Base64 Encoded:", Fore.GREEN + encoded + "\n"]

def b64dec(text):
    try:
        decoded = base64.b64decode(text.encode()).decode()
        return [Fore.CYAN + "\n[*] Base64 Decoded:", Fore.GREEN + decoded + "\n"]
    except Exception:
        return [Fore.RED + "\n[!] Invalid Base64 string.\n"]

def hashid(hash_str):
    result = [Fore.CYAN + f"\n[*] Analyzing Hash: {hash_str}"]
    length = len(hash_str)
    if length == 32: result.append(Fore.GREEN + "[+] Likely MD5")
    elif length == 40: result.append(Fore.GREEN + "[+] Likely SHA-1")
    elif length == 64: result.append(Fore.GREEN + "[+] Likely SHA-256")
    elif length == 128: result.append(Fore.GREEN + "[+] Likely SHA-512")
    else: result.append(Fore.RED + "[-] Unknown Hash Format")
    result.append("\n")
    return result

def sysinfo():
    result = [Fore.CYAN + "\n[*] Target Local System Info:"]
    result.append(Fore.GREEN + f"OS: {platform.system()} {platform.release()}")
    result.append(Fore.GREEN + f"Architecture: {platform.machine()}")
    result.append(Fore.GREEN + f"User: {os.getlogin() if hasattr(os, 'getlogin') else 'Termux User'}\n")
    return result
