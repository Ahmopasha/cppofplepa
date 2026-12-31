---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.7 Algoritmalar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.7 Algoritmalar

`<algorithm>` başlığındaki fonksiyonların çoğu, iteratör çiftiyle belirtilen bir
**aralık** *(range)* üzerinde çalışır: ilk iteratör aralığın ilk elemanını, ikincisi son
elemandan sonraki konumu gösterir; iki iteratör eşitse aralık boştur.

```cpp
std::sort(v.begin(), v.end());
std::reverse(v.begin(), v.end());

auto it = std::find(v.begin(), v.end(), 42);
auto n  = std::count(v.begin(), v.end(), 42);

bool hepsi = std::all_of(v.begin(), v.end(), [](int x) { return x > 0; });
```

Çoğu algoritma, karşılaştırma veya koşul için bir **çağrılabilir** *(callable)* nesne
alabilir; bu, lambda ifadelerinin en sık kullanıldığı yerdir (bkz. Kısım 24).

```cpp
std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });
```

Sık kullanılan gruplar: arama (`std::find`, `std::find_if`, `std::search`), sayma
(`std::count`, `std::count_if`), dönüştürme (`std::transform`, `std::copy`,
`std::replace`), sıralama (`std::sort`, `std::stable_sort`, `std::partial_sort`), sıralı
aralıkta arama (`std::binary_search`, `std::lower_bound`, `std::upper_bound`), sayısal
işlemler (`std::accumulate`, `std::iota` — `<numeric>` başlığında). Arayan, sayan, sınayan
ve karşılaştıran algoritmalar Kısım 23.18'de, elemanlara yeni değer yazan algoritmalar
Kısım 23.19'da, elemanları yeniden dizen (ters çeviren, sıralayan, bölümleyen)
algoritmalar Kısım 23.20'de, sıralı aralık algoritmaları Kısım 23.21'de, *heap*
algoritmaları Kısım 23.22'de, sayısal algoritmalar Kısım 23.23'te ayrıntılı anlatılıyor.

**Algoritmalar eleman silmez.** `std::remove`, silinmeyecek elemanları aralığın başına
doğru kaydırır ve yeni mantıksal sonu, yani korunan son elemandan sonraki konumu gösteren
iteratörü döndürür. Kabın boyutu değişmez; mantıksal sondan itibaren elemanların değerine
güvenilmez (gerekçesi: Cilt II, Kısım 2.5). Gerçek silmeyi kabın `erase` fonksiyonu yapar:

```cpp
v.erase(std::remove(v.begin(), v.end(), 42), v.end());
```

Buna **remove-erase** deyimi denir. C++20 bunu tek çağrıya indirdi:

```cpp
std::erase(v, 42);     // C++20
```

Algoritmaların çoğunda `begin()` ve `end()` yazma zorunluluğunu ortadan kaldıran ranges
kütüphanesi: **Cilt II, Kısım 8.**
