---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.2 İteratörler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.2 İteratörler

İteratör, bir kaptaki konumu temsil eden nesnedir. Göstericiye benzer davranır: `*` ile
eleman okunur, `++` ile ilerlenir.

Her kap iki temel iteratör verir:

```cpp
std::vector<int> v{1, 2, 3};

auto ilk  = v.begin();     // ilk elemanı gösterir
auto son  = v.end();       // SON ELEMANDAN SONRAKİ konumu gösterir
```

`end()` geçerli bir elemanı göstermez; bitiş işaretidir. `*v.end()` yazmak tanımsız
davranıştır.

```cpp
for (auto it = v.begin(); it != v.end(); ++it)
    std::cout << *it;
```

İteratörler yeteneklerine göre kategorilere ayrılır ve algoritmalar hangi kategoriyi
gerektirdiğini belirtir.

| Kategori | Yapabildikleri | Örnek |
|---|---|---|
| **Girdi** *(input)* / **Çıktı** *(output)* | Tek yönde bir kez okuma (girdi) ya da yazma (çıktı) | akım iteratörleri (bkz. Cilt II, Kısım 4.12) |
| **İleri** *(forward)* | Tek yönde defalarca dolaşma | `std::forward_list` |
| **Çift yönlü** *(bidirectional)* | `--` ile geri gidebilme | `std::list`, `std::map`, `std::set` |
| **Rastgele erişimli** *(random access)* | `it + 5`, `it[3]`, sıra karşılaştırması (`it1 < it2`) | `std::deque` |
| **Bitişik** *(contiguous)* | Rastgele erişim; elemanlar bellekte art arda durur | `std::vector` (`bool` dışında; bkz. Kısım 23.3), `std::array`, `std::string` |

Bitişik iteratör aynı zamanda rastgele erişimli bir iteratördür. Bitişik iteratör tanımı
C++17'de geldi; C++20'den itibaren ayrı bir kategori olarak sayılır.

`std::sort` rastgele erişimli iteratör ister; bu yüzden `std::list` ile kullanılamaz,
`std::list` kendi `sort` üye fonksiyonunu sunar.

İteratör kategorilerinin şablon kodunda nasıl sorgulandığı (`std::iterator_traits`):
**Cilt II, Kısım 4.11.**

**Kapların `begin` ve `end` üye fonksiyonlarının global karşılıkları `std::begin` ve
`std::end` fonksiyon şablonlarıdır.** Bir kap için `std::begin(v)`, `v.begin()`'in
değerini; `std::end(v)`, `v.end()`'in değerini döndürür. Bu fonksiyonlara bir C dizisi de
geçilebilir: `std::begin` dizinin ilk elemanının adresini, `std::end` son elemandan
sonraki konumun adresini döndürür. Bunun için dizinin türü boyutuyla birlikte
bilinmelidir: fonksiyon parametresinde göstericiye dönüşmüş bir diziyle `std::begin`
çağrısı sentaks hatasıdır. Örnekte `yazdir`'ın parametresi referans olduğu için dizinin
türü korunur. Böylece aynı şablon kodu hem kaplarla hem C dizileriyle çalışır.
Fonksiyonlar `<iterator>` başlık dosyasında bildirilir; `<vector>`, `<list>`, `<string>`
gibi kap başlık dosyalarından biri eklendiğinde de kullanılabilir.

```cpp
template<typename T>
void yazdir(const T& kap)
{
    for (auto it = std::begin(kap); it != std::end(kap); ++it)
        std::cout << *it << ' ';
}

int main()
{
    std::vector<int> v{1, 2, 3};
    int a[]{4, 5, 6};

    yazdir(v);      // std::begin(kap), kap.begin()'in değerini döndürür
    yazdir(a);      // std::begin(kap), dizinin ilk elemanının adresini döndürür
}
```

`const` olmayan bir kapta `begin` ve `end` üye fonksiyonları kabın `iterator` tür eş
isminden, `const` bir kapta `const_iterator` tür eş isminden iteratör döndürür; kapların
`cbegin` ve `cend` üye fonksiyonları ise her durumda `const_iterator` döndürür. Böyle bir
iteratörle eleman okunabilir ama değiştirilemez. Global karşılıkları `std::cbegin` ve
`std::cend`'dir (başlık dosyaları `std::begin` ile aynı):

```cpp
std::vector<int> v{1, 2, 3};

auto it = v.cbegin();
int x = *it;        // geçerli: okuma
*it = 10;           // sentaks hatası: const_iterator ile eleman değiştirilemez
```

**İteratörler üzerinde çalışan yardımcı fonksiyon şablonları vardır.** Bunlar, `+` ve `-`
işlemlerini desteklemeyen iteratörlerle de aynı biçimde çağrılır; her birinin girdi
iteratöründen daha güçlü bir kategori istediği durum maddesinde belirtilir.
`std::iter_swap` dışındakiler `<iterator>` başlık dosyasında bildirilir:

- `std::advance(it, n)`, `it`'i `n` konum ilerletir. `it` referansla alındığı için
  değişen, argüman olan iteratörün kendisidir. `n` negatifse iteratör geri gider; bunun
  için iteratör en az çift yönlü olmalıdır.
- `std::next(it, n)` ve `std::prev(it, n)`, `it`'i değiştirmez; `n` konum sonraki ya da
  önceki konumu gösteren yeni bir iteratör döndürür. `n` verilmezse 1'dir. `std::prev` en
  az çift yönlü iteratör ister; `std::next`'e negatif `n` geçilecekse iteratör en az çift
  yönlü olmalıdır.
