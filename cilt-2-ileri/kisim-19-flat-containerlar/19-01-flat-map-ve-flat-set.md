---
cilt: "II — İleri"
kisim: "19 — Flat Container'lar"
baslik: "19.1 `std::flat_map` ve `std::flat_set`"
kaynak: "derleyen (ders notlarında yok)"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 19.1 `std::flat_map` ve `std::flat_set`

`std::map` bir eleman eklenip silinirken öteki elemanların yerini değiştirmez; gösterici,
referans ve iteratörler geçerli kalır (Cilt I, Kısım 23.6). Bu güvence, her elemanın
genellikle ayrı bir düğümde tutulması demektir. C++23'te gelen ***flat container***'lar bu
güvenceden vazgeçer ve **elemanları ayrı düğümler yerine, anahtara göre sıralı olarak
`std::vector` gibi kaplarda tutar.**

```cpp
#include <flat_map>

std::flat_map<std::string, int> stok{{"vida", 40}, {"somun", 25}, {"pul", 90}};

stok["civi"] = 10;                              // yoksa ekler
stok.at("pul") = 80;                            // yoksa std::out_of_range

if (auto it = stok.find("vida"); it != stok.end())
    std::cout << it->second << '\n';            // 40

for (const auto& [ad, adet] : stok)             // civi, pul, somun, vida
    std::cout << ad << ": " << adet << '\n';
```

Arayüz `std::map`'inkine çok benzer; `[]`, `at`, `find`, `insert`, `try_emplace` aynı işi
yapar. Dört *flat container* vardır: `<flat_map>` başlığında `std::flat_map` ve
`std::flat_multimap`, `<flat_set>` başlığında `std::flat_set` ve `std::flat_multiset`.

Bunlar **kap uyumlandırıcısıdır** (Cilt I, Kısım 23.16): elemanlarını başka kaplarda
tutarlar, ama `std::stack`'ten farklı olarak birleşik kap arayüzü sunarlar.
`std::flat_map` anahtarları bir kapta, değerleri başka bir kapta tutar; böylece arama
yalnızca anahtar kabında dolaşır, değerler araya girip önbellekte yer tutmaz. Kapların
ikisi de varsayılan olarak `std::vector`'dür; şablon argümanıyla başka bir kap, ör.
`std::deque`, seçilebilir. Değer türü `bool` ise varsayılan kap kullanılamaz,
`std::deque<bool>` gibi bir kap seçilir. `keys()` ve `values()` bu kaplara `const`
referans döndürür:

<!-- kod-baglam
#include <flat_map>
extern std::flat_map<std::string, int> stok;
-->
```cpp
const std::vector<std::string>& adlar = stok.keys();
const std::vector<int>& adetler = stok.values();
```

Anahtar ile değer bellekte bir `std::pair` nesnesi olarak durmadığı için iteratörün `*`
operatörü bir `std::pair` nesnesine referans değil, iki referans taşıyan geçici bir
`std::pair` döndürür; bu çift bir vekil nesne gibi davranır (Kısım 1.2.7). Döngüde bunun
bir sonucu vardır:

<!-- kod-baglam
#include <flat_map>
extern std::flat_map<std::string, int> stok;
-->
```cpp
for (auto [ad, adet] : stok)
    adet += 5;                                  // stok'taki değer değişir

for (auto& [ad, adet] : stok) adet += 5;        // sentaks hatası
```

İlk döngüde döndürülen çift ayrı bir nesne olarak tutulur, ama elemanları kaptaki
verilere bağlı referanslardır; `adet` kaptaki değeri gösterir. İkincisinde geçici çifte
`const` olmayan bir L-Value referans bağlanamaz. Çiftin elemanları referans olduğu için
`const auto&` da değerleri korumaz; salt okunur dolaşım için kaba `const` erişim gerekir
(ör. `std::as_const(stok)`).

`std::flat_set` elemanlarını tek bir kapta tutar; `keys()` ve `values()` üye
fonksiyonları yoktur, iteratörü de geçici bir çift döndürmez.

> **Standart Notu — C++23**
> **C++23 öncesi:** Standart kütüphanede böyle bir kap yoktur; aynı iş sıralı tutulan bir
> `std::vector` ve `std::lower_bound` ile elle yapılır.
> **C++23 ile:** `<flat_map>` ve `<flat_set>` başlık dosyaları eklendi.
