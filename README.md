# IP-Lookup-Tool

> 🌍 Basit, hızlı ve renkli IP adresi sorgulama aracı.  
> 🌍 A simple, fast, and colorful IP address lookup tool.

---

## 📌 Overview / Genel Bakış

**IP Sorgu**, verilen bir IP adresi hakkında detaylı konum ve ağ bilgilerini gösteren basit bir komut satırı aracıdır.
The tool retrieves detailed IP geolocation and network information using the free **ip-api.com API**.

---

# 🌍 English

## 📖 Description
A lightweight command-line IP lookup tool that provides detailed information about any IP address.
It uses the free **ip-api.com API** to retrieve geolocation and network data.

---

## ✨ Features
- 🌐 Country, city, region and postal code lookup
- 📍 GPS coordinates with Google Maps link
- 🏢 ISP, Organization and AS number information
- 📱 Mobile connection detection
- 🛡️ Proxy / VPN detection
- 🖥️ Hosting / Data Center detection
- 🎨 Colorful terminal interface
- ⚡ No database required
- 🚀 Fast API-based system

---

## ⚙️ Requirements
- Python **3.7+**
- `requests` library

---

## 📦 Installation
Install required packages:

```bash
pip install requests
▶️ Usage
Run the program:
python ip_sorgu.py
Enter the IP address you want to query.
Exit commands:
q
quit
exit

```

📸 Example Output
IP                  : 8.8.8.8
Country             : United States (US)
City                : Mountain View
Region              : California
Coordinates         : 37.4056, -122.0775
Map                 : Google Maps Link
ISP / Operator      : Google LLC
Mobile Connection   : No
Proxy / VPN         : No
Hosting / DC        : Yes
🚦 API Rate Limit

This project uses the free tier of:
🔗 https://ip-api.com

Limits:
⏱️ 45 requests per minute
🚫 Non-commercial use only

For commercial projects:
🔗 https://ip-api.com/pro

---
🇹🇷 Türkçe

📖 Açıklama
IP Sorgu, herhangi bir IP adresinin detaylı konum ve ağ bilgilerini gösteren basit bir komut satırı aracıdır.
Verileri almak için ücretsiz ip-api.com API servisini kullanır.

✨ Özellikler
🌐 Ülke, şehir, bölge ve posta kodu sorgulama
📍 GPS koordinatları ve Google Maps bağlantısı
🏢 ISP, organizasyon ve AS bilgileri
📱 Mobil bağlantı tespiti
🛡️ Proxy / VPN tespiti
🖥️ Hosting / Veri Merkezi kontrolü
🎨 Renkli terminal görünümü
⚡ Veritabanı gerektirmez
🚀 API tabanlı hızlı sistem
⚙️ Gereksinimler
Python 3.7+
requests kütüphanesi

📦 Kurulum
```bash
Gerekli paketleri yükleyin:
pip install requests

▶️ Kullanım
Programı çalıştırın:
python ip_sorgu.py
Sorgulamak istediğiniz IP adresini girin.

Çıkış için:
q
quit
exit
```

📸 Örnek Çıktı
IP                  : 8.8.8.8
Ülke                : United States (US)
Şehir               : Mountain View
Bölge               : California
Koordinat           : 37.4056, -122.0775
Harita              : Google Maps Link
ISP / Operatör      : Google LLC
Mobil Bağlantı      : Hayır
Proxy / VPN         : Hayır
Hosting / DC        : Evet
🚦 API İstek Limiti

Bu proje ücretsiz:
🔗 https://ip-api.com
servisini kullanmaktadır.

Limitler:
⏱️ Dakikada 45 istek
🚫 Ticari olmayan kullanım

Ticari kullanım için:
🔗 https://ip-api.com/pro

📁 Project Structure
IP-Sorgu/
│
├── ip_sorgu.py
├── README.md
├── LICENSE
└── requirements.txt
📄 License

This project is licensed under the MIT License.
See the LICENSE file for details.
⚠️ Disclaimer / Sorumluluk Reddi
This project is created for educational and informational purposes only.
Do not use this tool for illegal activities or privacy violations.
Bu proje yalnızca eğitim ve bilgilendirme amacıyla hazırlanmıştır.
Yasa dışı işlemler veya kişilerin gizliliğini ihlal etmek için kullanmayınız.

🙏 Credits
Data provided by: https://ip-api.com
Developed with ❤️ by FoxTR
