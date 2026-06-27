import requests
from colorama import Fore, Style

def s3_sniffer(target):
    target = target.lower().strip()
    result = [Fore.CYAN + f"\n[*] Hunting for exposed S3 Buckets for: {target}"]
    
    # Common suffixes that sysadmins use for storage
    suffixes = [
        '', 'dev', 'prod', 'staging', 'backups', 'data', 'internal', 
        'test', 'public', 'private', 'logs', 'archive', 'sql', 'files', 'storage'
    ]
    
    found_any = False
    for suffix in suffixes:
        # Generate the bucket name (e.g., target-dev)
        bucket_name = f"{target}-{suffix}" if suffix else target
        url = f"https://{bucket_name}.s3.amazonaws.com"
        
        try:
            # We use a HEAD request to check existence without downloading data
            r = requests.head(url, timeout=3)
            
            if r.status_code == 200:
                result.append(Fore.RED + Style.BRIGHT + f"[!] OPEN BUCKET FOUND: {url} (Public Access)")
                found_any = True
            elif r.status_code == 403:
                result.append(Fore.YELLOW + f"[-] PRIVATE BUCKET: {url} (Access Denied)")
                found_any = True
        except requests.exceptions.RequestException:
            pass
            
    if not found_any:
        result.append(Fore.CYAN + "[*] No common S3 permutations discovered for this keyword.")
    
    result.append("\n")
    return result

