---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.18 İçsel türler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.18 İçsel türler

Sınıf bloğu içinde başka bir sınıf, `enum` türü veya tür eş ismi tanımlanabilir. Bunlara
**içsel tür** *(nested type)* ya da tür üyesi (Kısım 12.2) denir.

```cpp
class Liste {
public:
    class Dugum { /* ... */ };      // içsel sınıf
    using boyut_turu = std::size_t;
};

Liste::Dugum d;
```

İçsel türün ismi de erişim kontrolüne tabidir; `private` bölümde tanımlanırsa bu ismi
yalnızca sınıfın kendi üyeleri ve `friend` olarak bildirdikleri kullanabilir. Standart
kütüphane kaplarının `iterator`, `value_type`, `size_type` gibi isimleri bu mekanizmayla
tanımlanmıştır.

İçsel sınıf, içinde tanımlandığı sınıfın bir üyesidir; bu yüzden o sınıfın `private`
öğelerine erişebilir. Tersi doğru değildir: dıştaki sınıfın, içsel sınıfın `private`
öğelerine erişme ayrıcalığı yoktur.

```cpp
class Dis {
    int x{};

    class Ic {
        int gizli{};
        void f(Dis& d) { d.x = 1; }     // geçerli
    };

    void g(Ic& i) { i.gizli = 1; }      // sentaks hatası
};
```

Bu yalnızca bir erişim hakkıdır. `Ic` nesnesi kendiliğinden bir `Dis` nesnesinin içinde
yer almaz ve ona bağlı değildir; `f`'nin hangi `Dis` nesnesine erişeceği bu yüzden
parametreyle verilir.
