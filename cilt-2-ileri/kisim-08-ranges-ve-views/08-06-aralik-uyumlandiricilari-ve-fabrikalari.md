---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.6 Aralık uyumlandırıcıları ve fabrikaları"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 8.6 Aralık uyumlandırıcıları ve fabrikaları

**Aralık uyumlandırıcısı** *(range adaptor)*, bir aralık alıp yeni bir görünüm üreten
fonksiyon nesnesidir. **Aralık fabrikası** *(range factory)* ise girdi olarak aralık
almadan görünüm üretir.

Sık kullanılan uyumlandırıcılar:

| Uyumlandırıcı | Ne yapar |
|---|---|
| `std::views::filter` | Yüklemi sağlayan elemanları geçirir |
| `std::views::transform` | Her elemana fonksiyon uygular |
| `std::views::take` | İlk `n` elemanı alır |
| `std::views::take_while` | Yüklem bozulana kadar alır |
| `std::views::drop` | İlk `n` elemanı atlar |
| `std::views::drop_while` | Yüklem bozulana kadar atlar |
| `std::views::reverse` | Ters sırayla dolaşır |
| `std::views::join` | İç içe aralıkları düzleştirir |
| `std::views::split` | Ayırıcıya göre böler |
| `std::views::keys` / `std::views::values` | Çiftlerin ilk veya ikinci öğesi |
| `std::views::elements<N>` | Demetlerin `N` numaralı öğesi; numara 0'dan başlar |

Fabrikalar:

| Fabrika | Ne üretir |
|---|---|
| `std::views::iota` | Artan sayı dizisi; ikinci argüman verilmezse sonsuz |
| `std::views::empty` | Boş aralık |
| `std::views::single` | Tek elemanlı aralık |
| `std::views::istream` | Akımdan okunan aralık |

C++23 yeni uyumlandırıcılar ve bir fabrika daha ekledi; başlıcaları:

| Uyumlandırıcı / fabrika | Ne yapar |
|----------------------------|-----------------------------------------------------------|
| `std::views::stride` | İlk elemandan başlar, `n`'er eleman ilerleyerek dolaşır |
| `std::views::chunk` | `n` elemanlı parçalara böler; son parça kısa kalabilir |
| `std::views::slide` | Birer eleman kayan, `n` elemanlı pencereler verir |
| `std::views::adjacent<N>` | Aynı pencereleri `N` öğeli demetler olarak verir |
| `std::views::pairwise` | `std::views::adjacent<2>` ile aynıdır |
| `std::views::chunk_by` | Komşu iki eleman yüklemi sağlamadığında yeni parça başlatır |
| `std::views::join_with` | İç içe aralıkları araya ayırıcı koyarak düzleştirir |
| `std::views::zip` | Argüman olarak verilen aralıkların (`std::views::zip(a, b)`) karşılıklı elemanlarını demet olarak verir; en kısa aralıkta durur |
| `std::views::enumerate` | Her elemanı (sıra numarası, eleman) demeti olarak verir; numara 0'dan başlar |
| `std::views::repeat` | Fabrika: bir değeri yineler; ikinci argüman verilmezse sonsuz |

`std::views::chunk` ile `std::views::slide`'ın farkı parçaların örtüşmesidir: beş
elemanlı bir aralığı `chunk(3)` iki parçaya böler, `slide(3)` ise üç pencere verir.
Aralık pencereden kısaysa `slide` ve `std::views::adjacent` boş bir görünüm üretir:

```cpp
std::vector<int> v{1, 2, 4, 3, 5};

for (auto pencere : v | std::views::slide(3)) {       // 1 2 4 | 2 4 3 | 4 3 5 |
    for (int x : pencere)
        std::cout << x << ' ';
    std::cout << "| ";
}

for (auto [a, b] : v | std::views::pairwise)          // 1 2 -1 2
    std::cout << b - a << ' ';
```

`std::views::adjacent`, `std::views::pairwise` ve `std::views::zip` demetlerinin
öğeleri, `v` gibi bir kapta elemanların kopyası değil, onlara referanstır;
`auto [a, b]` yazılsa da `a`'ya atama `v`'nin elemanını değiştirir.

`std::views::chunk_by` parça sınırını elemanların kendisinden, komşu ikişer eleman
üzerinde çalıştırdığı yüklemle bulur:

```cpp
std::vector<int> v{1, 2, 4, 3, 5};

for (auto parca : v | std::views::chunk_by(std::ranges::less{})) {   // 1 2 4 | 3 5 |
    for (int x : parca)
        std::cout << x << ' ';
    std::cout << "| ";
}

std::vector<std::string> adlar{"ali", "can", "ece"};
for (char c : adlar | std::views::join_with('-'))     // ali-can-ece
    std::cout << c;

for (char c : std::views::repeat('=', 5))             // =====
    std::cout << c;
```

> **Standart Notu — C++23**
> **C++23 öncesi:** Son tablodaki uyumlandırıcılar ve fabrika yoktur.
> **C++23 ile:** Bunlar standart kütüphaneye eklendi.
> **Neden değişti:** Ranges kütüphanesi C++20'ye bilerek eksik alınmıştı; ayrılabilen
> parçaları sonraki standarda bırakıldı (P2214R2).
