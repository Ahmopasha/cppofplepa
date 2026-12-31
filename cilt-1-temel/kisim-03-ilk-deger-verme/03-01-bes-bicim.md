---
cilt: "I — Temel"
kisim: "3 — İlk Değer Verme"
baslik: "3.1 Beş biçim"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 3.1 Beş biçim

C++'ta bir nesneye ilk değer vermenin beş temel yazımı vardır. Aralarındaki farklar çoğu
zaman önemsiz görünür ama bazı durumlarda davranış değişir.

<!-- kod: satir-satir -->
<!-- kod-baglam
struct Myclass { Myclass(int); };
void ornek()
{
@kod@
}
-->
```cpp
int x;              // default-initialization
int x{};            // value-initialization
Myclass mx(10);     // direct-initialization
Myclass mx = 10;    // copy-initialization
Myclass mx{10};     // direct-list-initialization
```

Eşittir ile küme parantezi birlikte de yazılabilir: `Myclass mx = {10};`. Bu yazıma
**copy-list-initialization** denir. Küme parantezinin kuralları (Kısım 3.7, 3.9) ona da
uygulanır; seçilen **kurucu işlev** *(constructor)* (Kısım 12.8) `explicit` ise sentaks
hatasıdır (Kısım 3.5).
