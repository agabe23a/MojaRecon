import requests
from colorama import Fore, Style

def search_cve(keyword):
    result = [Fore.CYAN + f"\n[*] Querying NIST National Vulnerability Database for: {keyword}"]
    
    # We use the official US Government NIST API
    url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch={keyword}&resultsPerPage=5"
    
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            vulns = data.get('vulnerabilities', [])
            
            if not vulns:
                result.append(Fore.YELLOW + f"[-] No known CVEs found for '{keyword}'.")
            else:
                result.append(Fore.RED + Style.BRIGHT + f"[!] CRITICAL EXPLOITS FOUND FOR '{keyword}':\n")
                for item in vulns:
                    cve_id = item['cve']['id']
                    desc = item['cve']['descriptions'][0]['value']
                    
                    # Extract Base Score if available
                    metrics = item['cve'].get('metrics', {})
                    score = "Unknown Score"
                    if 'cvssMetricV31' in metrics:
                        score = f"CVSS {metrics['cvssMetricV31'][0]['cvssData']['baseScore']}"
                    
                    result.append(Fore.RED + Style.BRIGHT + f"  >> {cve_id} | {score}")
                    result.append(Fore.WHITE + f"     {desc[:150]}...\n")
        else:
            result.append(Fore.RED + f"[-] API Rate Limited or Error. Status: {r.status_code}")
            
    except Exception as e:
        result.append(Fore.RED + f"[!] Connection failed: {e}")
        
    return result

