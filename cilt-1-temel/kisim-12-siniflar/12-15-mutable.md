---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.15 `mutable`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.15 `mutable`

`const` üye fonksiyonların bile değiştirebileceği bir veri elemanı tanımlamak için
kullanılır.

```cpp
class Myclass {
    mutable int erisim_sayisi{};
    int x;
public:
    int get() const
    {
        ++erisim_sayisi;      // const üye fonksiyonda değiştirilebiliyor
        return x;
    }
};
```

Meşru kullanımı, nesnenin **problem alanındaki değerine dahil olmayan** öğelerdir:
önbellek, erişim sayacı, kilit. Nesnenin o değerini oluşturan bir veri elemanını `mutable`
yapmak ise `const`luğun anlamını boşa çıkarır.
