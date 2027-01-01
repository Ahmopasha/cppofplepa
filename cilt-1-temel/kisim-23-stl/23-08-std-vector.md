---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.8 `std::vector`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 23.8 `std::vector`

**`std::vector`, elemanlarını dinamik bellekte bitişik bir dizide (`bool` eleman türü bir
istisnadır ve bu alt bölüm onu kapsamaz; Kısım 23.3) tutan bir sınıf şablonudur.**
`<vector>` başlık dosyasında bildirilir. İlk şablon parametresi eleman türüdür (`T`).
İkinci şablon parametresi **bellek ayırıcı** *(allocator)* türüdür: kap belleği bellek
ayırıcıyla ayırır, elemanları da bu bellekte onun aracılığıyla oluşturup yok eder. Bu
parametrenin varsayılan argümanı `std::allocator<T>` olduğu için genellikle yazılmaz;
Cilt I'de de değiştirilmez (Cilt II, Kısım 17.7). Sondan tek eleman silmek sabit zamanda
yapılır; sona tek eleman eklemek de, aşağıda anlatılan yeniden yer ayırma gerekmedikçe
sabit zamandadır. Yeniden yer ayırmalar seyrek olduğundan boş bir vektöre art arda yapılan
bu eklemelerin toplam süresi ekleme sayısıyla orantılıdır. Sonun dışındaki bir konuma tek
eleman ekleme ve oradan tek eleman silme, sonraki elemanların kaydırılmasını gerektirir ve
kaydırılan eleman sayısıyla orantılı zaman alır; eklemede yeniden yer ayırma gerekirse
bütün elemanlar yeni alana geçer. `std::vector`'de `push_front` ve `pop_front` yoktur.

**Kurucu işlevler.** Bir vektör boş olarak, belirli sayıda elemanla, bir küme parantezi
listesinden, bir aralıktaki elemanlardan ya da başka bir vektörden oluşturulabilir:

```cpp
std::list<int> li{1, 2, 3};

std::vector<int> v1;                          // boş
std::vector<int> v2(5);                       // 5 eleman, değerleri 0
std::vector<int> v3(5, 7);                    // 5 eleman, değerleri 7
std::vector<int> v4{5, 7};                    // 2 eleman: 5 ve 7
std::vector<int> v5(li.begin(), li.end());    // li'nin elemanları: 1 2 3
std::vector<int> v6{v5};                      // kopyalayan kurucu işlev
std::vector<int> v7{std::move(v6)};           // taşıyan kurucu işlev
```

`v2`'deki gibi yalnızca eleman sayısı verildiğinde elemanlar `T()` ifadesiyle, yani
*value-initialization* ile (Kısım 3.3) oluşturulur: `int` için 0; sınıf türlerinde bunun
için varsayılan kurucu işlev kullanılır, bu yüzden sınıf türündeki elemanın varsayılan
kurucu işlevi olmalıdır. Normal parantez ile küme parantezi arasındaki fark Kısım 3.9'da
anlatıldı; `std::vector<int> v();` ise bir nesne değil, bir fonksiyon bildirimidir
(Kısım 3.8). Kopyalayan kurucu işlev aynı türden bir vektör ister. Başka bir kabın, bir C
dizisinin ya da eleman türü farklı bir vektörün elemanlarıyla oluşturmak için iteratör
alan kurucu işlev kullanılır; elemanlar gerekirse dönüştürülür; bunun için hedef eleman
türü kaynak elemandan oluşturulabilmelidir:

```cpp
std::vector<int> vi{1, 2, 3};
int a[]{4, 5, 6};
std::list<int> li{1, 2, 3};

std::vector<double> vd1{vi};                      // sentaks hatası: türler farklı
std::vector<int> vl{li};                          // sentaks hatası: kap türü farklı
std::vector<double> vd2(vi.begin(), vi.end());    // geçerli: 1.0 2.0 3.0
std::vector<int> va(std::begin(a), std::end(a));  // geçerli: 4 5 6
```

Bir vektörün değerle döndürülmesinde kopyalamanın ne zaman elendiği ve vektörün ne zaman
taşındığı Kısım 13.12'deki kurallara bağlıdır; taşıyan kurucu işlev elemanları kopyalamaz,
sabit zamanda çalışır.

