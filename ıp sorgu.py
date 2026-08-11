import requests
import time
import os
import sys


class Renk:
    BASARILI = '\033[1;32m'
    UYARI    = '\033[1;33m'
    HATA     = '\033[1;31m'
    NORMAL   = '\033[1;37m'
    BITIR    = '\033[0m'


def temizle():
    os.system('cls' if os.name == 'nt' else 'clear')


def fox_ip_lk():
    temizle()
    print(f"""{Renk.BASARILI}
     ______   ____   __  __  _   _   _____
    |  ____| / __ \\  \\ \\/ / | \\ | | |  __ \\
    | |__   | |  | |  \\  /  |  \\| | | |__) |
    |  __|  | |  | |  >  <  | . ` | |  ___/
    | |     | |__| | / /\\ \\ | |\\  | | |
    |_|      \\____/ /_/  \\_\\|_| \\_| |_|

    {Renk.UYARI}    IP Adresi Sorgulama Aracı{Renk.BITIR}
    """)


def ip_sorgula(ip):
    try:
        url = f"http://ip-api.com/json/{ip}?fields=status,message,query,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,mobile,proxy,hosting"
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()

        if data.get('status') != 'success':
            return f"{Renk.HATA}Hata: {data.get('message', 'Bilinmeyen sorun')}{Renk.BITIR}"

        cikti = [
            f"{Renk.BASARILI}IP                  : {Renk.NORMAL}{data.get('query', '—')}",
            f"{Renk.BASARILI}Ülke                : {Renk.NORMAL}{data.get('country', '—')} ({data.get('countryCode', '—')})",
            f"{Renk.BASARILI}Şehir               : {Renk.NORMAL}{data.get('city', '—')}",
            f"{Renk.BASARILI}Bölge               : {Renk.NORMAL}{data.get('regionName', '—')}",
            f"{Renk.BASARILI}Posta Kodu          : {Renk.NORMAL}{data.get('zip', '—')}",
            f"{Renk.BASARILI}Koordinat           : {Renk.NORMAL}{data.get('lat')}, {data.get('lon')}",
            f"{Renk.BASARILI}Harita              : {Renk.NORMAL}https://www.google.com/maps/?q={data.get('lat')},{data.get('lon')}",
            f"{Renk.BASARILI}Zaman Dilimi        : {Renk.NORMAL}{data.get('timezone', '—')}",
            f"{Renk.BASARILI}ISP / Operatör      : {Renk.NORMAL}{data.get('isp', '—')}",
            f"{Renk.BASARILI}Organizasyon        : {Renk.NORMAL}{data.get('org', '—')}",
            f"{Renk.BASARILI}AS                  : {Renk.NORMAL}{data.get('as', '—')}",
            f"{Renk.BASARILI}Mobil Bağlantı      : {Renk.NORMAL}{'Evet' if data.get('mobile') else 'Hayır'}",
            f"{Renk.BASARILI}Proxy / VPN         : {Renk.NORMAL}{'Evet' if data.get('proxy') else 'Hayır'}",
            f"{Renk.BASARILI}Hosting / DC        : {Renk.NORMAL}{'Evet' if data.get('hosting') else 'Hayır'}"
        ]
        return '\n'.join(cikti)

    except requests.exceptions.Timeout:
        return f"{Renk.HATA}Zaman aşımı - Sunucuya ulaşılamadı.{Renk.BITIR}"
    except requests.exceptions.ConnectionError:
        return f"{Renk.HATA}Bağlantı hatası - İnternet bağlantınızı kontrol edin.{Renk.BITIR}"
    except Exception as e:
        return f"{Renk.HATA}Beklenmeyen hata: {str(e)}{Renk.BITIR}"


def main():
    fox_ip_lk()
    print(f"{Renk.UYARI}Sorgulamak istediğiniz IP adresini girin.{Renk.BITIR}")
    print(f"{Renk.UYARI}Çıkmak için 'q' veya 'exit' yazabilirsiniz.{Renk.BITIR}\n")

    while True:
        ip = input(f"{Renk.NORMAL}➤ IP: {Renk.BITIR}").strip()

        if ip.lower() in ['q', 'quit', 'exit']:
            temizle()
            print(f"{Renk.UYARI}Programdan çıkılıyor. Görüşmek üzere! 👋{Renk.BITIR}")
            sys.exit(0)

        if not ip:
            print(f"{Renk.HATA}Lütfen bir IP adresi girin.{Renk.BITIR}")
            continue

        print(f"\n{Renk.BASARILI}Sorgulanıyor...{Renk.BITIR}")
        time.sleep(0.6)

        sonuc = ip_sorgula(ip)
        print(f"\n{sonuc}\n")
        print(f"{Renk.UYARI}{'═' * 55}{Renk.BITIR}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Renk.HATA}İşlem kesildi. Görüşmek üzere!{Renk.BITIR}")
        sys.exit(0)