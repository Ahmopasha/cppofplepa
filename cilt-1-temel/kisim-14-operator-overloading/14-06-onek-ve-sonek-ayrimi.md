---
cilt: "I — Temel"
kisim: "14 — Operator Overloading"
baslik: "14.6 Ön ek ve son ek ayrımı"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 14.6 Ön ek ve son ek ayrımı

`++` ve `--` operatörlerinin iki biçimi vardır ve imzaları ayırt edilmelidir. **Son ek**
*(postfix)* biçimi, hiçbir işe yaramayan bir `int` parametre alır; bu parametre yalnızca
ayırt etme amaçlıdır.

```cpp
class Sayac {
public:
    Sayac& operator++();        // ön ek:  ++x
    Sayac  operator++(int);     // son ek: x++
};
```

Geri dönüş türleri de geleneksel olarak farklıdır ve yerleşik operatörleri, dolayısıyla
Kısım 2.4'teki değer kategorilerini taklit eder: ön ek biçimi L-Value üretir, bu yüzden
referans döndürür; son ek biçimi PR-Value üretir, bu yüzden değer döndürür. Standart geri
dönüş türünü belirlemez; bu bir gelenektir.

Bu geleneğe uyan son ek biçimi eski değerin bir kopyasını döndürür; kopyalanması pahalı
türlerde bu daha pahalıdır. Dönüş değerini kullanmıyorsanız ön ek biçimini tercih edin.
