import time
import sys
import random
import os
from colorama import Fore, Style

def matrix_effect(duration=10):
    """Classic scrolling green code effect."""
    print(Fore.GREEN + "[*] Accessing the mainframe... Initiating digital rain.")
    time.sleep(1)
    
    chars = "0123456789ABCDEFHIJKLMNOPQRSTUVWXYZ#@$&*^%"
    end_time = time.time() + duration
    
    try:
        while time.time() < end_time:
            # Generate a random line of 'hacker' code
            line = "".join(random.choice(chars) for _ in range(os.get_terminal_size().columns - 1))
            print(Fore.GREEN + Style.BRIGHT + line)
            time.sleep(0.0005)
    except KeyboardInterrupt:
        pass
    return [Fore.CYAN + "\n[*] Matrix sequence terminated.\n"]

def fake_breach():
    """A cinematic, fake hacking sequence."""
    sequences = [
        (Fore.WHITE + "[*] Bypassing firewall...", 0.5),
        (Fore.WHITE + "[*] Injecting payload into SQL buffer...", 0.8),
        (Fore.YELLOW + "[!] Intrusion Detection System triggered!", 0.4),
        (Fore.GREEN + "[+] Packet filtering disabled.", 0.6),
        (Fore.WHITE + "[*] Escalating privileges to ROOT...", 1.2),
        (Fore.RED + Style.BRIGHT + "[!!!] ACCESS GRANTED [!!!]", 0.1),
        (Fore.GREEN + "[+] Dumping database: 'users_private_keys'...", 0.5),
    ]
    
    for text, delay in sequences:
        print(text)
        time.sleep(delay)
    
    # Fake progress bar
    for i in range(101):
        sys.stdout.write(f"\r{Fore.CYAN}Downloading Intel: [{'#' * (i // 5)}{' ' * (20 - (i // 5))}] {i}%")
        sys.stdout.flush()
        time.sleep(0.03)
    
    print(Fore.GREEN + "\n\n[+] Operation Successful. All logs wiped.")
    return ["\n"]

def purge():
    """Dramatic screen clear."""
    print(Fore.RED + Style.BRIGHT + "[!!!] INITIATING SYSTEM PURGE [!!!]")
    time.sleep(1)
    os.system('clear')
    return [Fore.CYAN + "[*] Evidence destroyed. You were never here.\n"]

