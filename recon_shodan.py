import requests
import os
from colorama import Fore, Style

# We store the key locally so you don't have to type it every time
KEY_FILE = "shodan_key.txt"

def set_key(api_key):
    with open(KEY_FILE, "w") as f:
        f.write(api_key.strip())
    return [Fore.GREEN + Style.BRIGHT + "[*] Shodan API key saved successfully and linked to framework.\n"]

def get_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "r") as f:
            return f.read().strip()
    return None

def host_lookup(ip):
    key = get_key()
    if not key:
        return [Fore.RED + "[!] Shodan API key missing. Use command: shodan_key <your_api_key>\n"]

    result = [Fore.CYAN + f"\n[*] Querying Shodan Global Database for IP: {ip}..."]
    result.append(Fore.CYAN + "[*] Utilizing passive reconnaissance (Zero packets sent to target).\n")
    
    try:
        url = f"https://api.shodan.io/shodan/host/{ip}?key={key}"
        resp = requests.get(url, timeout=10)
        
        if resp.status_code == 200:
            data = resp.json()
            
            # Extract Core Intel
            org = data.get('org', 'Unknown Organization')
            os_name = data.get('os', 'Unknown OS')
            ports = data.get('ports', [])
            
            result.append(Fore.GREEN + Style.BRIGHT + f"[+] Organization : {org}")
            result.append(Fore.GREEN + f"[+] Operating Sys: {os_name}")
            result.append(Fore.YELLOW + f"[+] Open Ports   : {', '.join(map(str, ports))}")
            
            # Extract high-value CVE Vulnerabilities if Shodan found them
            vulns = data.get('vulns', [])
            if vulns:
                result.append(Fore.RED + Style.BRIGHT + f"[!] KNOWN VULNERABILITIES (CVEs):")
                # Only list the first 5 to avoid flooding the terminal
                for v in vulns[:5]:
                    result.append(Fore.RED + f"    -> {v}")
                if len(vulns) > 5:
                    result.append(Fore.RED + f"    -> ...and {len(vulns) - 5} more.")
            
            # Extract the specific services running on the ports
            result.append(Fore.CYAN + "\n[*] Fingerprinted Services:")
            for item in data.get('data', []):
                port = item.get('port')
                product = item.get('product', 'Unknown Service/Banner')
                version = item.get('version', '')
                result.append(Fore.WHITE + f"    Port {port}: {product} {version}".strip())
                
        elif resp.status_code == 404:
            result.append(Fore.YELLOW + "[-] No data found for this IP in the Shodan database.")
        elif resp.status_code == 401:
            result.append(Fore.RED + "[!] API Key rejected. Ensure your key is valid.")
        else:
            result.append(Fore.RED + f"[-] Shodan API returned unexpected status code: {resp.status_code}")
            
    except requests.exceptions.RequestException as e:
        result.append(Fore.RED + f"[!] Connection to Shodan failed: {e}")

    result.append("\n")
    return result

