import whois
import dns.resolver
import requests
from colorama import Fore, Style

def whois_lookup(domain):
    result = [Fore.CYAN + f"\n[*] Fetching WHOIS data for: {domain}"]
    try:
        w = whois.whois(domain)
        # Extracting the most relevant info to avoid terminal clutter
        registrar = w.get('registrar', 'Unknown')
        creation_date = w.get('creation_date', 'Unknown')
        emails = w.get('emails', 'Unknown')
        
        result.append(Fore.GREEN + f"[+] Registrar: {registrar}")
        result.append(Fore.GREEN + f"[+] Creation Date: {creation_date}")
        result.append(Fore.YELLOW + f"[+] Associated Emails: {emails}\n")
    except Exception as e:
        result.append(Fore.RED + f"[-] WHOIS lookup failed: {e}\n")
    return result

def dns_enum(domain):
    result = [Fore.CYAN + f"\n[*] Extracting DNS Records for: {domain}"]
    record_types = ['A', 'MX', 'TXT', 'NS']
    
    for qtype in record_types:
        try:
            answers = dns.resolver.resolve(domain, qtype)
            result.append(Fore.GREEN + f"\n[+] {qtype} Records:")
            for rdata in answers:
                result.append(Fore.YELLOW + f"    -> {rdata.to_text()}")
        except dns.resolver.NoAnswer:
            pass # No record of this type
        except dns.resolver.NXDOMAIN:
            result.append(Fore.RED + f"[-] Domain {domain} does not exist.\n")
            return result
        except Exception:
            pass
    result.append("\n")
    return result

def subdomain_enum(domain):
    result = [Fore.CYAN + f"\n[*] Passively gathering subdomains via Certificate Transparency (crt.sh) for: {domain}"]
    result.append(Fore.CYAN + "[*] This may take a moment depending on the domain size...\n")
    
    try:
        # Querying the crt.sh JSON API
        url = f"https://crt.sh/?q=%.{domain}&output=json"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            subdomains = set() # Use a set to automatically remove duplicates
            
            for entry in data:
                name = entry['name_value']
                # Sometimes crt.sh returns wildcard certs (e.g., *.example.com), we filter those out
                if not name.startswith('*'):
                    subdomains.add(name)
            
            for sub in sorted(subdomains):
                result.append(Fore.GREEN + f"[+] {sub}")
                
            result.append(Fore.CYAN + f"\n[*] Discovered {len(subdomains)} unique subdomains.\n")
        else:
            result.append(Fore.RED + f"[-] API returned status code {response.status_code}\n")
    except Exception as e:
        result.append(Fore.RED + f"[!] Connection to crt.sh failed: {e}\n")
        
    return result
