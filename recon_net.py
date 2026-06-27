import nmap
import requests
from colorama import Fore, Style

def sweep(subnet):
    result = [Fore.CYAN + f"\n[*] Sweeping subnet: {subnet}"]
    nm = nmap.PortScanner()
    nm.scan(hosts=subnet, arguments='-sn')
    result.append(Fore.GREEN + "\nIP Address\t\tStatus\n-----------------------------------------")
    count = 0
    for host in nm.all_hosts():
        result.append(Fore.YELLOW + f"{host}\t\t{nm[host].state().upper()}")
        count += 1
    result.append(Fore.CYAN + f"[*] Sweep complete. {count} nodes discovered.\n")
    return result

def probe(ip):
    result = [Fore.CYAN + f"\n[*] Initiating deep probe on {ip}..."]
    nm = nmap.PortScanner()
    nm.scan(ip, arguments='-sV -T4 -p 21,22,80,443,8080,3306,3389')
    result.append(Fore.GREEN + "\nPORT\tSTATE\tSERVICE\t\tVERSION\n---------------------------------------------------")
    try:
        for proto in nm[ip].all_protocols():
            lport = nm[ip][proto].keys()
            for port in sorted(lport):
                state = nm[ip][proto][port]['state']
                svc = nm[ip][proto][port]['name']
                ver = nm[ip][proto][port]['product'] + " " + nm[ip][proto][port]['version']
                if state == 'open':
                    result.append(Fore.RED + Style.BRIGHT + f"{port}/{proto}\t{state}\t{svc}\t\t{ver}")
                else:
                    result.append(Fore.YELLOW + f"{port}/{proto}\t{state}\t{svc}")
    except KeyError:
        result.append(Fore.RED + "[!] No open ports detected.")
    result.append("\n")
    return result

def mac_lookup(mac):
    result = [Fore.CYAN + f"\n[*] Looking up vendor for MAC: {mac}"]
    try:
        response = requests.get(f"https://api.macvendors.com/{mac}", timeout=5)
        if response.status_code == 200:
            result.append(Fore.GREEN + f"[+] Vendor: {response.text}\n")
        else:
            result.append(Fore.RED + "[-] MAC Address not found in database.\n")
    except Exception:
        result.append(Fore.RED + "[!] Connection error to vendor database.\n")
    return result

def aggr_scan(ip):
    result = [Fore.CYAN + f"\n[*] Initiating Aggressive Network Analysis on {ip}..."]
    result.append(Fore.CYAN + "[*] Note: Deep OS Fingerprinting performs best with root privileges.\n")
    
    nm = nmap.PortScanner()
    try:
        # -A triggers aggressive scan (OS, version, scripts, traceroute)
        # -T4 speeds it up. Limiting ports to common ones to save time.
        nm.scan(ip, arguments='-A -T4 -p 21,22,80,443,8080,3306,3389')
        
        if nm.all_hosts():
            host = nm.all_hosts()[0]
            
            # Attempt to extract OS matches
            if 'osmatch' in nm[host] and nm[host]['osmatch']:
                os_name = nm[host]['osmatch'][0]['name']
                accuracy = nm[host]['osmatch'][0]['accuracy']
                result.append(Fore.GREEN + Style.BRIGHT + f"[+] OS Match Guessed: {os_name} (Accuracy: {accuracy}%)")
            else:
                result.append(Fore.YELLOW + "[-] OS Match unavailable (Root privileges missing or host stealthing).")
            
            result.append(Fore.GREEN + "\nPORT\tSTATE\tSERVICE\t\tADVANCED INFO")
            result.append(Fore.GREEN + "---------------------------------------------------")
            
            for proto in nm[host].all_protocols():
                lport = nm[host][proto].keys()
                for port in sorted(lport):
                    state = nm[host][proto][port]['state']
                    service = nm[host][proto][port]['name']
                    # Grab extra info from Nmap's scripting engine
                    extrainfo = nm[host][proto][port].get('extrainfo', '')
                    version = nm[host][proto][port].get('version', '')
                    info = f"{version} {extrainfo}".strip()
                    
                    if state == 'open':
                        result.append(Fore.RED + Style.BRIGHT + f"{port}/{proto}\t{state}\t{service}\t\t{info}")
                    else:
                        result.append(Fore.YELLOW + f"{port}/{proto}\t{state}\t{service}")
        else:
            result.append(Fore.RED + "[!] Host seems down or is dropping our probe packets.")
            
    except Exception as e:
        result.append(Fore.RED + f"[!] Aggressive scan failed: {e}")
        
    result.append("\n")
    return result

