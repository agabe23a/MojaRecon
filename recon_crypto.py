import hashlib
import os
from colorama import Fore, Style

def crack_hash(target_hash, wordlist_path):
    target_hash = target_hash.strip().lower()
    hash_len = len(target_hash)
    
    # Auto-detect the algorithm based on the hash length
    if hash_len == 32:
        algo = 'md5'
    elif hash_len == 40:
        algo = 'sha1'
    elif hash_len == 64:
        algo = 'sha256'
    else:
        return [Fore.RED + f"[-] Unsupported hash length ({hash_len}). Only MD5, SHA1, and SHA256 are supported.\n"]

    result = [Fore.CYAN + f"\n[*] Initiating Local Hash Cracking Engine..."]
    result.append(Fore.CYAN + f"[*] Target Hash: {target_hash}")
    result.append(Fore.CYAN + f"[*] Detected Algorithm: {algo.upper()}")
    result.append(Fore.CYAN + f"[*] Loading Wordlist: {wordlist_path}\n")

    if not os.path.exists(wordlist_path):
        return [Fore.RED + f"[!] Wordlist not found: {wordlist_path}\n"]

    try:
        # errors='ignore' ensures weird characters in massive wordlists don't crash the loop
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                word = line.strip()
                if not word: continue
                
                # Hash the current word from the list
                h = hashlib.new(algo)
                h.update(word.encode('utf-8'))
                hashed_word = h.hexdigest()

                # Check for a collision
                if hashed_word == target_hash:
                    result.append(Fore.RED + Style.BRIGHT + f"[+] CRACKED! Collision confirmed.")
                    result.append(Fore.GREEN + Style.BRIGHT + f"[+] Plaintext Password: {word}\n")
                    return result
                    
        result.append(Fore.YELLOW + "[-] Wordlist exhausted. Hash not cracked.\n")
    except Exception as e:
        result.append(Fore.RED + f"[!] Core error during cracking: {e}\n")

    return result
