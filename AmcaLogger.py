mkdir -p ~/AmcaLogger && cd ~/AmcaLogger && cat << 'PYEOF' > write_app.py
from pathlib import Path

code = '''import json
import os
import sys
import urllib.request
from datetime import datetime

RESET = "\\033[0m"
CYAN = "\\033[96m"
GREEN = "\\033[92m"
YELLOW = "\\033[93m"
RED = "\\033[91m"
MAGENTA = "\\033[95m"
BOLD = "\\033[1m"

AMCA_BANNER = [
    "    ___                   ",
    "   /   |  ____ ___  _____ ____ _",
    "  / /| | / __ `__ \\\\/ ___/ / __ `/",
    " / ___ |/ / / / / / /__/ / /_/ / ",
    "/_/  |_/_/ /_/ /_/\\\\___/  \\\\__,_/  ",
]

LOGGER_BANNER = [
    "    __    ____  __________  __________  ____ ",
    "   / /   / __ \\\\/ ____/ ____/ ____/ __ \\\\/ __ \\\\",
    "  / /   / / / / / __/ / __/ __/ / /_/ / /_/ /",
    " / /___/ /_/ / /_/ / /_/ / /___/ _, _/ _, _/ ",
    "/_____/\\\\____/\\\\____/\\\\____/_____/_/ |_/_/ |_|  ",
]

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")


def fetch_ip_info(ip=""):
    target = ip.strip()
    url = "https://ipwho.is/" if not target else f"https://ipwho.is/{target}"
    req = urllib.request.Request(url, headers={"User-Agent": "AmcaLogger/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_log(data):
    conn = data.get("connection", {})
    line = (
        f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
        f"IP={data.get('ip')} | "
        f"Ulke={data.get('country')} | "
        f"Sehir={data.get('city')} | "
        f"ISP={conn.get('isp')} | "
        f"ASN={conn.get('asn')}\\n"
    )
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)


def print_result(data):
    if not data.get("success"):
        print(f"{RED}Gecersiz IP veya yanit alinamadi.{RESET}")
        return

    conn = data.get("connection", {})
    tz = data.get("timezone", {})
    print(f"\\n{GREEN}{BOLD}--- Acik Ag Bilgileri (Pasif OSINT) ---{RESET}")
    print(f"{CYAN}IP        :{RESET} {data.get('ip')}")
    print(f"{CYAN}Tip       :{RESET} {data.get('type')}")
    print(f"{CYAN}Ulke      :{RESET} {data.get('country')} ({data.get('country_code')})")
    print(f"{CYAN}Bolge     :{RESET} {data.get('region')}")
    print(f"{CYAN}Sehir     :{RESET} {data.get('city')}")
    print(f"{CYAN}Koordinat :{RESET} {data.get('latitude')}, {data.get('longitude')}")
    print(f"{CYAN}Saat Dil. :{RESET} {tz.get('id')} ({tz.get('utc')})")
    print(f"{CYAN}ISP       :{RESET} {conn.get('isp')}")
    print(f"{CYAN}ASN       :{RESET} {conn.get('asn')}")
    print(f"{CYAN}Org       :{RESET} {conn.get('org')}")
    save_log(data)


def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def main():
    while True:
        clear_screen()
        for line in AMCA_BANNER:
            print(f"{CYAN}{BOLD}{line}{RESET}")
        for line in LOGGER_BANNER:
            print(f"{MAGENTA}{BOLD}{line}{RESET}")
        print(f"\\n{YELLOW}1{RESET} - IP Sorgula")
        print(f"{YELLOW}2{RESET} - Kendi IP Sorgula")
        print(f"{YELLOW}3{RESET} - Cikis")
        choice = input(f"\\n{BOLD}Secim (1/2/3): {RESET}").strip()

        if choice == "1":
            ip = input("Sorgulanacak IP adresi: ").strip()
            try:
                print_result(fetch_ip_info(ip))
            except Exception as exc:
                print(f"{RED}Hata: {exc}{RESET}")
            input(f"\\n{CYAN}Devam etmek icin Enter'a bas...{RESET}")
        elif choice == "2":
            try:
                print_result(fetch_ip_info(""))
            except Exception as exc:
                print(f"{RED}Hata: {exc}{RESET}")
            input(f"\\n{CYAN}Devam etmek icin Enter'a bas...{RESET}")
        elif choice == "3":
            print(f"{GREEN}Cikis yapiliyor...{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}Gecersiz secim.{RESET}")
            input(f"\\n{CYAN}Devam etmek icin Enter'a bas...{RESET}")


if __name__ == "__main__":
    main()
'''

Path("AmcaLogger.py").write_text(code, encoding="utf-8")
PYEOF
python3 write_app.py && rm write_app.py && python3 -m py_compile AmcaLogger.py && python3 AmcaLogger.py
