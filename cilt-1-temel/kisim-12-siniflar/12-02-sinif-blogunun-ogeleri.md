---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.2 Sınıf bloğunun öğeleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.2 Sınıf bloğunun öğeleri

Bir sınıf bloğunun başlıca üç tür öğesi vardır:

**Veri elemanları** *(data members)* — sınıf bloğunda bildirilen değişkenler. `static`
olan ve olmayan diye ikiye ayrılır.

**Üye fonksiyonlar** *(member functions)* — sınıf bloğunda bildirilen fonksiyonlar. Yine
`static` olan ve olmayan diye ikiye ayrılır.

**Tür üyeleri** *(type members)* — sınıf bloğu içindeki tür eş isimleri (Kısım 16.1),
başka sınıf bildirimleri, `enum` türleri.

```cpp
class Myclass {
public:
    using deger_turu = int;        // tür üyesi
    static int sayac;              // static veri elemanı
    int x;                         // veri elemanı
    void func();                   // üye fonksiyon
    static void yardimci();        // static üye fonksiyon
};
```