**`size()` eleman sayısını, `capacity()` yeniden yer ayırmadan tutulabilecek eleman
sayısını verir.** Vektörün elemanları için başka bir (daha büyük ya da daha küçük) bellek
alanı ayırıp elemanlarını oraya geçirmesine **yeniden yer ayırma** *(reallocation)* denir;
eleman sayısı kapasiteyi aşacaksa yeniden yer ayrılır. Yeniden yer ayırma, bütün
iteratörleri, göstericileri ve referansları geçersiz kılar (Kısım 23.6):

```cpp
std::vector<int> v{10, 20, 30, 40};
auto it = v.begin();
v.push_back(50);     // yeniden yer ayrılırsa it geçersizleşir
```

Aşağıdaki şekilde kapasitenin 4'ten 8'e çıktığı varsayılmıştır; yeni alandaki son üç yer
ayrılmıştır, ama henüz eleman içermez. Elemanlar yeni alana geçirildikten sonra eski alan
geri verilir; `it` bu yüzden geçersizleşir. Standart bu kapasite değerlerini belirlemez;
ancak kapasite hiçbir zaman eleman sayısından küçük değildir:

![push_back'ten önce v, 10 20 30 40 elemanlarının bulunduğu alanı, it ise ilk elemanı gösterir; size 4, capacity 4'tür. Yeniden yer ayrıldıktan sonra v, aynı elemanların ve 50'nin bulunduğu yeni alanı gösterir; alan sekiz elemana yeter, son üç yeri boştur; size 5, capacity 8'dir. Eski alan geri verildiği için it geçersizdir.](../../diyagramlar/vector-buyumesi.svg)

Kapasiteyle ilgili üye fonksiyonlar şunlardır:

- `reserve(n)`, kapasiteyi en az `n` yapar; eleman sayısını değiştirmez. `n` mevcut
  kapasiteden büyükse yeniden yer ayrılır; küçük ya da ona eşitse bir şey yapmaz. `n`,
  `max_size()`'dan büyükse `std::length_error` gönderilir. `reserve`'den sonra, eleman
  sayısı kapasiteyi aşana kadar yapılan eklemeler yeniden yer ayırmaz.
- `shrink_to_fit()`, kapasitenin `size()`'a indirilmesi için bağlayıcı olmayan bir
  istektir: gerçekleme isteği yerine getirmek zorunda değildir. Kapasite düşürülürse
  yeniden yer ayrılır.
- `max_size()`, vektörün olabileceği en büyük eleman sayısını verir.
- `resize(n)` ve `resize(n, x)`, eleman sayısını `n` yapar: `n` küçükse sondaki elemanlar
  silinir, büyükse sona yeni elemanlar eklenir (ilkinde `v2`'deki gibi, ikincisinde `x`
  değerinde).

```cpp
std::vector<int> v;

v.reserve(100);              // v.size() == 0, v.capacity() >= 100
for (int i = 0; i < 100; ++i)
    v.push_back(i);          // yeniden yer ayrılmaz
v.resize(10);                // sondaki 90 eleman silinir
v.resize(12, 3);             // sona değeri 3 olan iki eleman eklenir
v.shrink_to_fit();           // kapasiteyi 12'ye indirme isteği
```

**Elemanlara `[]`, `at`, `front`, `back` ve `data` ile erişilir.** `[]` ve `at` arasındaki
sınır denetimi farkı `std::string`'deki gibidir (Kısım 20.2): `at`, `size()` ve üzerindeki
indiste `std::out_of_range` gönderir; `[]` denetim yapmak zorunda değildir ve böyle bir
indisle erişmek tanımsız davranıştır. `std::string`'den farklı olarak `v[v.size()]` de
tanımsız davranıştır. `front` ve `back`'i boş vektörde çağırmak, `pop_back` gibi, tanımsız
davranıştır. `const` bir vektörde `[]`, `at`, `front` ve `back` `const` referans, `data()`
`const` elemana gösterici döndürür. `data()` elemanların tutulduğu dizinin adresini
döndürür; boş vektörde boş gösterici olabilir; geçerli olan yalnızca `data()`'dan başlayan
`size()` elemandır. Gösterici ve eleman sayısı bekleyen C tarzı fonksiyonlara vektör böyle
verilir; yeniden yer ayrılınca bu adres de geçersizleşir:

```cpp
int topla(const int* p, std::size_t n)      // C tarzı arayüz
{
    int toplam = 0;
    for (std::size_t i = 0; i < n; ++i)
        toplam += p[i];
    return toplam;
}

int main()
{
    std::vector<int> v{1, 3, 5};
    std::cout << topla(v.data(), v.size());     // 9
}
```