- `std::distance(ilk, son)`, `ilk`'ten `son`'a varmak için gereken adım sayısını döndürür.
  `son`, `ilk`'ten ilerleyerek varılabilen bir konum olmalıdır. Rastgele erişimli
  iteratörlerde sıra ters de olabilir; sonuç o zaman negatiftir. `std::find`'ın
  (Kısım 23.7) bulduğu iteratörün indisi `std::distance(kap.begin(), it)` ile alınır (iki
  argüman aynı türden olmalıdır; `cbegin` ile aranmışsa `kap.cbegin()` yazılır); rastgele
  erişimli iteratörde `it - kap.begin()` de yazılabilir, `std::list` iteratöründe
  yazılamaz.
- `std::iter_swap(a, b)`, iki iteratörün gösterdiği elemanları takas eder. `<algorithm>`
  başlık dosyasında bildirilir. İki iteratörün türü farklı olabilir; gösterdikleri
  elemanlar birbiriyle takas edilebilmelidir. İki iteratör de en az ileri iteratör
  olmalıdır.

`std::list`'in iteratörü çift yönlüdür; `it += 3` ya da `it2 - it1` yazılamaz, ama bu
fonksiyonlar çalışır:

```cpp
std::list<int> li{10, 20, 30, 40, 50};

auto it = li.begin();
std::advance(it, 3);                  // it artık 40'ı gösterir
auto it2 = std::next(it);             // it2 50'yi gösterir; it değişmez
auto sonEleman = std::prev(li.end()); // son elemanı, 50'yi gösterir
std::distance(li.begin(), it);        // 3
auto bul = std::find(li.begin(), li.end(), 30);
std::distance(li.begin(), bul);       // 2
it += 3;                              // sentaks hatası: iteratör rastgele erişimli değil

std::vector<int> v{1, 2, 3};
std::iter_swap(li.begin(), v.begin());    // li: 1 20 30 40 50, v: 10 2 3
```

Rastgele erişimli iteratörlerde `std::advance` ve `std::distance` `+` ve `-` işlemlerini
kullanır ve sabit zamanda çalışır; öteki kategorilerde `++` ile (`std::advance` geri
giderken `--` ile) adım adım ilerler, süre adım sayısıyla doğrusal artar. Kategoriye göre
seçimin nasıl yapılabildiği: Cilt II, Kısım 4.11 ve 5.2. Standart `std::advance`,
`std::next` ve `std::prev` için bir sınır denetimi öngörmez; iteratörü aralığın içinde
tutmak programcının sorumluluğudur: iteratör `end()` konumuna kadar götürülebilir,
`end()`'in ötesine ya da `begin()`'in gerisine götürmek tanımsız davranıştır; maddelerdeki
ön koşullara uyulmaması da (ör. ileri iteratörle negatif `n`, `ilk`'ten varılamayan `son`)
tanımsız davranıştır.

**İteratörü çift yönlü ya da rastgele erişimli olan kaplar, elemanları sondan başa dolaşan
ters iteratörler *(reverse iterator)* de verir.** `rbegin` son elemanı gösteren, `rend`
ilk elemandan önceki konumu temsil eden ters iteratörü döndürür. Ters iteratörde `++` bir
önceki elemana geçer. `const` olmayan bir kapta `rbegin` ve `rend` kabın
`reverse_iterator` tür eş isminden, `const` bir kapta `const_reverse_iterator` tür eş
isminden iteratör döndürür; `crbegin` ve `crend` ise her durumda `const_reverse_iterator`
döndürür. Global karşılıkları `rbegin` ve `rend` için `std::rbegin` ve `std::rend`,
`crbegin` ve `crend` için `std::crbegin` ve `std::crend`'dir; bunlar da `std::begin` ile
aynı başlık dosyalarından kullanılabilir ve bunlara da C dizisi geçilebilir.
`std::forward_list`'in iteratörü ileri iteratör olduğu için ters iteratörü yoktur.

```cpp
std::vector<int> v{1, 2, 3, 4};

for (auto r = v.rbegin(); r != v.rend(); ++r)
    std::cout << *r << ' ';         // 4 3 2 1
```

Ters iteratörler algoritmalarla da kullanılır: `std::sort(v.rbegin(), v.rend())`
elemanları büyükten küçüğe sıralar; `std::find(v.rbegin(), v.rend(), x)` değeri `x` olan
son elemanı bulur, bulamazsa aralığın sonunu (burada `v.rend()`) döndürür.

Kabın `reverse_iterator` tür eş ismi, `<iterator>`'da bildirilen `std::reverse_iterator`
sınıf şablonunun (sınıf şablonları: Kısım 22) kabın iteratör türüyle elde edilen türüdür.
Böyle bir ters iteratör nesnesi, kabın sıradan bir iteratörünü saklar; `base()` üye
fonksiyonu bu iteratörü döndürür. `v.rbegin()` `v.end()`'i, `v.rend()` `v.begin()`'i
saklar. Ters iteratörün `++` işlemi sakladığı iteratöre `--` uygular. Ters iteratörün `*`
işlemi, sakladığı konumdan bir önceki elemanı verir. Bu yüzden `r.base()`, `r`'nin
gösterdiği elemandan bir sonraki konumu gösterir. `erase` (Kısım 23.5) ters iteratör kabul
etmez; ters iteratörle bulunan elemanı silmek için `std::prev(r.base())` geçilir:

```cpp
std::vector<int> v{2, 5, 2, 8, 2, 1};

auto r = std::find(v.rbegin(), v.rend(), 2);    // değeri 2 olan son eleman
if (r != v.rend())
    v.erase(std::prev(r.base()));               // v: 2 5 2 8 1

v.erase(r);         // sentaks hatası: erase ters iteratör almaz
```
