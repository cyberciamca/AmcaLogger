# AmcaLogger

Termux ve Python icin basit, renkli bir pasif IP / GeoIP sorgulama araci. Baglanti uzerinden IP yakalama veya izinsiz takip icermez; yalnizca acik ag verilerini (`ipwho.is` uzerinden ulke, bolge, sehir, koordinat, saat dilimi, ISP, ASN, ORG) goruntuler ve yerel `log.txt` dosyasina kaydeder.

## Ozellikler
- Renkli **Amca / LOGGER** ASCII banner
- `1` - IP Sorgula
- `2` - Kendi IP Sorgula
- `3` - Cikis
- Yerel `log.txt` kaydi (Git'e eklenmez)

## Kurulum ve Calistirma
pkg update -y && pkg install -y python git
git clone https://github.com/cyberciamca/AmcaLogger.git
cd AmcaLogger
python3 AmcaLogger.py

## Yasal Not
Bu arac yalnizca egitim ve yetkili/pasif OSINT incelemeleri icindir. Izinsiz tarama veya takip amaciyla kullanilmamalidir.
