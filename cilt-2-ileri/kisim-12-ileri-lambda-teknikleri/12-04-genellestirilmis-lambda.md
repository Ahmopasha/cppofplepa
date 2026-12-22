---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.4 Genelleştirilmiş lambda"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 12.4 Genelleştirilmiş lambda

C++14, lambda parametresinin türü olarak `auto` yazmayı mümkün kıldı. Böyle bir lambdaya
**genelleştirilmiş lambda** *(generic lambda)* denir.

```cpp
auto topla = [](auto a, auto b) { return a + b; };

topla(1, 2);
topla(1.5, 2.5);
topla(std::string{"a"}, std::string{"b"});
```

Bu, `operator()` fonksiyonunu bir **şablon** hâline getirir; kapanış türü tek, çağrı
operatörü şablondur.

En sık kullanıldığı yer `std::visit` ziyaretçileridir (bkz. Kısım 11.5):

<!-- kod-baglam
std::variant<int, double> v;
-->
```cpp
std::visit([](const auto& d) { std::cout << d; }, v);
```

Mükemmel gönderim yapmak isterseniz `auto&&` ve `std::forward<decltype(x)>(x)`
yazımı kullanılır (bkz. Kısım 1.2.7):

```cpp
auto ilet = [](auto&&... args) { hedef(std::forward<decltype(args)>(args)...); };
```

C++20, şablon parametre listesini açıkça yazmayı da mümkün kıldı:

```cpp
auto f = []<typename T>(const std::vector<T>& v) { return v.size(); };
```

Bu da genelleştirilmiş bir lambdadır. `T`'ye adıyla erişilir ve argümanın bir
`std::vector` olması şart koşulur; `[](const auto& c)` gibi bir `auto` parametrede öğe
türüne ise örneğin `decltype` ile (`typename std::decay_t<decltype(c)>::value_type`)
ulaşılır; `std::vector` şartı kendiliğinden konmaz.
