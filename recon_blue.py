import subprocess
import json
import os
import math
import requests
from colorama import Fore, Style

def estimate_distance(rssi):
    """
    Calculates physical distance using the Log-Distance Path Loss Model.
    Formula: d = 10 ^ ((P0 - RSSI) / (10 * n))
    """
    # P0 is the signal strength (dBm) at exactly 1 meter distance (average for BLE is -59)
    # n is the path loss environmental exponent (2.0 to 3.0 for indoor spaces)
    P0 = -59.0
    n = 2.5
    
    if rssi == 0:
        return -1.0 # Unknown
        
    distance = 10 ** ((P0 - rssi) / (10 * n))
    return round(distance, 2)

def get_vendor(mac):
    """Attempt to identify the hardware manufacturer."""
    oui = mac.replace(':', '')[:6].upper()
    try:
        # A lightweight offline mapping for common BLE targets
        common_ouis = {
            '4C8120': 'Apple (iPhone/AirTag)',
            'D4A33D': 'Samsung',
            '001A7D': 'Sony',
            '94652D': 'OnePlus',
            '0025B3': 'Tile Tracker'
        }
        if oui in common_ouis:
             return common_ouis[oui]
             
        # Fallback to online API if needed
        resp = requests.get(f"https://api.macvendors.com/{mac}", timeout=2)
        if resp.status_code == 200:
            return resp.text
    except:
        pass
    return "Unknown/Spoofed MAC"

def ble_radar():
    result = [Fore.CYAN + "\n[*] Initiating Bluetooth Low Energy (BLE) Radar..."]
    result.append(Fore.CYAN + "[*] Scanning physical airspace for RF signatures. Please wait (10-15s)...\n")
    
    # Check if we are running in Termux
    is_termux = 'com.termux' in os.environ.get('PREFIX', '')
    
    if not is_termux:
        result.append(Fore.RED + "[!] This specific radar module is currently optimized for Android/Termux API.")
        return result

    try:
        # Execute the native Android Bluetooth scan via Termux API
        scan_output = subprocess.check_output(['termux-bluetooth-scan'], timeout=20).decode('utf-8')
        devices = json.loads(scan_output)
        
        if not devices:
            result.append(Fore.YELLOW + "[-] Airspace clear. No BLE devices detected nearby.")
            return result
            
        result.append(Fore.GREEN + f"[*] Radar locked. {len(devices)} physical devices detected.")
        result.append(Fore.GREEN + "\nMAC ADDRESS\t\tDISTANCE\tRSSI\tVENDOR / DEVICE NAME")
        result.append(Fore.GREEN + "-------------------------------------------------------------------------")
        
        # Sort devices by signal strength (closest first)
        devices.sort(key=lambda x: x.get('rssi', -100), reverse=True)
        
        for dev in devices:
            mac = dev.get('mac_address', 'UNKNOWN')
            name = dev.get('name', '(Hidden/Unnamed)')
            rssi = dev.get('rssi', 0)
            
            dist = estimate_distance(rssi)
            dist_str = f"{dist}m" if dist != -1 else "??"
            
            vendor = get_vendor(mac)
            
            # Highlight devices closer than 3 meters in RED (High Proximity Warning)
            if dist != -1 and dist < 3.0:
                result.append(Fore.RED + Style.BRIGHT + f"{mac}\t{dist_str}\t\t{rssi}dBm\t{vendor} | {name}")
            else:
                result.append(Fore.YELLOW + f"{mac}\t{dist_str}\t\t{rssi}dBm\t{vendor} | {name}")
                
    except subprocess.TimeoutExpired:
        result.append(Fore.RED + "[!] RF Scan timed out. Ensure Termux:API app is installed and Location is on.")
    except FileNotFoundError:
        result.append(Fore.RED + "[!] 'termux-api' package missing. Run: pkg install termux-api")
    except Exception as e:
        result.append(Fore.RED + f"[!] Radar malfunction: {e}")
        
    result.append("\n")
    return result

