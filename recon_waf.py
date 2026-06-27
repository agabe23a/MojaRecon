import requests
from colorama import Fore, Style

def check_waf(url):
    if not url.startswith("http"): url = "http://" + url
    result = [Fore.CYAN + f"\n[*] Probing for Web Application Firewall (WAF) on {url}..."]
    
    # Common WAF Fingerprints
    waf_signatures = {
        "Cloudflare": ["cf-ray", "__cfduid", "cloudflare"],
        "Akamai": ["akamai-ghost", "akamai-x-cache"],
        "AWS WAF": ["x-amz-id-2", "x-amz-request-id", "awselb"],
        "ModSecurity": ["mod_security", "NOYI"],
        "Barracuda": ["barra_counter_session", "bnaslb"],
        "F5 BIG-IP": ["bigipserver", "TS01", "F5"]
    }

    try:
        # 1. Passive Header Analysis
        response = requests.get(url, timeout=5)
        headers = response.headers
        detected = []

        for waf_name, sigs in waf_signatures.items():
            for sig in sigs:
                # Check both header keys and values
                header_str = str(headers).lower()
                if sig.lower() in header_str:
                    detected.append(waf_name)
                    break

        # 2. Aggressive Provocation (Trigger a 403/406 to see the "Block Page")
        # We send a "malicious" string to see who blocks it
        malicious_url = f"{url}/?id=' OR 1=1--"
        provoke = requests.get(malicious_url, timeout=5)
        
        server_header = headers.get("Server", "Unknown")
        
        if detected:
            for w in set(detected):
                result.append(Fore.RED + Style.BRIGHT + f"[!] WAF DETECTED: {w}")
            result.append(Fore.YELLOW + f"[*] Advice: Use low thread counts and encoded payloads to avoid lockout.")
        elif provoke.status_code in [403, 406, 501]:
            result.append(Fore.RED + "[!] POTENTIAL WAF DETECTED: Server blocked the SQLi probe.")
            result.append(Fore.YELLOW + f"[*] Response Code: {provoke.status_code} | Server: {server_header}")
        else:
            result.append(Fore.GREEN + "[+] No obvious WAF detected. The path looks clear (for now).")

    except Exception as e:
        result.append(Fore.RED + f"[!] Connection error during WAF probe: {e}")

    result.append("\n")
    return result

