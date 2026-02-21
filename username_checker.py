import requests
import time
import random
import csv
from fake_useragent import UserAgent

def check_username_to_csv(username):
    ua = UserAgent()
    session = requests.Session()
    
    # Konfigurasi platform
    platforms = {
        "Instagram": {"url": f"https://www.instagram.com/{username}/", "error_msg": "sorry, this page isn't available"},
        "GitHub": {"url": f"https://github.com/{username}", "error_msg": "404"},
        "Reddit": {"url": f"https://www.reddit.com/user/{username}", "error_msg": "not found"},
        "Twitter/X": {"url": f"https://twitter.com/{username}", "error_msg": "this account doesn't exist"},
         "Tiktok": {"url": f"https://www.tiktok.com/@{username}", "error_msg": "not found"},
    }

    results = []
    print(f"--- Mencari: {username} ---")

    for platform, info in platforms.items():
        try:
            headers = {'User-Agent': ua.random}
            # Menambahkan jeda agar tidak terkena blokir (Error 999)
            time.sleep(random.uniform(3, 6))
            
            response = session.get(info["url"], headers=headers, timeout=10)
            
            # Logika validasi
            status = "TIDAK DITEMUKAN"
            if response.status_code == 200 and info["error_msg"].lower() not in response.text.lower():
                status = "DITEMUKAN"
            
            print(f"[{status[0]}] {platform}")
            results.append([platform, username, status, info["url"]])

        except Exception:
            results.append([platform, username, "ERROR KONEKSI", info["url"]])

    # Menulis ke file CSV
    filename = "hasil_osint.csv"
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Header CSV
        writer.writerow(["Platform", "Username", "Status", "URL"])
        # Data Hasil
        writer.writerows(results)

    print(f"\n[!] Selesai! Hasil telah disimpan ke: {filename}")

if __name__ == "__main__":
    target = input("Masukkan username yang ingin di-export ke CSV: ")
    check_username_to_csv(target)