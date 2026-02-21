# 🔍 Simple OSINT Username Checker

![OSINT Logo](https://raw.githubusercontent.com/Pax0r/OSINT-Logo/main/osint_logo.png)

## 📖 Tentang Proyek
Skrip ini adalah alat investigasi **Open Source Intelligence (OSINT)** sederhana yang dirancang untuk melacak keberadaan sebuah *username* di berbagai platform media sosial populer secara otomatis.

## ✨ Fitur Utama
* **Multi-Platform Check**: Mendukung Instagram, GitHub, Reddit, dan Twitter/X.
* **Anti-Detection**: Menggunakan rotasi `User-Agent` acak untuk menghindari blokir (Error 999).
* **Smart Delay**: Jeda waktu otomatis agar aktivitas tidak terdeteksi sebagai bot.
* **Export to CSV**: Hasil investigasi disimpan secara otomatis ke file `hasil_osint.csv`.
* **Deep Validation**: Verifikasi konten halaman untuk menghindari *false positives*.

## 🛠️ Instalasi

Pastikan Anda sudah menginstal **Python 3** di sistem Anda.

1. **Persiapkan Folder**
   Simpan kode Python Anda (misalnya `username_checker.py`) di sebuah folder.

2. **Instal Dependensi**
   Buka terminal/CMD dan jalankan perintah berikut:
   ```bash
   pip install requests fake-useragent

```

## 🚀 Cara Penggunaan

1. Jalankan skrip melalui terminal:
```bash
python username_checker.py

```


2. Masukkan **username** target saat diminta.
3. Tunggu hingga proses pemindaian selesai.
4. Periksa file **`hasil_osint.csv`** yang muncul di folder yang sama untuk melihat laporan lengkap.

## 📊 Contoh Output CSV

| Platform | Username | Status | URL |
| --- | --- | --- | --- |
| Instagram | joni_doe | DITEMUKAN | https://www.google.com/search?q=https://instagram.com/joni_doe |
| GitHub | joni_doe | DITEMUKAN | https://www.google.com/search?q=https://github.com/joni_doe |

## ⚠️ Disklaimer

Alat ini dibuat hanya untuk tujuan **pendidikan** dan **riset keamanan**. Pengembang tidak bertanggung jawab atas penyalahgunaan alat ini untuk aktivitas ilegal atau pelanggaran privasi (*doxing*). Selalu patuhi etika OSINT dan hukum yang berlaku (seperti UU ITE).

---

*Dibuat untuk riset keamanan digital.*

```
