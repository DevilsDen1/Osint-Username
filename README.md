# 🔥 OSINT Hunter: "Phoenix Edition"

```text
  _____             _ _     _____             
 |  __ \           (_) |   |  __ \            
 | |  | | _____   ___| |___| |  | | ___ _ __  
 | |  | |/ _ \ \ / / | / __| |  | |/ _ \ '_ \ 
 | |__| |  __/\ V /| | \__ \ |__| |  __/ | | |
 |_____/ \___| \_/ |_|_|___/_____/ \___|_| |_|
                                               
           Build. Break. Fix. | @DevilsDen1
```

**OSINT Hunter**, kullanıcı adlarını 50'den fazla sosyal medya platformunda ve web sitesinde saniyeler içinde tarayan, Python tabanlı profesyonel bir keşif aracıdır.

---

## ⚡ Özellikler

- **Asenkron Güç:** `aiohttp` ve `asyncio` kullanarak aynı anda 50+ siteyi saniyeler içinde tarar.
- **Gelişmiş Tespit:** Sadece HTTP 404 hatalarına bakmaz; sayfa içeriğinde "User not found" gibi metinleri regex ile kontrol ederek yanıltıcı sonuçları (false positives) temizler.
- **Renkli Terminal:** `colorama` entegrasyonu ile sonuçları görsel olarak kategorize eder (Yeşil: Bulundu, Kırmızı: Yok, Sarı: Hata).
- **Otomatik Kayıt:** Tarama bittiğinde tüm başarılı eşleşmeleri otomatik olarak `results_[username].txt` dosyasına kaydeder.
- **Geniş Kapsam:** GitHub, Instagram, Reddit, TikTok, Twitter ve daha onlarca platform desteği.

---

## 🛠️ Kurulum

Öncelikle gerekli kütüphaneleri yükleyin:

```bash
pip install aiohttp colorama
```

---

## 🚀 Kullanım

Script'i çalıştırın ve sorgulamak istediğiniz kullanıcı adını girin:

```bash
python osint_hunter.py
```

Tarama bittiğinde sonuçlar terminalde listelenecek ve otomatik olarak bir metin dosyasına kaydedilecektir.

---

## 📋 Teknik Detaylar

| Bileşen | Detay |
| :--- | :--- |
| **Dil** | Python 3.8+ |
| **Kütüphaneler** | `aiohttp`, `asyncio`, `re`, `colorama` |
| **Sürüm** | Phoenix Edition (22.02.2026) |
| **Geliştirici** | [DevilsDen1](https://github.com/DevilsDen1) |

---

## ⚠️ Uyarı (Disclaimer)

*Bu araç sadece eğitim ve yasal OSINT (Açık Kaynak İstihbaratı) araştırmaları için geliştirilmiştir. Aracın kötüye kullanımından geliştirici sorumlu tutulamaz.*

---

**"Yanıyo like phoenix, Feel like Rodman Dennis."** ⚡
Developed by **DevilsDen1**
