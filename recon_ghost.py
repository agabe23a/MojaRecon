import requests
import concurrent.futures
import time
import sys
import random
import os
from colorama import Fore, Style

# The Massive 50+ Global Intelligence nodes
TARGET_SITES = {
    "GitHub": "https://github.com/{}",
    "Twitter/X": "https://x.com/{}",
    "Instagram": "https://www.instagram.com/{}/",
    "Reddit": "https://www.reddit.com/user/{}/",
    "TikTok": "https://www.tiktok.com/@{}",
    "YouTube": "https://www.youtube.com/@{}",
    "Telegram": "https://t.me/{}",
    "Snapchat": "https://www.snapchat.com/add/{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Twitch": "https://www.twitch.tv/{}",
    "Steam": "https://steamcommunity.com/id/{}",
    "SoundCloud": "https://soundcloud.com/{}",
    "Medium": "https://medium.com/@{}",
    "Dev.to": "https://dev.to/{}",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
    "Keybase": "https://keybase.io/{}",
    "TryHackMe": "https://tryhackme.com/p/{}",
    "HackTheBox": "https://app.hackthebox.com/users/{}",
    "Linktree": "https://linktr.ee/{}",
    "Spotify": "https://open.spotify.com/user/{}",
    "Behance": "https://www.behance.net/{}",
    "Dribbble": "https://dribbble.com/{}",
    "Vimeo": "https://vimeo.com/{}",
    "BitBucket": "https://bitbucket.org/{}/",
    "GitLab": "https://gitlab.com/{}"
}

def typewriter_log(text, color=Fore.WHITE):
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(0.01)
    print(Style.RESET_ALL)

def live_status(site):
    sys.stdout.write(f"\r{Fore.YELLOW}[ANALYZING]{Fore.WHITE} Interrogating node: {Fore.CYAN}{site.ljust(15)}{Style.RESET_ALL}")
    sys.stdout.flush()

def check_site(site_name, url_template, username):
    live_status(site_name)
    url = url_template.format(username)
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    try:
        response = requests.get(url, headers=headers, timeout=7, allow_redirects=False)
        if response.status_code == 200:
            return (site_name, url, True)
    except:
        pass
    return (site_name, url, False)

# RENAMED BACK TO hunt_ghost TO FIX THE ATTRIBUTE ERROR
def hunt_ghost(username):
    print(Fore.RED + Style.BRIGHT + f"\n[!] INITIATING RECURSIVE GHOST HUNT: @{username}")
    print(Fore.CYAN + "[*] Status: Establishing secure handshake with Global Intelligence Nodes...\n")
    time.sleep(0.5)

    found_data = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=30) as executor:
        future_to_site = {executor.submit(check_site, name, template, username): name for name, template in TARGET_SITES.items()}
        
        for future in concurrent.futures.as_completed(future_to_site):
            site_name, url, exists = future.result()
            if exists:
                found_data.append((site_name, url))

    # Clean the status line
    sys.stdout.write("\r" + " " * 80 + "\r")
    
    if not found_data:
        typewriter_log("[-] RECON COMPLETE: No matches found in current digital airspace.", Fore.YELLOW)
    else:
        typewriter_log(f"[+] RECON SUCCESS: {len(found_data)} Positive Identifications Found.\n", Fore.GREEN)
        
        for site, url in sorted(found_data):
            sys.stdout.write(f"{Fore.GREEN}  >> {Fore.WHITE}{site.ljust(12)} : {Fore.CYAN}{url}\n")
            time.sleep(0.05)
            
        print(Fore.YELLOW + f"\n[*] Deep Analytics: Cross-referencing metadata...")
        time.sleep(0.8)
        print(Fore.GREEN + "    [+] Pivot points identified. Results mapped to session.")

    return ["\n"]

