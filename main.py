import os
import sys
import time
from datetime import datetime
from pystyle import Colorate, Colors, Center

os.system("")

INPUT_FILE = "tokens.txt"
OUTPUT_FILE = "success.txt"

R = "\033[0m"
CYAN = "\033[38;2;0;255;255m"
MAGENTA = "\033[38;2;180;80;255m"
RED = "\033[38;2;255;70;70m"
GREEN = "\033[38;2;0;255;130m"
GRAY = "\033[38;2;100;100;100m"
WHITE = "\033[38;2;200;200;210m"
DIM = "\033[38;2;80;80;90m"

def print_banner():
    banner = r"""
    __ __ ___    _   ___________ __  ____ __
   / //_//   |  / | / /  _/ ___// / / / //_/
  / ,<  / /| | /  |/ // / \__ \/ /_/ / ,<   
 / /| |/ ___ |/ /|  // / ___/ / __  / /| |  
/_/ |_/_/  |_/_/ |_/___//____/_/ /_/_/ |_|  
                                            
                                Token Extractor | Developer - @zrxay
"""
    print(Colorate.Horizontal(Colors.cyan_to_blue, Center.XCenter(banner)))
    print()

def timestamp():
    return datetime.now().strftime("%H:%M:%S")


def log_inf(msg):
    print(f"{GRAY}{timestamp()} {CYAN}INF{R}  {WHITE}{msg}{R}")


def log_ask(msg):
    print(f"{GRAY}{timestamp()} {MAGENTA}ASK{R}  {WHITE}{msg}{R}")


def log_err(msg):
    print(f"{GRAY}{timestamp()} {RED}DBG{R}  {WHITE}{msg}{R}")


def log_ok(msg):
    print(f"{GRAY}{timestamp()} {GREEN}COP{R}  {WHITE}{msg}{R}")


def extract_token(line):
    line = line.strip()
    if not line:
        return None

    parts = line.split(":")
    if len(parts) >= 3:
        return parts[2]

    return None


def main():
    os.system("cls" if os.name == "nt" else "clear")
    print_banner()

    if not os.path.isfile(INPUT_FILE):
        log_err(f"'{INPUT_FILE}' not found in the current directory.")
        sys.exit(1)

    with open(INPUT_FILE, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    total = len([l for l in lines if l.strip()])
    log_inf(f"Loaded [{total}] lines from [{INPUT_FILE}]")
    time.sleep(0.3)

    tokens = []
    failed = 0

    for line in lines:
        line = line.strip()
        if not line:
            continue

        token = extract_token(line)
        if token:
            log_ok(f"Extracted ---> {token[:40]}{'...' if len(token) > 40 else ''}")
            tokens.append(token)
        else:
            log_err(f"Failed to parse ---> {line[:50]}")
            failed += 1

        time.sleep(0.05)

    print()

    if tokens:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            for token in tokens:
                f.write(token + "\n")

    log_ok(f"Done | Total Extracted: {GREEN}{len(tokens)}{R}  {WHITE}|  Failed: {RED}{failed}{R}")
    print()


if __name__ == "__main__":
    main()
