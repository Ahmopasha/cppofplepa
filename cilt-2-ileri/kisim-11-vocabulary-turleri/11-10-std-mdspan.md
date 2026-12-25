---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.10 `std::mdspan`"
kaynak: "derleyen (ders notlarında yok)"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 11.10 `std::mdspan`

`std::span` bitişik bir diziyi tek boyutlu gösterir (Kısım 11.3). C++23'te gelen
`std::mdspan` (`<mdspan>`) aynı elemanları **çok boyutlu bir dizi gibi** gösterir.
Elemanların sahibi değildir, onları kopyalamaz:

```cpp
#include <mdspan>

std::vector<double> veri(12);
std::mdspan m{veri.data(), 3, 4};      // 3 satır, 4 sütun

m[1, 2] = 7.5;                         // veri[1 * 4 + 2]

m.rank();                              // 2: boyut sayısı
m.extent(0);                           // 3: satır sayısı
m.extent(1);                           // 4: sütun sayısı
m.size();                              // 12
```

Elemana, birden çok parametreli `operator[]` ile erişilir (Kısım 16.8). İndeksler
denetlenmez; sınırların dışına çıkmak tanımsız davranıştır. `std::mdspan` gösterdiği
bellekte kaç eleman olduğunu bilmez; verilen uzunlukların gerektirdiği kadar eleman
bulunmasını sağlamak programcının işidir, sağlanmazsa davranış tanımsızdır.
`std::span`'deki ömür uyarısı burada da geçerlidir: `veri` yok olursa ya da belleği
yeniden ayrılırsa `m` *dangling* hâle gelir.

Boyut sayısı türün parçasıdır. Uzunluğun nerede tutulduğunu ise nasıl yazıldığı
belirler: `std::extents`'e sayı olarak yazılan uzunluk türde tutulur ve derleme
zamanında belli olmalıdır; yerine `std::dynamic_extent` yazılan uzunluk nesnede
tutulur ve çalışma zamanında belli olabilir. `std::dextents`, bütün uzunlukları
dinamik olan `std::extents`'in kısa yazımıdır. İkisinde de ilk şablon argümanı indeks
türüdür; `std::extents`'te onu uzunluklar, `std::dextents`'te ise boyut sayısı izler.
İlk örnekteki `m`'nin türü `std::mdspan<double, std::dextents<std::size_t, 2>>` olarak
çıkarılır; 3 ile 4 nesnede tutulur.

<!-- kod-baglam
#include <mdspan>
extern std::mdspan<double, std::dextents<std::size_t, 2>> m;
-->
```cpp
using Tablo = std::mdspan<const double, std::dextents<std::size_t, 2>>;
using Donus = std::mdspan<double, std::extents<std::size_t, 3, 3>>;

void yazdir(Tablo t)
{
    for (std::size_t i = 0; i < t.extent(0); ++i) {
        for (std::size_t j = 0; j < t.extent(1); ++j)
            std::cout << t[i, j] << ' ';
        std::cout << '\n';
    }
}

yazdir(m);                             // double'dan const double'a örtülü dönüşüm
```

`Tablo` iki boyutludur; `yazdir` her büyüklükte tabloyu alır. `Donus`'ün uzunlukları (3 ve
3) türünde yazılıdır; kurulurken yalnızca gösterici vermek yeterlidir. Sabit ve dinamik
uzunluk aynı `std::extents`'te bulunabilir:
`std::extents<std::size_t, std::dynamic_extent, 3>` türünde ilk uzunluk nesnede,
ikincisi türde tutulur. `std::mdspan` bir aralık değildir, `begin` ve `end` üye
fonksiyonları yoktur; elemanlar indekslerle dolaşılır.

### Yerleşim

İndekslerin hangi elemana karşılık geldiğini, yani **yerleşimi** *(layout)*, üçüncü
şablon parametresi belirler. Varsayılan `std::layout_right`, C dizilerindeki gibi
satırları art arda koyar: son indeks en hızlı değişir. `std::layout_left` sütunları art
arda koyar:

```cpp
std::vector<int> v{1, 2, 3, 4, 5, 6};

using Boyut = std::dextents<std::size_t, 2>;
std::mdspan<int, Boyut> satirlar{v.data(), 2, 3};
std::mdspan<int, Boyut, std::layout_left> sutunlar{v.data(), 2, 3};

satirlar[1, 0];                        // 4: 1 2 3 / 4 5 6
sutunlar[1, 0];                        // 2: 1 3 5 / 2 4 6
```

Aynı bellek, elemanlar kopyalanmadan iki ayrı düzende okunur. Yerleşim türün parçasıdır;
yukarıdaki `yazdir` yalnızca satırları art arda duran tabloları alır. İki düzenle de
çalışacak, örneğin verisini sütun sütun saklayan bir kütüphaneden gelen matrisi de alacak
bir fonksiyon yerleşimi de eleman türünü de şablon parametresi yapar. Şablon argüman
çıkarımı örtülü dönüşüm uygulamaz; eleman türü `const double` olarak sabit bırakılırsa
`double` elemanlı bir görünüm doğrudan geçirilemez. Üçüncü hazır yerleşim
`std::layout_stride`, her boyutta indeks bir artınca kaç eleman ilerleneceğini nesnede
tutar; büyük bir matrisin bir parçasını göstermek için kullanılır.

> **Standart Notu — C++23**
> **C++23 öncesi:** Standart kütüphanede çok boyutlu görünüm yoktur; indeks
> `i * sutun + j` gibi elle hesaplanır ya da bunu yapan bir sınıf yazılır.
> **C++23 ile:** `<mdspan>` başlık dosyası ve `std::mdspan` eklendi.
