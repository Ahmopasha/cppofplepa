---
cilt: "I — Temel"
kisim: "2 — Temel Kavramlar"
baslik: "2.4.3 Üçüncü kategori: X-Value"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

### 2.4.3 Üçüncü kategori: X-Value

Bazı durumlarda elimizde bellekte yeri olan ama artık kullanılmayacağını bildiğimiz
bir nesne olur. Böyle bir nesnenin kaynaklarını kopyalamak yerine devralmak isteriz.
`std::move` bunu işaretlemeye yarar:

```cpp
std::string s1(10000, 'A');
std::string s2 = std::move(s1);   // s1'in kaynağı devralınabilir
```

`std::move(s1)` ifadesinin kategorisi **X-Value**'dur. Hem bellekte bir yeri vardır
(`s1` orada duruyor), hem de kaynağı devralınabilir.

Üç kategori arasındaki ilişki şudur: X-Value, R-Value'ların bir alt kategorisidir. Bir
R-Value ya geçici bir şeydir ya da kaynağının devralınabileceği bilinen bir nesnedir; bunu
çoğu zaman `std::move` gibi bir araçla siz bildirirsiniz.

X-Value olmayan R-Value'lara **PR-Value** *(pure R-Value)* denir. Kısım 2.4.2'deki `10`,
`x + 5` ve değer döndüren `foo()` birer PR-Value'dur. Böylece her ifade L-Value, X-Value
ya da PR-Value'dur; R-Value, son ikisinin ortak adıdır.

> L-Value ile X-Value'yu birlikte anan **GL-Value** *(generalized L-Value)* adı da vardır.
> Günlük kod yazarken gerekmez; kategorilerin tam modeli Cilt II, Kısım 1.1'de ele alınıyor.