**Ekleme ve silme.** Kısım 23.5'teki fonksiyonların vektördeki ayrıntıları şunlardır.
`push_back`, L-Value argümanı kopyalar, R-Value argümanı taşır (Kısım 13.7). `insert`
verilen konumun önüne tek bir eleman, aynı değerden `n` eleman, bir aralıktaki elemanları
(aralığın iteratörleri, aralık boş olsa bile, aynı vektöre ait olamaz:
`v.insert(v.end(), v.begin(), v.end())` tanımsız davranıştır) ya da bir küme parantezi
listesini ekler ve eklenen ilk elemanı gösteren iteratörü döndürür; hiç eleman eklenmezse
verilen konum döner. `erase` bir konumdaki elemanı ya da bir aralıktaki elemanları siler
ve silinenlerden sonra gelen elemanı gösteren iteratörü döndürür; silinenler sona kadar
uzanıyorsa `end()` döner ve bu iteratörün gösterdiği yere erişmek tanımsız davranıştır:

```cpp
std::vector<int> v{10, 20, 30};
std::list<int> li{1, 2};

auto it = v.insert(v.begin() + 1, 15);         // v: 10 15 20 30, *it == 15
v.insert(v.end(), 2, 0);                       // v: 10 15 20 30 0 0
v.insert(v.begin(), li.begin(), li.end());     // v: 1 2 10 15 20 30 0 0
v.insert(v.begin(), {7, 8});                   // v: 7 8 1 2 10 15 20 30 0 0
it = v.erase(v.begin() + 2, v.begin() + 4);    // v: 7 8 10 15 20 30 0 0, *it == 10
v.pop_back();                                  // v: 7 8 10 15 20 30 0
```

**Atama `=` ve `assign` ile yapılır.** `=` başka bir vektörü kopyalayarak ya da taşıyarak
ya da bir küme parantezi listesinden atar. `assign`, eski elemanların yerine aynı değerden
`n` eleman (`b.assign(3, b[0])` gibi aynı vektörün bir elemanını vermek tanımsız
davranıştır), bir aralıktaki elemanları (burada da aralığın iteratörleri aynı vektöre ait
olamaz) ya da bir küme parantezi listesini koyar. `assign`, yeniden yer ayrılmasa bile
elemanları gösteren bütün iteratörleri, göstericileri ve referansları geçersiz kılar; bu,
`std::deque`, `std::list` ve `std::forward_list`'in `assign`'ı için de geçerlidir.
`std::vector`'de ve `std::deque`'te `end()` iteratörü de geçersizleşir. `=` ile atamadan
sonra da sol taraftaki vektörün eski iteratörlerine, göstericilerine ve referanslarına
güvenmeyin; eski elemanlar yok edilmiş olabilir. Bu öğüt `std::deque`, `std::list` ve
`std::forward_list` için de geçerlidir. `swap` iki vektörün içeriğini ve kapasitesini
sabit zamanda değiştirir; elemanlar tek tek kopyalanmaz, taşınmaz ya da takas edilmez;
elemanları gösteren iteratörler, göstericiler ve referanslar geçerli kalır, ama artık
öteki vektördeki aynı elemanları gösterir:

```cpp
std::vector<int> a{1, 2, 3};
std::vector<int> b;
std::list<int> li{4, 5};

b = a;                           // b: 1 2 3
b = {9, 8};                      // b: 9 8
b.assign(3, 7);                  // b: 7 7 7
b.assign(li.begin(), li.end());  // b: 4 5
a.swap(b);                       // a: 4 5, b: 1 2 3
```

**Eleman türü bu karşılaştırmaları destekliyorsa, aynı türden iki vektör `==`, `!=` ve
sıralama operatörleriyle karşılaştırılabilir.** Eleman sayıları eşit ve karşılıklı bütün
elemanları eşitse iki vektör eşittir. Sıralama sözlük sırasıyla yapılır: farklı olan ilk
karşılıklı elemanlar sonucu belirler; biri ötekinin baş kısmıysa kısa olan küçüktür.
`std::string`'deki gibi C++20'den itibaren standart yalnızca `operator==` ve `operator<=>`
bildirir; öteki karşılaştırma ifadeleri (`a != b`, `a < b` …) bunlar kullanılarak yeniden
yazılır (Kısım 14.5):

```cpp
std::vector<int> a{1, 2, 3};
std::vector<int> b{1, 2, 3, 4};
std::vector<int> c{2};

a == b;     // false
a < b;      // true: a, b'nin baş kısmı
b < c;      // true: ilk elemanlar 1 ve 2; b'nin daha uzun olması önemli değil
```
