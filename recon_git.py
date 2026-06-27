import requests
from colorama import Fore, Style

def rip_git(url):
    if not url.startswith('http'):
        url = 'http://' + url
    url = url.rstrip('/')
    
    result = [Fore.CYAN + f"\n[*] Probing {url} for exposed .git repositories..."]
    
    # The holy grail files of a Git repository
    git_urls = [
        f"{url}/.git/config",
        f"{url}/.git/HEAD",
        f"{url}/.git/logs/HEAD"
    ]
    
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    found = False
    
    for g_url in git_urls:
        try:
            r = requests.get(g_url, headers=headers, timeout=6)
            
            # Verify the file exists and contains actual Git syntax
            if r.status_code == 200:
                text = r.text.lower()
                if '[core]' in text or 'ref: refs/' in text or '00000000' in text:
                    result.append(Fore.RED + Style.BRIGHT + f"[!!!] CRITICAL EXPOSURE FOUND: {g_url}")
                    
                    # Dump a snippet of the leaked data to prove it
                    snippet = r.text[:120].replace('\n', ' | ')
                    result.append(Fore.WHITE + f"    [+] Leak Snippet: {snippet}...")
                    found = True
        except requests.exceptions.RequestException as e:
            result.append(Fore.RED + f"[-] Connection error on {g_url}")
            
    if found:
        result.append(Fore.YELLOW + "\n[*] Target is highly vulnerable. You can now clone their entire source code.")
    else:
        result.append(Fore.GREEN + "[-] Directory secure. No exposed .git folders detected.")
        
    result.append("\n")
    return result

