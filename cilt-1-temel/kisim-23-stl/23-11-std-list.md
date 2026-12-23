---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.11 `std::list`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.11 `std::list`

**`std::list`, konumu bilinen her yere sabit zamanda eleman eklenebilen ve oradan sabit
zamanda eleman silinebilen bir sıralı kaptır.** `<list>` başlık dosyasında bildirilir;
şablon parametreleri `std::vector`'ünkilerle aynıdır (Kısım 23.8). İteratörleri çift
yönlüdür (Kısım 23.2): bir elemana indisle ulaşılamaz; eldeki bir iteratörden (ör.
`begin()`) adım adım ilerlemek gerekir. Bu yüzden `[]` operatörü ve `at` üye fonksiyonu
yoktur; elemanlar bitişik tutulmadığı için `data` da yoktur. `capacity`, `reserve` ve
`shrink_to_fit` de sunulmaz.

Kurucu işlevler, `=` ve `assign`, `front` ve `back`, `insert` ve `erase` *overload*'ları,
`push_back`, `emplace_back`, `emplace`, `pop_back`, `resize`, `swap` ve karşılaştırma
`std::vector`'deki gibi; `push_front`, `emplace_front` ve `pop_front` ise
`std::deque`'teki gibi kullanılır (Kısım 23.8, 23.9). Tek bir elemanı eklemek ya da
silmek, konumu ne olursa olsun sabit zaman alır; öteki elemanlar kopyalanmaz ve taşınmaz.

**Ekleme hiçbir iteratörü, referansı ve göstericiyi geçersiz kılmaz; silme yalnızca
silinen elemanlarınkileri geçersiz kılar** (Kısım 23.6):

```cpp
std::list<int> li{1, 2, 3};
auto it = std::next(li.begin());   // 2 değerindeki elemanı gösterir

li.insert(it, 9);                  // li: 1 9 2 3
li.push_front(0);                  // li: 0 1 9 2 3
li.erase(li.begin());              // li: 1 9 2 3
*it = 5;                           // it hâlâ geçerli; li: 1 9 5 3
```

**`std::list`, bazı algoritmaların işini kendi üye fonksiyonlarıyla yapar; böyle
durumlarda algoritma yerine üye fonksiyonu seçin.** Bu üye fonksiyonlar `std::vector`'de
ve `std::deque`'te yoktur. Algoritma kaba iteratörler üzerinden erişir (Kısım 23.7); üye
fonksiyon ise kabın yapısından yararlanır:

- `sort()` elemanları `<` operatörüyle sıralar; sıralama ölçütü `sort(ölçüt)` biçiminde
  bir çağrılabilir olarak da verilebilir. Sıralama ölçütüne göre hiçbiri ötekinden önce
  gelmeyen elemanların kendi aralarındaki sırası korunur. `std::sort` rastgele erişimli
  iteratör istediği için `std::list` ile kullanılamaz (Kısım 23.2).
- `reverse()` elemanların sırasını ters çevirir; `std::reverse` algoritması da `std::list`
  ile kullanılabilir, ama eleman değerlerini takas ettiği için eleman türünün **takas
  edilebilir** *(swappable)* olmasını ister; `reverse()` üye fonksiyonu istemez.
- `remove(x)` `x`'e eşit elemanları, `remove_if(koşul)` çağrılabilir olarak verilen bir
  koşulu sağlayan elemanları gerçekten siler ve C++20'den itibaren silinen eleman sayısını
  döndürür; `std::remove` ise eleman silmez (Kısım 23.7). C++20'nin `std::erase` ve
  `std::erase_if` fonksiyonları `std::list` için aynı işi yapar.
- `unique()` art arda gelen eşit elemanlardan yalnızca ilkini bırakır, ötekileri siler ve
  C++20'den itibaren silinen eleman sayısını döndürür; `std::unique` ise eleman silmez.
  Art arda gelmeyen eşit elemanlar silinmez; bu yüzden çoğunlukla `sort`'tan sonra
  çağrılır.
- `a.merge(b)` sıralanmış iki listeyi sıralanmış tek bir liste hâlinde `a`'da birleştirir
  ve `b`'yi boşaltır. `std::merge` ise sonucu üçüncü bir aralığa yazar; kaynak listelerden
  eleman çıkarmaz. `a.merge(b)` iki listenin de `<` ile sıralanmış olmasını ister. Başka
  bir ölçütle sıralanmış listeler, aynı ölçüt verilerek `a.merge(b, ölçüt)` biçiminde
  birleştirilir. Listeler `merge`'ün kullandığı ölçüte göre sıralanmış değilse davranış
  tanımsızdır.

```cpp
std::list<int> a{5, 1, 4, 1, 3};
std::list<int> b{2, 6};

a.sort();                                        // a: 1 1 3 4 5
a.unique();                                      // a: 1 3 4 5
a.merge(b);                                      // a: 1 2 3 4 5 6, b boş
a.remove_if([](int x) { return x % 2 == 0; });   // a: 1 3 5
a.reverse();                                     // a: 5 3 1
```

`sort` ve `reverse` iteratörleri, referansları ve göstericileri geçersiz kılmaz; `remove`,
`remove_if` ve `unique` yalnızca silinen elemanlarınkileri geçersiz kılar.

**`merge` ve `splice` elemanları bir listeden ötekine kopyalamadan ve taşımadan aktarır.**
Aktarılan elemanları gösteren iteratörler, referanslar ve göstericiler geçerli kalır ve
aynı elemanları gösterir; ama artık hedef listenin elemanlarını gösterirler. `splice`'ın
üç biçimi vardır: `a.splice(konum, b)` `b`'nin bütün elemanlarını, `a.splice(konum, b, i)`
`i`'nin gösterdiği elemanı, `a.splice(konum, b, ilk, son)` `[ilk, son)` aralığını (`son`
dahil değil) `a`'da `konum`'un önüne aktarır ve `b`'den çıkarır. `konum` `a`'nın geçerli
bir iteratörü olmalıdır (`a.end()` de olabilir). `i` `b`'nin bir elemanını göstermeli,
`[ilk, son)` `b` içinde geçerli bir aralık olmalıdır. Tek eleman ve aralık biçimlerinde
`b`, `a`'nın kendisi olabilir; bütün elemanları aktaran biçimde olamaz. Aralık biçiminde
`konum` `[ilk, son)`'un içinde olamaz. Bu koşullardan biri sağlanmazsa davranış
tanımsızdır. `merge`'ün tersine `splice` elemanların sıralanmış olmasını istemez. Örnekte
`it`, aktarılan elemanı `y`'de de göstermeye devam eder:

```cpp
std::list<int> x{1, 2, 3};
std::list<int> y{10, 20};
auto it = x.begin();               // 1 değerindeki elemanı gösterir

y.splice(y.end(), x, it);          // x: 2 3, y: 10 20 1
*it = 7;                           // y: 10 20 7
y.splice(y.begin(), x);            // x boş, y: 2 3 10 20 7
```
