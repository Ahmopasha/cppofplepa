---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.3 Aralık tabanlı `for`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.3 Aralık tabanlı `for`

Dolaşmanın kısa yazımıdır; arka planda kabın `begin()` ve `end()` fonksiyonlarını
kullanır. C dizileriyle de çalışır; orada dizinin başını ve sonunu kullanır.

```cpp
for (const auto& eleman : v)
    std::cout << eleman;
```

Üç yazım arasındaki seçim şöyledir:

```cpp
for (auto  x : v)      // kopya alır — küçük türler için uygun
for (auto& x : v)      // değiştirmek için
for (const auto& x : v)  // okumak için, kopyasız
```

> **Değiştirmek istiyorsanız `auto&&` kullanın.** Bazı kapların iteratörleri gerçek bir
> elemana değil, geçici bir **vekil nesneye** *(proxy)* erişir; `std::vector<bool>` bunun
> en bilinen örneğidir. Vekil nesne geçici olduğu için `auto&` ona bağlanamaz ve kod
> derlenmez. `auto&&` her iki durumda da çalışır. Aynı nedenle `const` olmayan bir
> `std::vector<bool>`'da `auto x` elemanın kopyasını değil vekil nesneyi verir: `x`'e
> değer atamak kaptaki biti değiştirir.

```cpp
for (auto&& x : v)     // v'nin türü std::vector<bool> olsa da çalışır
    x = 0;
```

`auto&&`, değiştirilemeyen bir elemanı değiştirilebilir yapmaz: `const` bir kabın ve
`std::set`'in (Kısım 23.13) elemanları `auto&&` ile de değiştirilemez. `auto&&`'ın neden
böyle davrandığı: **Cilt II, Kısım 1.2.**
