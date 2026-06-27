import cmd
import os
from colorama import Fore, Style, init

# Import our custom modules
import recon_net
import recon_web
import recon_utils
import recon_osint
import recon_vuln
import recon_local
import recon_crypto
import recon_c2
import recon_report
import recon_blue
import recon_fun
import recon_payload
import recon_waf
import recon_shodan
import recon_cloud
import recon_wifi
import recon_ghost
import recon_holehe
import recon_git
import recon_cve
import recon_ux
import recon_myip
import recon_js
import recon_yaml
import recon_proxy



init(autoreset=True)

class MojaReconShell(cmd.Cmd):
    intro = Fore.GREEN + Style.BRIGHT + r"""
     __  __        _       ____                     
    |  \/  | ___  (_) __ _|  _ \ ___  ___ ___  _ __ 
    | |\/| |/ _ \ | |/ _` | |_) / _ \/ __/ _ \| '_ \ 
    | |  | | (_) || | (_| |  _ <  __/ (_| (_) | | | |
    |_|  |_|\___// / \__,_|_| \_\___|\___\___/|_| |_|
               |__/                                  
        [ MOJARECON v5.0 - MODULAR ARCHITECTURE ]
    """ + Fore.CYAN + "\nType 'help' or '?' to list commands.\n"
    
    prompt = Fore.RED + Style.BRIGHT + "moja" + Fore.WHITE + "@" + Fore.RED + "recon > " + Fore.WHITE

    def __init__(self):
        super().__init__()
        self.last_scan_log = []

    def process_output(self, lines):
        """Prints the module output and logs it cleanly for saving."""
        self.last_scan_log = []
        for line in lines:
            print(line)
            clean_text = line.replace(Fore.GREEN, '').replace(Fore.RED, '').replace(Fore.CYAN, '').replace(Fore.YELLOW, '').replace(Fore.WHITE, '').replace(Style.BRIGHT, '')
            self.last_scan_log.append(clean_text)


    def do_waf(self, arg):
        """Detect if a target is protected by a WAF. Usage: waf example.com"""
        if arg: self.process_output(recon_waf.check_waf(arg))
        else: print(Fore.RED + "[!] Target URL/IP required.")

    def do_s3hunt(self, arg):
        """Hunt for exposed AWS S3 buckets. Usage: s3hunt companyname"""
        if arg: self.process_output(recon_cloud.s3_sniffer(arg))
        else: print(Fore.RED + "[!] Keyword required. Example: s3hunt google")

    def do_wifiscan(self, arg):
        """Scan for nearby WiFi networks and encryption. Usage: wifiscan"""
        self.process_output(recon_wifi.wifi_scan())

    def do_ghost(self, arg):
        """Hunt for a username across social/tech platforms. Usage: ghost <username>"""
        if arg:
            self.process_output(recon_ghost.hunt_ghost(arg.strip()))
        else:
            print(Fore.RED + "[!] Username required. Example: ghost john_doe")

    def do_myip(self, arg):
        """Display local interfaces and public WAN IP. Usage: myip"""
        self.process_output(recon_myip.get_my_ip())

    def do_jsintel(self, arg):
        """Crawl a website's JavaScript for hidden API keys. Usage: jsintel example.com"""
        if not arg:
            print(Fore.RED + "[!] Target URL required. Example: jsintel example.com")
            return
            
        # Start the Hollywood UI
        loader = recon_ux.HackerLoader(f"Downloading and parsing JS environments for {arg}")
        loader.start()
        
        # Run the heavy crawling task
        output = recon_js.crawl_js(arg.strip())
        
        # Stop the UI and print results
        loader.stop()
        self.process_output(output)

    def do_scan(self, arg):
        """Run a YAML vulnerability template. Usage: scan <template.yaml> <target>"""
        parts = arg.split()
        if len(parts) < 2:
            print(Fore.RED + "[!] Usage: scan <path_to_template> <target_url>")
            return
            
        template_path = parts[0]
        target = parts[1]
        
        loader = recon_ux.HackerLoader(f"Running Template Engine on {target}")
        loader.start()
        
        output = recon_yaml.run_template(template_path, target)
        
        loader.stop()
        self.process_output(output)


    def do_proxy(self, arg):
        """Start the Burp-style Interception Proxy. Usage: proxy 8080"""
        port = arg if arg else "8080"
        recon_proxy.start_proxy(port)

    # --- FUN / HACKER VIBE COMMANDS ---
    def do_matrix(self, arg):
        """Enter the Matrix (visual effect). Usage: matrix"""
        recon_fun.matrix_effect()

    def do_breach(self, arg):
        """Simulate a Hollywood-style hack. Usage: breach"""
        recon_fun.fake_breach()

    def do_purge(self, arg):
        """Dramatically clear the screen and logs. Usage: purge"""
        self.process_output(recon_fun.purge())

    def do_payloadgen(self, arg):
        """Generate reverse shell payloads for your IP. Usage: payloadgen 4444"""
        port = arg if arg else "4444"
        self.process_output(recon_payload.generate_payloads(port))



    # --- NETWORK COMMANDS ---
    def do_sweep(self, arg):
        """Ping sweep a network. Usage: sweep 192.168.1.0/24"""
        if arg: self.process_output(recon_net.sweep(arg))
        else: print(Fore.RED + "[!] Subnet required.")

    def do_probe(self, arg):
        """Port scan a target. Usage: probe 192.168.1.1"""
        if arg: self.process_output(recon_net.probe(arg))
        else: print(Fore.RED + "[!] IP required.")

    def do_mac(self, arg):
        """Lookup MAC address vendor. Usage: mac 00:11:22:33:44:55"""
        if arg: self.process_output(recon_net.mac_lookup(arg))
        else: print(Fore.RED + "[!] MAC address required.")

    def do_aggr(self, arg):
        """Aggressive OS & Service scan. Usage: aggr 192.168.1.1"""
        if arg: self.process_output(recon_net.aggr_scan(arg))
        else: print(Fore.RED + "[!] IP required. Example: aggr 192.168.100.1")

    def do_radar(self, arg):
        """Scan physical airspace for Bluetooth devices. Usage: radar"""
        self.process_output(recon_blue.ble_radar())

    def do_gitrip(self, arg):
        """Hunt for exposed .git directories. Usage: gitrip example.com"""
        if not arg:
            print(Fore.RED + "[!] Target URL required.")
            return
        
        # Start the Hollywood UI
        loader = recon_ux.HackerLoader(f"Extracting Git Signatures from {arg}")
        loader.start()
        
        # Run the heavy network task
        output = recon_git.rip_git(arg.strip())
        
        # Stop the UI and print results
        loader.stop()
        self.process_output(output)

    def do_cvesearch(self, arg):
        """Map a software version to known exploits. Usage: cvesearch apache 2.4.49"""
        if not arg:
            print(Fore.RED + "[!] Software name/version required. Example: cvesearch proftpd 1.3.5")
            return
            
        loader = recon_ux.HackerLoader(f"Cross-referencing Exploit Databases for {arg}")
        loader.start()
        
        output = recon_cve.search_cve(arg.strip())
        
        loader.stop()
        self.process_output(output)


    # --- WEB COMMANDS ---
    def do_dirscan(self, arg):
        """Hunt for hidden directories. Usage: dirscan example.com"""
        if arg: self.process_output(recon_web.dirscan(arg))
        else: print(Fore.RED + "[!] Target IP/Domain required.")

    def do_headers(self, arg):
        """Grab HTTP headers. Usage: headers example.com"""
        if arg: self.process_output(recon_web.get_headers(arg))
        else: print(Fore.RED + "[!] Target URL required.")

    def do_robots(self, arg):
        """Fetch robots.txt. Usage: robots example.com"""
        if arg: self.process_output(recon_web.get_robots(arg))
        else: print(Fore.RED + "[!] Target URL required.")

    def do_geoip(self, arg):
        """Locate an IP address globally. Usage: geoip 8.8.8.8"""
        if arg: self.process_output(recon_web.geoip(arg))
        else: print(Fore.RED + "[!] Target IP required.")

    def do_fuzz(self, arg):
        """High-speed threaded directory fuzzer. Usage: fuzz example.com words.txt 20"""
        args = arg.split()
        if len(args) < 2:
            print(Fore.RED + "[!] Usage: fuzz <url> <wordlist_path> [threads]")
            print(Fore.RED + "    Example: fuzz 192.168.100.1 words.txt 15")
            return
            
        url = args[0]
        wordlist = args[1]
        # Default to 15 threads if the user doesn't specify a third argument
        threads = int(args[2]) if len(args) > 2 else 15
        
        self.process_output(recon_web.fuzzer(url, wordlist, threads))


    # --- OSINT COMMANDS ---
    def do_whois(self, arg):
        """Fetch WHOIS registration data. Usage: whois example.com"""
        if arg: self.process_output(recon_osint.whois_lookup(arg))
        else: print(Fore.RED + "[!] Domain required. Example: whois hackerone.com")

    def do_dns(self, arg):
        """Extract DNS records (A, MX, TXT, NS). Usage: dns example.com"""
        if arg: self.process_output(recon_osint.dns_enum(arg))
        else: print(Fore.RED + "[!] Domain required. Example: dns hackerone.com")

    def do_subdoms(self, arg):
        """Passively enumerate subdomains. Usage: subdoms example.com"""
        if arg: self.process_output(recon_osint.subdomain_enum(arg))
        else: print(Fore.RED + "[!] Domain required. Example: subdoms hackerone.com")
    def do_shodan_key(self, arg):
        """Set your Shodan API Key. Usage: shodan_key <your_key>"""
        if arg: self.process_output(recon_shodan.set_key(arg))
        else: print(Fore.RED + "[!] API Key required.")

    def do_shodan(self, arg):
        """Passive Shodan lookup for an IP. Usage: shodan 8.8.8.8"""
        if arg: self.process_output(recon_shodan.host_lookup(arg))
        else: print(Fore.RED + "[!] IP Address required.")

    def do_holehe(self, arg):
        """Deep-check if an email is registered to services. Usage: holehe target@email.com"""
        if "@" in arg:
            self.process_output(recon_holehe.hunt_email(arg.strip()))
        else:
            print(Fore.RED + "[!] Valid email address required. Example: holehe john@gmail.com")



    # --- UTILITY COMMANDS ---
    def do_dig(self, arg):
        """Resolve a domain name. Usage: dig example.com"""
        if arg: self.process_output(recon_utils.dig(arg))
        else: print(Fore.RED + "[!] Domain required.")

    def do_b64enc(self, arg):
        """Base64 Encode text. Usage: b64enc mysecret"""
        if arg: self.process_output(recon_utils.b64enc(arg))
        else: print(Fore.RED + "[!] Text required.")

    def do_b64dec(self, arg):
        """Base64 Decode text. Usage: b64dec bXlzZWNyZXQ="""
        if arg: self.process_output(recon_utils.b64dec(arg))
        else: print(Fore.RED + "[!] Base64 string required.")

    def do_hashid(self, arg):
        """Identify a hash format. Usage: hashid <hash>"""
        if arg: self.process_output(recon_utils.hashid(arg))
        else: print(Fore.RED + "[!] Hash required.")

    def do_crack(self, arg):
        """Offline dictionary attack on a hash. Usage: crack <hash> words.txt"""
        args = arg.split()
        if len(args) < 2:
            print(Fore.RED + "[!] Usage: crack <hash> <wordlist_path>")
            print(Fore.RED + "    Example: crack 21232f297a57a5a743894a0e4a801fc3 words.txt")
            return
        self.process_output(recon_crypto.crack_hash(args[0], args[1]))

    def do_sysinfo(self, arg):
        """Display local system information. Usage: sysinfo"""
        self.process_output(recon_utils.sysinfo())

    # --- LOCAL ENUMERATION ---
    def do_localenum(self, arg):
        """Scan local system for privilege escalation vectors. Usage: localenum"""
        self.process_output(recon_local.priv_enum())

    # --- COMMAND & CONTROL ---
    def do_listen(self, arg):
        """Start a C2 listener to catch reverse shells. Usage: listen 4444"""
        if arg: self.process_output(recon_c2.start_listener(arg))
        else: print(Fore.RED + "[!] Port required. Example: listen 4444")


    # --- CORE COMMANDS ---
    def do_save(self, arg):
        """Export the last command output. Usage: save report.txt"""
        if not arg:
            print(Fore.RED + "[!] Filename required. Example: save report.txt")
            return
        if not self.last_scan_log:
            print(Fore.RED + "[!] No recent data to save.\n")
            return
        with open(arg, 'w') as f:
            for line in self.last_scan_log:
                f.write(line + '\n')
        print(Fore.GREEN + Style.BRIGHT + f"[*] Intel successfully exported to {arg}\n")
    def do_report(self, arg):
        """Export the last command output to an HTML dashboard. Usage: report dash.html"""
        if not arg:
            print(Fore.RED + "[!] Filename required. Example: report dash.html")
            return
        if not self.last_scan_log:
            print(Fore.RED + "[!] No recent data to report.\n")
            return
        self.process_output(recon_report.generate_html(self.last_scan_log, arg))


    def do_clear(self, arg):
        """Clear the terminal screen."""
        os.system('clear')
        print(self.intro)

    def do_exit(self, arg):
        """Shut down MojaRecon."""
        print(Fore.RED + "\n[*] Shutting down MojaRecon. Goodbye.\n")
        return True

    # --- VULNERABILITY COMMANDS ---
    def do_sqli(self, arg):
        """Scan a URL parameter for SQL Injection. Usage: sqli http://site.com/page?id=1"""
        if arg: self.process_output(recon_vuln.sqli_scan(arg))
        else: print(Fore.RED + "[!] URL with parameter required.")

    def do_xss(self, arg):
        """Scan a URL parameter for Reflected XSS. Usage: xss http://site.com/search?q=test"""
        if arg: self.process_output(recon_vuln.xss_scan(arg))
        else: print(Fore.RED + "[!] URL with parameter required.")


if __name__ == '__main__':
    try:
        MojaReconShell().cmdloop()
    except KeyboardInterrupt:
        print(Fore.RED + "\n[*] Process interrupted. Exiting.")
