import sys
import time
import threading
from colorama import Fore, Style

class HackerLoader:
    def __init__(self, message="Executing"):
        self.message = message
        self.is_running = False
        self.thread = None

    def spin(self):
        # Professional high-speed Braille spinner
        chars = ['⣾', '⣽', '⣻', '⢿', '⡿', '⣟', '⣯', '⣷']
        i = 0
        while self.is_running:
            sys.stdout.write(f"\r{Fore.RED}{chars[i]} {Fore.CYAN}{self.message}... {Style.RESET_ALL}")
            sys.stdout.flush()
            time.sleep(0.08)
            i = (i + 1) % len(chars)

    def start(self):
        self.is_running = True
        self.thread = threading.Thread(target=self.spin)
        self.thread.start()

    def stop(self):
        self.is_running = False
        if self.thread:
            self.thread.join()
        # Clear the line completely when finished
        sys.stdout.write("\r" + " " * (len(self.message) + 15) + "\r")
        sys.stdout.flush()

