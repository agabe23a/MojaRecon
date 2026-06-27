import subprocess
import os
from colorama import Fore, Style

# This is the "Burp Intercept" logic. 
# We write it to a temporary file so the proxy engine can load it dynamically.
ADDON_SCRIPT = """
from mitmproxy import http
from colorama import Fore, Style

def request(flow: http.HTTPFlow):
    # 1. The Interception: Log every request
    print(f"{Fore.CYAN}[REQ] {Fore.WHITE}{flow.request.method} {flow.request.pretty_url}")
    
    # 2. The Manipulation (The Burp Bypass)
    # If the request goes to our target, we can inject headers to bypass WAFs
    if "example.com" in flow.request.pretty_host:
        flow.request.headers["X-Forwarded-For"] = "127.0.0.1" # Spoof origin IP
        flow.request.headers["User-Agent"] = "MojaRecon-Ghost-Proxy"
        
def response(flow: http.HTTPFlow):
    # Log the server's response status
    color = Fore.GREEN if flow.response.status_code == 200 else Fore.RED
    print(f"{color}[RES] {flow.response.status_code} {Fore.WHITE}{flow.request.pretty_url}")
"""

def start_proxy(port="8080"):
    result = [Fore.CYAN + f"\n[*] Initializing Interception Proxy on 127.0.0.1:{port}"]
    result.append(Fore.CYAN + "[*] Emulating Burp Suite Core Mechanics (Traffic Manipulation)...")
    
    # Save the interception rules to a local file
    with open("intercept_rules.py", "w") as f:
        f.write(ADDON_SCRIPT)
        
    print("\n".join(result))
    print(Fore.YELLOW + "[!] Proxy is LIVE. Press CTRL+C to stop interception.\n")
    
    try:
        # We launch mitmdump (the CLI engine of mitmproxy) and bind our rules to it
        subprocess.run(["mitmdump", "-p", str(port), "-s", "intercept_rules.py", "--set", "block_global=false"])
    except KeyboardInterrupt:
        print(Fore.GREEN + "\n[*] Proxy shut down securely.")
    except FileNotFoundError:
        print(Fore.RED + "[!] mitmproxy core missing. Run: pkg install mitmproxy")
        
    # Cleanup
    if os.path.exists("intercept_rules.py"):
        os.remove("intercept_rules.py")
        
    return ["\n"]

