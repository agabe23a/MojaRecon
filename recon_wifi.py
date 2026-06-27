import subprocess
import json
import os
from colorama import Fore, Style

def wifi_scan():
    result = [Fore.CYAN + "\n[*] Scanning WiFi Airspace for Access Points (APs)..."]
    result.append(Fore.CYAN + "[*] Analyzing SSIDs, BSSIDs, and Encryption... (10s)\n")

    is_termux = 'com.termux' in os.environ.get('PREFIX', '')
    if not is_termux:
        return [Fore.RED + "[!] WiFi API is only available in Termux/Android mode.\n"]

    try:
        # termux-wifi-scaninfo returns a JSON list of nearby APs
        scan_output = subprocess.check_output(['termux-wifi-scaninfo'], timeout=15).decode('utf-8')
        networks = json.loads(scan_output)

        if not networks:
            result.append(Fore.YELLOW + "[-] No WiFi networks detected. Is Location and WiFi turned on?")
            return result

        result.append(Fore.GREEN + f"[*] Found {len(networks)} Access Points.")
        result.append(Fore.GREEN + "\nSSID\t\t\tSIGNAL\tFREQ\tBSSID\t\t\tSECURITY")
        result.append(Fore.GREEN + "--------------------------------------------------------------------------------")

        # Sort by signal strength (RSSI)
        networks.sort(key=lambda x: x.get('rssi', -100), reverse=True)

        for net in networks:
            ssid = net.get('ssid', '(Hidden SSID)')
            if not ssid: ssid = "(Hidden SSID)"
            
            rssi = net.get('rssi', 0)
            freq = net.get('frequency', 0)
            bssid = net.get('bssid', '??:??:??:??')
            caps = net.get('capabilities', 'OPEN')

            # Identify Band
            band = "2.4GHz" if freq < 3000 else "5GHz"
            
            # Security Highlight: Mark OPEN or WEP networks in RED (High Risk/High Target)
            sec_color = Fore.YELLOW
            if "WPA3" in caps: sec_color = Fore.GREEN # Modern/Strong
            if "WPA2" in caps: sec_color = Fore.WHITE # Standard
            if "WPA" not in caps or "WEP" in caps: 
                sec_color = Fore.RED + Style.BRIGHT # Vulnerable or Open

            # Truncate long SSIDs for terminal alignment
            ssid_disp = (ssid[:18] + '..') if len(ssid) > 18 else ssid.ljust(20)

            result.append(f"{Fore.WHITE}{ssid_disp}\t{rssi}dBm\t{band}\t{bssid}\t{sec_color}{caps}")

    except Exception as e:
        result.append(Fore.RED + f"[!] WiFi Scan failed: {e}")
        result.append(Fore.YELLOW + "[*] Ensure Termux:API is installed and Location is ON.")

    result.append("\n")
    return result

