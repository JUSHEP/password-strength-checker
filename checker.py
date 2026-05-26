import re
from colorama import Fore, Style, init

init(autoreset=True)

BANNER = f"""
{Fore.CYAN}
██████╗  █████╗ ███████╗███████╗
██╔══██╗██╔══██╗██╔════╝██╔════╝
██████╔╝███████║███████╗███████╗
██╔═══╝ ██╔══██║╚════██║╚════██║
██║     ██║  ██║███████║███████║
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝

███████╗████████╗██████╗ ███████╗███╗   ██╗ ██████╗ ████████╗██╗  ██╗
██╔════╝╚══██╔══╝██╔══██╗██╔════╝████╗  ██║██╔════╝ ╚══██╔══╝██║  ██║
███████╗   ██║   ██████╔╝█████╗  ██╔██╗ ██║██║  ███╗   ██║   ███████║
╚════██║   ██║   ██╔══██╗██╔══╝  ██║╚██╗██║██║   ██║   ██║   ██╔══██║
███████║   ██║   ██║  ██║███████╗██║ ╚████║╚██████╔╝   ██║   ██║  ██║
╚══════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝    ╚═╝   ╚═╝  ╚═╝
"""

print(BANNER)

password = input(f"{Fore.YELLOW}Enter a password to analyze: ")

score = 0

if len(password) >= 8:
    score += 1
else:
    print(f"{Fore.RED}[-] Password should be at least 8 characters long.")

if re.search(r"[A-Z]", password):
    score += 1
else:
    print(f"{Fore.RED}[-] Missing uppercase letter.")

if re.search(r"[a-z]", password):
    score += 1
else:
    print(f"{Fore.RED}[-] Missing lowercase letter.")

if re.search(r"\d", password):
    score += 1
else:
    print(f"{Fore.RED}[-] Missing number.")

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1
else:
    print(f"{Fore.RED}[-] Missing special character.")

print("\n" + "-" * 40)

if score == 5:
    print(f"{Fore.GREEN}[+] Strong Password")
elif score >= 3:
    print(f"{Fore.YELLOW}[!] Medium Password")
else:
    print(f"{Fore.RED}[!] Weak Password")

print(f"{Fore.CYAN}Security Score: {score}/5")
print(Style.RESET_ALL)