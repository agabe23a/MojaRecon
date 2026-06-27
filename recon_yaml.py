import yaml
import requests
import re
from colorama import Fore, Style

def run_template(template_path, target_url):
    if not target_url.startswith('http'):
        target_url = 'http://' + target_url
    target_url = target_url.rstrip('/')

    try:
        with open(template_path, 'r') as f:
            template = yaml.safe_load(f)
        
        template_id = template.get('id', 'unknown-id')
        info = template.get('info', {})
        severity = info.get('severity', 'info').upper()
        
        result = [Fore.CYAN + f"[*] Executing Template: {template_id} | Severity: {severity}"]
        
        # Process HTTP requests in the template
        for request in template.get('http', []):
            method = request.get('method', 'GET').upper()
            path_suffix = request.get('path', [''])[0] # Templates often use lists for paths
            full_url = f"{target_url}{path_suffix}"
            
            headers = request.get('headers', {})
            # Default UA for OpSec
            if 'User-Agent' not in headers:
                headers['User-Agent'] = 'MojaRecon-Engine/v5.0'

            # Fire the request
            response = requests.request(method, full_url, headers=headers, timeout=10, verify=False)
            
            # Check Matchers (This is the heart of Nuclei)
            matchers = request.get('matchers', [])
            for matcher in matchers:
                m_type = matcher.get('type', 'word')
                condition = matcher.get('condition', 'or')
                words = matcher.get('words', [])
                part = matcher.get('part', 'body')
                
                # Content to check
                content = response.text if part == 'body' else str(response.headers)
                
                # Matching Logic
                found = False
                if condition == 'or':
                    found = any(word in content for word in words)
                else:
                    found = all(word in content for word in words)
                
                if found:
                    result.append(Fore.RED + Style.BRIGHT + f"[!] VULNERABILITY DETECTED: {info.get('name', 'Match Found')}")
                    result.append(Fore.WHITE + f"    -> Target: {full_url}")
                    result.append(Fore.WHITE + f"    -> Signature: {words}")
                    return result # Stop after first major find

        result.append(Fore.GREEN + "[-] Template executed. No matches found.")
        return result

    except Exception as e:
        return [Fore.RED + f"[!] Template Error: {e}"]

