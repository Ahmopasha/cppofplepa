---
cilt: "I — Temel"
kisim: "9 — Fonksiyon Yüklemesi ve Yükleme Çözümlemesi"
baslik: "9.1 Ne zaman yükleme vardır"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++20)"
---

## 9.1 Ne zaman yükleme vardır

**Aynı kapsamda**, aynı isimli, farklı imzalara (Kısım 9.2) sahip birden fazla fonksiyon
bildirilmesine **fonksiyon yüklemesi** *(function overloading)* denir.

```cpp
void func(int);
void func(double);
void func(int, int);
```

"Aynı kapsam" koşulu vurgulanmalıdır. Farklı kapsamlardaki aynı isimli fonksiyonlar
birbirinin yüklemesi **değildir**; Kısım 2.3'teki isim arama kuralı gereği dıştaki isim
gölgelenir. Aynı durum kalıtımda da geçerlidir (bkz. Kısım 17.5).
