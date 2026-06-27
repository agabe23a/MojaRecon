import os
import stat
from colorama import Fore, Style

def priv_enum():
    result = [Fore.CYAN + "\n[*] Initiating Local Privilege Enumeration..."]
    
    # 1. User & ID Check
    result.append(Fore.GREEN + "\n[+] Current User Context:")
    try:
        uid = os.getuid()
        user = os.getlogin() if hasattr(os, 'getlogin') else "Termux User"
        result.append(Fore.YELLOW + f"    User: {user} (UID: {uid})")
        if uid == 0:
            result.append(Fore.RED + Style.BRIGHT + "    [!] YOU HAVE ROOT PRIVILEGES!")
        else:
            result.append(Fore.CYAN + "    [-] Standard unprivileged user. Sandbox intact.")
    except Exception as e:
        result.append(Fore.RED + f"    [-] Error getting user data: {e}")

    # 2. Sensitive File Permissions
    result.append(Fore.GREEN + "\n[+] Sensitive File Permissions:")
    # Checking standard Linux paths and Termux specific paths
    files_to_check = ['/etc/passwd', '/etc/shadow', '/data/data/com.termux/files/usr/etc/passwd']
    
    for f in files_to_check:
        if os.path.exists(f):
            if os.access(f, os.R_OK):
                if 'shadow' in f:
                    result.append(Fore.RED + Style.BRIGHT + f"    [!] CRITICAL: {f} IS READABLE!")
                else:
                    result.append(Fore.YELLOW + f"    [~] {f} is readable (Normal for standard users).")
            else:
                result.append(Fore.CYAN + f"    [-] {f} is securely locked (Not readable).")
        else:
            result.append(Fore.CYAN + f"    [-] {f} does not exist on this OS.")

    # 3. SUID Binary Hunt
    result.append(Fore.GREEN + "\n[+] Hunting for SUID Binaries (Fast Scan):")
    try:
        # Get the Termux binary directory or default to standard Linux /bin
        bin_dir = os.environ.get("PREFIX", "/usr") + "/bin"
        suid_found = False
        
        if os.path.exists(bin_dir):
            for item in os.listdir(bin_dir):
                filepath = os.path.join(bin_dir, item)
                if os.path.isfile(filepath):
                    # Check if the SUID bit (0o4000) is set on the executable
                    file_stat = os.stat(filepath)
                    if file_stat.st_mode & stat.S_ISUID:
                        result.append(Fore.RED + Style.BRIGHT + f"    [!] SUID Binary Found: {filepath}")
                        suid_found = True
        
        if not suid_found:
            result.append(Fore.CYAN + "    [-] No dangerous SUID binaries found in bin path.")
    except Exception as e:
         result.append(Fore.RED + f"    [-] Error executing SUID hunt: {e}")

    result.append("\n")
    return result

