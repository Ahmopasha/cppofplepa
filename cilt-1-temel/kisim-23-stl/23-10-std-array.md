---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.10 `std::array`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.10 `std::array`

**`std::array`, sabit sayıda elemanı bir C dizisi gibi bitişik olarak tutan bir sınıf
şablonudur; eleman sayısı türün parçasıdır.** `<array>` başlık dosyasında bildirilir. İlk
şablon parametresi eleman türü, ikincisi eleman sayısıdır (`std::size_t` türünden bir
sabit; Kısım 22.3). `std::array<int, 3>` ile `std::array<int, 4>` ayrı türlerdir ve
`size()` her zaman ikinci şablon argümanına eşittir. Eleman sayısı değişmediği için
`push_back`, `insert`, `erase`, `resize` gibi eleman sayısını değiştiren üye fonksiyonlar
yoktur.

**`std::array` bir bileşik türdür** (Kısım 3.10): kullanıcının bildirdiği kurucu işlevi
yoktur, küme parantezi içinde, her biri eleman türüne daraltıcı dönüşüm (Kısım 3.7)
olmadan dönüşebilen en fazla eleman sayısı kadar değerle ilk değer alır. Küme parantezli
bir liste kendi başına bir değer değildir; bu yüzden elemanlara türleri yazılmadan ayrı
ayrı küme parantezli liste verilirse standart bu yazımın geçerli olmasını güvence etmez.
Hiç ilk değer verilmezse elemanlar Kısım 3.2'deki kurala göre ilk değer alır. Listede
yazılmayan elemanlar Kısım 3.10'daki gibi boş küme parantezinden ilk değer alır; yerleşik
türlerde bu 0'dır (Kısım 3.3). Bu biçimde yazılan değerlerin sayısı eleman sayısını aşarsa
sentaks hatasıdır:

```cpp
std::array<int, 5> a;              // otomatik ömürlüyse elemanlar çöp değer (Kısım 3.2)
std::array<int, 5> b{};            // 0 0 0 0 0 (Kısım 3.3)
std::array<int, 5> c{1, 3, 5};     // 1 3 5 0 0: yazılmayanlar 0
std::array<int, 3> d{1, 2, 3, 4};  // sentaks hatası: eleman fazla
```

**C dizisinden farkı, sıradan bir nesne gibi davranmasıdır.** C dizisi bir ifadede
çoğunlukla ilk elemanının adresine dönüşür, yani çürür (Kısım 4.3), atanamaz ve
fonksiyondan döndürülemez. `std::array` ise çürümez; aynı türden bir `std::array`'e
atanabilir, fonksiyona değerle geçirildiğinde bütün elemanlarıyla kopyalanır ve
fonksiyondan değerle döndürülebilir. Aynı türden bir `std::array`'den taşınarak ilk değer
de alabilir, atanabilir de (Kısım 13.7); taşıma elemanları tek tek taşır, bu yüzden eleman
sayısıyla orantılı zaman alır. Atamadaki fark:

```cpp
int ca[3]{1, 2, 3};
int cb[3];
cb = ca;                       // sentaks hatası: C dizisi atanamaz

std::array<int, 3> a{1, 2, 3};
std::array<int, 3> b;
std::array<int, 4> c;
b = a;                         // geçerli: elemanlar kopyalanır
c = a;                         // sentaks hatası: türler farklı
```

**Erişim, iteratörler ve karşılaştırma `std::vector`'deki gibidir** (Kısım 23.8): `[]` ve
`at`, `front` ve `back`, `data`, `size` ve `empty`, `begin`/`end` ailesi ve `==` ile
sıralama operatörleri (yalnızca aynı türden, yani eleman türü ve sayısı aynı iki
`std::array` arasında). Öteki kaplar gibi algoritmalarla kullanılabilir; iteratörleri
bitişik iteratör (Kısım 23.2) olduğundan `std::sort` gibi rastgele erişim isteyen
algoritmalarla da çalışır. Çıkış akımına yazmak için `<<` operatörü tanımlı değildir.
`fill` `std::array`'e özgüdür; `swap` ise öteki kaplardan farklı davranır:

- `fill(x)`, bütün elemanlara `x` değerini atar.
- `swap`, öteki kapların aksine elemanları tek tek takas eder; bu yüzden eleman sayısıyla
  orantılı zaman alır. İteratörler takastan sonra da aynı `std::array`'in aynı
  elemanlarını gösterir; yalnızca gösterdikleri değerler değişir.

```cpp
std::array<int, 3> a{3, 1, 2};
std::array<int, 3> b{7, 8, 9};

std::sort(a.begin(), a.end());   // a: 1 2 3
auto it = a.begin();
a.swap(b);                       // a: 7 8 9, b: 1 2 3; *it == 7
b.fill(0);                       // b: 0 0 0
```

**Eleman sayısı 0 olabilir.** `std::array<int, 0>` geçerli bir türdür; böyle bir nesnede
`begin() == end()` doğrudur ve `front()` ile `back()` çağrıları tanımsız davranıştır.

**`std::array` yapısal bağlamayla açılabilir ve elemanlarına `std::get` ile
erişilebilir.** Yapısal bağlamada (Kısım 4.7) isim sayısı eleman sayısına eşit olmalıdır.
`std::get<i>(a)`, `a`'nın `i` indisli elemanına referans döndürür; indis bir şablon
argümanı olduğu için derleme zamanında denetlenir ve eleman sayısından küçük değilse
sentaks hatasıdır:

```cpp
std::array<int, 3> func() { return {7, 8, 9}; }

std::array<int, 3> a{10, 20, 30};

auto [x, y, z] = a;        // x: 10, y: 20, z: 30
auto [p, q, r] = func();   // p: 7, q: 8, r: 9
std::get<0>(a) = 40;       // a: 40 20 30
++std::get<1>(a);          // a: 40 21 30
```

**İki boyutlu dizi için `std::array`'ler iç içe yazılır.**
`std::array<std::array<int, 3>, 2>`, her biri üç elemanlı iki `std::array` tutar. Her iç
`std::array`'e türü yazılmadan ayrı bir küme parantezli liste vermek de bölümün başında
anlatılan, geçerliliği güvence altında olmayan yazımdır. Elemanlara C dizilerindeki gibi
iki indisle erişilir:

```cpp
std::array<std::array<int, 3>, 2> m{};   // bütün elemanlar 0
m[1][2] = 7;                             // ikinci satırın üçüncü elemanı
```
