---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.1 STL'in ikinci sürümü"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 8.1 STL'in ikinci sürümü

Cilt I Kısım 23.7'de algoritmaların iteratör çiftiyle çağrıldığını görmüştük:

```cpp
std::sort(v.begin(), v.end());
```

Bu yazımın üç sorunu vardır.

**Tekrar.** Neredeyse her çağrıda `v.begin(), v.end()` yazılır. Kabın tamamı üzerinde
çalışmak istisna değil, kuraldır.

**Güvenlik.** İki ayrı kaptan iteratör geçirmek sentaks hatası değildir; tanımsız
davranıştır.

```cpp
std::sort(v1.begin(), v2.end());     // derlenir; tanımsız davranış
```

**Birleştirilememe.** Eski algoritmaların çoğu sonucu bir aralık olarak döndürmez; bu
yüzden bir çağrının sonucu çoğunlukla tek başına ötekinin girdisi olamaz. Kaynak
değiştirilmeden, bir algoritmanın ürettiği elemanlar ötekine girdi olacaksa çoğu zaman ara
kap gerekir; bu da genellikle kopyalama ve bellek ayırma demektir.

C++20'nin **ranges** kütüphanesi üçünü de ele alır. Standart kütüphanenin eski
algoritmaları yerinde durur; çoğunun ranges sürümü `std::ranges` isim alanında bulunur.
`<numeric>` başlığındaki sayısal algoritmaların ise çoğunun ranges sürümü yoktur;
`std::accumulate` (Cilt I Kısım 23.23) ve `std::reduce` bunlardandır.

```cpp
#include <ranges>
#include <algorithm>

std::ranges::sort(v);        // kabın kendisi yeterli
```

Güvenlik kazancı, aralığın kendisi geçirildiğinde vardır:
`std::ranges::sort(v1.begin(), v2.end())` yine derlenir ve tanımsız davranıştır.

> **Standart Notu — C++23**
> **C++23 öncesi:** `<numeric>` başlığındaki algoritmaların ranges sürümü yoktur;
> `std::ranges::fold_left` de yoktur.
> **C++23 ile:** `<numeric>` başlığına, `std::iota`'nın (Cilt I Kısım 23.23) ranges
> sürümü olan `std::ranges::iota` eklendi; bu başlıkta ranges sürümü olan tek algoritma
> budur. Bir aralığı `std::accumulate`'e benzer biçimde, ilk değerden başlayıp verilen
> çağrılabilirle soldan sağa tek bir değere indirgeyen `std::ranges::fold_left` ise
> `<algorithm>` başlığına eklendi.
