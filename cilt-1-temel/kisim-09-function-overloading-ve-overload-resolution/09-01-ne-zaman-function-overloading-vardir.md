---
cilt: "I — Temel"
kisim: "9 — Function Overloading ve Overload Resolution"
baslik: "9.1 Ne zaman function overloading vardır"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++20)"
---

## 9.1 Ne zaman *function overloading* vardır

**Aynı kapsamda**, aynı isimli, farklı imzalara (Kısım 9.2) sahip birden fazla fonksiyon
bildirilmesine **function overloading** denir; bu fonksiyonların her biri ötekilerin
*overload*'udur.

```cpp
void func(int);
void func(double);
void func(int, int);
```

"Aynı kapsam" koşulu vurgulanmalıdır. Farklı kapsamlardaki aynı isimli fonksiyonlar
birbirinin *overload*'u **değildir**; Kısım 2.3'teki isim arama kuralı gereği dıştaki isim
gölgelenir. Aynı durum kalıtımda da geçerlidir (bkz. Kısım 17.5).
