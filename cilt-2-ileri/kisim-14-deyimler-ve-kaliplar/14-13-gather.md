---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.13 Gather"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2026-12 (C++23)"
---

## 14.13 *Gather*

*Gather*, bir aralığın belirli bir koşulu sağlayan elemanlarını seçilen bir konumun iki
yanında toplar. Bir listede işaretlenen satırları birlikte sürükleyip başka bir yere
bırakmak böyle bir işlemdir. Standart kütüphanede bu adla bir algoritma yoktur; iki
`std::stable_partition` çağrısıyla (Cilt I, Kısım 23.20) yazılır:

```cpp
template<std::bidirectional_iterator It, typename Yuklem>
std::pair<It, It> gather(It ilk, It son, It konum, Yuklem yuklem)
{
    It bas = std::stable_partition(ilk, konum, std::not_fn(yuklem));
    It bit = std::stable_partition(konum, son, yuklem);
    return {bas, bit};
}
```

`konum`, uçlar dahil `ilk` ile `son` arasında olmalıdır. İlk çağrı, konumun solunda
kalan parçada koşulu **sağlamayanları** öne alır (`std::not_fn`, Cilt I, Kısım 32.4);
böylece sağlayanlar konuma bitişik kalır. İkinci çağrı sağdaki parçada koşulu
sağlayanları öne alır. Dönen iki iteratör toplanan elemanların aralığını verir:

<!-- kod-baglam
template<std::bidirectional_iterator It, typename Yuklem>
std::pair<It, It> gather(It ilk, It son, It konum, Yuklem yuklem);
-->
```cpp
std::vector<int> v{1, 2, 3, 6, 4, 7, 9, 1, 6, 8};
auto cift = [](int x) { return x % 2 == 0; };

auto [bas, bit] = gather(v.begin(), v.end(), v.begin() + 5, cift);
/*
* v: 1 3 2 6 4 6 8 7 9 1
* [bas, bit) aralığı: 2 6 4 6 8
*/
```

`std::stable_partition` kararlı olduğu için hem toplanan elemanlar hem ötekiler kendi
aralarındaki sırayı korur. Sıranın önemi yoksa `std::partition` yeter.
