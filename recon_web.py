import requests
import concurrent.futures
import os

from colorama import Fore, Style

def dirscan(ip):
    result = [Fore.CYAN + f"\n[*] Launching web directory scan against http://{ip}..."]
    payloads = ['admin', 'login', 'api', 'uploads', 'backup', 'config.php', 'dashboard', 'robots.txt']
    found = False
    for payload in payloads:
        url = f"http://{ip}/{payload}"
        try:
            resp = requests.get(url, timeout=3)
            if resp.status_code == 200:
                result.append(Fore.RED + Style.BRIGHT + f"[+] FOUND: {url} (Status: 200)")
                found = True
            elif resp.status_code in [401, 403]:
                result.append(Fore.YELLOW + f"[-] FORBIDDEN: {url} (Status: {resp.status_code})")
                found = True
        except requests.exceptions.RequestException:
            pass
    if not found:
        result.append(Fore.CYAN + "[*] No common hidden directories found.")
    result.append("\n")
    return result

def get_headers(url):
    if not url.startswith("http"): url = "http://" + url
    result = [Fore.CYAN + f"\n[*] Fetching HTTP Headers for {url}..."]
    try:
        resp = requests.get(url, timeout=5)
        for key, value in resp.headers.items():
            result.append(Fore.GREEN + f"{key}: " + Fore.YELLOW + value)
    except Exception:
        result.append(Fore.RED + "[!] Failed to connect.")
    result.append("\n")
    return result

def get_robots(url):
    if not url.startswith("http"): url = "http://" + url
    result = [Fore.CYAN + f"\n[*] Fetching robots.txt for {url}..."]
    try:
        resp = requests.get(f"{url}/robots.txt", timeout=5)
        if resp.status_code == 200:
            result.append(Fore.GREEN + resp.text)
        else:
            result.append(Fore.RED + "[-] No robots.txt found.")
    except Exception:
        result.append(Fore.RED + "[!] Failed to connect.")
    result.append("\n")
    return result

def geoip(ip):
    result = [Fore.CYAN + f"\n[*] Locating IP: {ip}"]
    try:
        resp = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
        if resp['status'] == 'success':
            result.append(Fore.GREEN + f"Country: {resp['country']} \nCity: {resp['city']} \nISP: {resp['isp']}")
        else:
            result.append(Fore.RED + "[-] Geolocation failed.")
    except Exception:
        result.append(Fore.RED + "[!] Connection error.")
    result.append("\n")
    return result

def fuzzer(url, wordlist_path, max_threads=15):
    """Multi-threaded web directory fuzzer."""
    if not url.startswith("http"): url = "http://" + url
    result = [Fore.CYAN + f"\n[*] Initiating High-Speed Fuzzing on {url}"]
    result.append(Fore.CYAN + f"[*] Wordlist: {wordlist_path} | Threads: {max_threads}\n")
    
    if not os.path.exists(wordlist_path):
        return [Fore.RED + f"[!] Wordlist not found: {wordlist_path}\n"]

    # Load words into memory safely
    with open(wordlist_path, 'r') as f:
        words = [line.strip() for line in f if line.strip()]

    found_urls = []

    def check_url(word):
        target = f"{url}/{word}"
        try:
            # Custom User-Agent to bypass basic Web Application Firewalls (WAF)
            headers = {'User-Agent': 'MojaRecon/5.0 (Senior Fuzzer)'}
            # allow_redirects=False lets us see 301/302 redirects without following them automatically
            resp = requests.get(target, headers=headers, timeout=5, allow_redirects=False)
            
            if resp.status_code in [200, 204, 301, 302, 307, 401, 403]:
                return (resp.status_code, target)
        except requests.exceptions.RequestException:
            pass # Silently drop connection timeouts to keep terminal clean
        return None

    # The Senior Architecture: ThreadPoolExecutor
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_threads) as executor:
        # Map our check_url function to every word in the wordlist concurrently
        future_to_word = {executor.submit(check_url, word): word for word in words}
        for future in concurrent.futures.as_completed(future_to_word):
            res = future.result()
            if res:
                status, valid_url = res
                if status == 200:
                    found_urls.append(Fore.RED + Style.BRIGHT + f"[+] {status} - {valid_url}")
                elif status in [301, 302]:
                    found_urls.append(Fore.YELLOW + f"[~] {status} - {valid_url} (Redirect)")
                else:
                    found_urls.append(Fore.CYAN + f"[-] {status} - {valid_url} (Protected/Forbidden)")

    if found_urls:
        # Sort results logically before returning
        result.extend(sorted(found_urls))
    else:
        result.append(Fore.CYAN + "[*] Fuzzing complete. No hidden directories found.")
        
    result.append("\n")
    return result

