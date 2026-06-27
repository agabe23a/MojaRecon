import requests
import re
from colorama import Fore, Style

def extract_secrets(js_text):
    secrets_found = []
    
    # Senior Regex Signatures for high-value targets
    signatures = {
        "AWS Access Key": r"(AKIA[0-9A-Z]{16})",
        "JSON Web Token (JWT)": r"(eyJ[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,})",
        "Google API Key": r"(AIza[0-9A-Za-z-_]{35})",
        "Stripe Standard API": r"(sk_live_[0-9a-zA-Z]{24})",
        "Slack Bot Token": r"(xoxb-[0-9]{10,13}-[0-9]{10,13}-[a-zA-Z0-9]{24})",
        "Generic Bearer Token": r"Bearer\s+([a-zA-Z0-9_\-\.]{20,})"
    }

    for name, pattern in signatures.items():
        matches = re.findall(pattern, js_text)
        for match in set(matches): # use set() to remove duplicates
            secrets_found.append((name, match))
            
    return secrets_found

def crawl_js(url):
    if not url.startswith('http'):
        url = 'http://' + url
        
    result = [Fore.CYAN + f"\n[*] Initiating Deep JS-Crawler on {url}..."]
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    
    try:
        # Step 1: Get the main page to find JS files
        response = requests.get(url, headers=headers, timeout=10)
        
        # Regex to find <script src="...something.js">
        js_files = re.findall(r'<script.*?src=["\'](.*?\.js.*?)["\']', response.text)
        
        if not js_files:
            result.append(Fore.YELLOW + "[-] No external JavaScript files found in the DOM.")
            return result
            
        # Clean up relative URLs
        clean_js_files = []
        for js in js_files:
            if js.startswith('http'): clean_js_files.append(js)
            elif js.startswith('//'): clean_js_files.append('http:' + js)
            elif js.startswith('/'): clean_js_files.append(url.rstrip('/') + js)
            else: clean_js_files.append(url.rstrip('/') + '/' + js)
            
        # Remove duplicates
        clean_js_files = list(set(clean_js_files))
        result.append(Fore.CYAN + f"[*] Found {len(clean_js_files)} JS files. Downloading and analyzing memory blocks...\n")
        
        total_secrets = 0
        
        # Step 2: Download and analyze each JS file
        for js_url in clean_js_files:
            try:
                js_resp = requests.get(js_url, headers=headers, timeout=7)
                secrets = extract_secrets(js_resp.text)
                
                if secrets:
                    result.append(Fore.RED + Style.BRIGHT + f"[!] SECRETS LEAKED IN: {js_url}")
                    for name, match in secrets:
                        # Truncate long tokens like JWTs so they don't break the terminal
                        display_match = match if len(match) < 60 else match[:57] + "..."
                        result.append(Fore.WHITE + f"    -> {Fore.YELLOW}{name}{Fore.WHITE}: {display_match}")
                    total_secrets += len(secrets)
                    result.append("") # Empty line for spacing
            except Exception:
                result.append(Fore.YELLOW + f"[-] Could not read JS file: {js_url}")
                
        if total_secrets == 0:
            result.append(Fore.GREEN + "[+] Source code secure. No recognized API keys or tokens found.")
        else:
            result.append(Fore.RED + Style.BRIGHT + f"\n[!!!] CRAWL COMPLETE: {total_secrets} High-Value Secrets Extracted.")
            
    except Exception as e:
        result.append(Fore.RED + f"[!] Target unreachable: {e}")

    result.append("\n")
    return result

