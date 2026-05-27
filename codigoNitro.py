import random
import string
import time
import threading
import requests
import queue
import signal
import sys
import webbrowser
from datetime import datetime

HACKER_PANEL = """
  ___ ___ ___   ___   ___ ___ ___
 | _ \_ _| _ \ |_ _| |_ _| _ \ __|
 |  _/| ||  _/  | |   | ||  _/ _|
 |_|_|___|_|    |_|   |_||_| |___|

[+] GERADOR DE NITRO DISCORD v1.0 [+]
[+] DEV: SecretMaster [+]
"""

running = True
codes_queue = queue.Queue()
lock = threading.Lock()
nitro_links = []
attempts = 0
valid_attempts = 0

def signal_handler(sig, frame):
    global running
    running = False
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

def generate_code():
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(16))

def validate_discord_code(code):
    global attempts, valid_attempts
    attempts += 1
    url = f"https://discord.com/api/v9/entitlements/gift-codes/{code}/validate"
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
    }

    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            valid_attempts += 1
            return True
    except:
        pass
    return False

def worker_thread():
    while running:
        code = generate_code()
        if validate_discord_code(code):
            with lock:
                codes_queue.put(code)
                nitro_links.append(f"https://discord.gift/{code}")
            print(f"VALIDO NITRO ENCONTRADO: {code}")
        time.sleep(0.01)

def display_panel():
    global attempts, valid_attempts
    while running:
        print("\033[H\033[J")
        print(HACKER_PANEL)
        print(f"Status: RODANDO")
        print(f"Codigos Validos: {codes_queue.qsize()}")
        print(f"Gerados: {attempts}")
        print(f"Taxa de Sucesso: {valid_attempts/attempts*100:.2f}%")
        print(f"Hora: {datetime.now().strftime('%H:%M:%S')}")

        if nitro_links:
            print("\nLINKS NITRO RECENTES ")
            for i, link in enumerate(nitro_links[-3:], 1):
                print(f"[{i}] {link}")
        else:
            print("\nNENHUM NITRO VALIDO ENCONTRADO AINDA ")

        time.sleep(1)

if __name__ == "__main__":
    print("INICIANDO GERADOR DE NITRO DISCORD...")

    generator_thread = threading.Thread(target=worker_thread)
    generator_thread.daemon = True
    generator_thread.start()

    display_thread = threading.Thread(target=display_panel)
    display_thread.daemon = True
    display_thread.start()

    while running:
        time.sleep(1)