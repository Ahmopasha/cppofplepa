---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.13 `std::set` ve `std::multiset`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.13 `std::set` ve `std::multiset`

**`std::set`, elemanlarını bir sıralama ölçütüne göre sıralı tutan ve her anahtardan en
fazla bir tane barındıran birleşik kaptır; `std::multiset`'te anahtarlar
tekrarlanabilir.** İkisi de `<set>` başlık dosyasındadır; elemanın kendisi anahtardır.
Eleman ölçüte göre yerine konur; `push_back`, `push_front` gibi üye fonksiyonlar yoktur.
**Elemanlara iteratör üzerinden yalnızca `const` erişilir:** `*s.begin() = 5;` sentaks
hatasıdır. Anahtarı değiştirmek için eleman silinip yenisi eklenir ya da aşağıdaki
`extract` kullanılır.

`std::set<int>`, `std::set<int, std::less<int>>` demektir. İkinci şablon argümanı ölçütün
türüdür; kap bu türden bir ölçüt nesnesi tutar ve elemanları bu nesneyi çağırarak
karşılaştırır. `std::less<int>` `<` ile, `<functional>` başlık dosyasındaki
`std::greater<int>` `>` ile karşılaştırır:

```cpp
std::set<int> a{5, 1, 4, 1, 3};                       // a: 1 3 4 5
std::set<int, std::greater<int>> b{5, 1, 4, 1, 3};    // b: 5 4 3 1
std::multiset<int> c{5, 1, 4, 1, 3};                  // c: 1 1 3 4 5
```

Elemanlar sınıf türündense ölçüt o türle çalışmalıdır (`std::less<T>` `<`,
`std::greater<T>` `>` ister; Kısım 14.5); yoksa eleman eklemek sentaks hatasıdır.

Ölçüte `comp` dersek, `comp(x, y)` ve `comp(y, x)` ikisi de `false` ise `x` ile `y`
eşdeğerdir; bu ilişkiye **eşdeğerlik** *(equivalence)* denir. `std::set`'e eşdeğeri
bulunan anahtar eklenmez; `find`, `count` ve anahtar alan `erase` eşdeğer anahtarları
arar. Eşdeğerlik `==` ile belirlenen **eşitlik** *(equality)* ile aynı olmak zorunda
değildir: örneğin mutlak değerleri karşılaştıran bir ölçüte göre `3` ile `-3` eşdeğerdir.

**Ölçüt bir katı zayıf sıralama *(strict weak ordering)* oluşturmalıdır.** Hiçbir `x` için
`comp(x, x)` `true` olmamalı; `comp(x, y)` ve `comp(y, z)` `true` ise `comp(x, z)` de
`true` olmalı; eşdeğerlik de geçişli olmalıdır (`x` `y`'ye, `y` `z`'ye eşdeğerse `x`
`z`'ye eşdeğer). Ölçüt bu koşulları sağlamazsa davranış tanımsızdır. Tamsayılarda `<` ve
`>` bu koşulları sağlar; `<=` sağlamaz, çünkü `x <= x` `true`'dur. Varsayılan ölçütle
kullanılan bir sınıf türünün `<`'ü de bu koşulları sağlamalıdır.

Kap boş olarak, bir `std::initializer_list` ile ya da bir iteratör aralığıyla kurulabilir;
her birine ayrıca bir ölçüt nesnesi verilebilir. `std::vector`'den farklı olarak, yalnızca
eleman sayısı ya da eleman sayısı ve değer alan kurucu işlevler yoktur. `=` ile atama,
`swap`, `size`, `empty`, `clear` ve karşılaştırma öteki kaplardaki gibidir (Kısım 23.5,
23.8), ama bu kaplarda `assign` üye fonksiyonu yoktur; kap karşılaştırması ölçütü değil,
elemanların kendi karşılaştırma operatörlerini kullanır (Kısım 14.5).

**`std::set`'te tek bir değer alan `insert`, eklemenin yapılıp yapılmadığını da
bildirir.** Dönüş türü `std::pair<iterator, bool>`'dur. `std::pair`, `first` ve `second`
adlı iki veri elemanı olan bir sınıf şablonudur (Kısım 23.25); bu türden bir nesneye
**çift** *(pair)* denir. `first` eklenen ya da eklemeyi engelleyen eşdeğer elemanı
gösterir; `second` ekleme yapıldıysa `true`'dur. `std::multiset`'te tek değer alan
`insert` her zaman ekler ve eklenen elemanı gösteren iteratörü döndürür. `emplace` iki
kapta da tek değer alan `insert` gibi davranır, ama elemanı kabın içinde oluşturur (Kısım
23.5). `insert` bir `std::initializer_list` (`s.insert({6, 7})`) ya da bir iteratör
aralığı (`s.insert(ilk, son)`; iteratörler `s`'nin kendisine ait olmamalıdır, yoksa
davranış tanımsızdır) da alabilir; elemanlar ölçüte göre yerine konur, `std::set`'te
eşdeğeri olanlar eklenmez ve bu biçimler bir değer döndürmez. `insert(konum, x)` ve
`emplace_hint(konum, ...)` biçimlerindeki konum bir **ipucu** *(hint)* olarak kullanılır:
eleman yine ölçüte göre yerine konur. Bu iki biçim iki kapta da yalnızca bir iteratör
döndürür; bu iteratör eklenen elemanı ya da eklemeyi engelleyen eşdeğer elemanı gösterir.

```cpp
std::set<int> s{1, 3, 4};

auto [it, eklendi] = s.insert(2);  // *it == 2, eklendi == true
auto sonuc = s.insert(3);          // s değişmez; *sonuc.first == 3, sonuc.second == false
```

`find(k)` `k`'ye eşdeğer bir elemanı gösteren iteratörü, yoksa `end()`'i döndürür;
`std::multiset`'te hangi eşdeğer elemanı gösterdiği belirtilmemiştir. `count(k)` eşdeğer
elemanları sayar, `contains(k)` (C++20) eşdeğer eleman olup olmadığını döndürür. Üye
`find` ölçüte göre arar; `std::find` algoritması ise baştan tek tek dolaşıp `==` kullanır.
Eşdeğer anahtarı aramak için üye `find`'ı seçin (Kısım 23.11).

`lower_bound(k)` ölçüte göre `k`'den önce gelmeyen ilk elemanı, `upper_bound(k)` `k`'den
sonra gelen ilk elemanı gösterir; kendi koşulunu sağlayan eleman yoksa her biri `end()`'i
döndürür. Varsayılan ölçütte bu, `k`'den küçük olmayan ilk eleman ile `k`'den büyük ilk
elemandır. `std::multiset`'te bu iki konum, `k`'nin sıralamayı bozmadan eklenebileceği ilk
ve son konumdur. `equal_range(k)` bu iki iteratörü bir `std::pair` olarak döndürür:
`first` `lower_bound(k)`'nin, `second` `upper_bound(k)`'nin sonucudur; aradaki elemanlar
`k`'ye eşdeğer olanlardır. Eşdeğer eleman yoksa iki iteratör eşittir:

```cpp
std::multiset<int> m{2, 3, 3, 5, 7, 7, 7, 8};

auto alt = m.lower_bound(7);          // ilk 7'yi gösterir
auto ust = m.upper_bound(7);          // 8'i gösterir
auto n = std::distance(alt, ust);     // 3
auto [ilk, son] = m.equal_range(4);   // ilk == son; ikisi de 5'i gösterir
```

`erase(k)` `k`'ye eşdeğer bütün elemanları siler ve sayılarını döndürür. `erase(it)`
silinen elemandan sonrakini, `erase(ilk, son)` `son`'un gösterdiği elemanı gösteren
iteratörü döndürür; sonraki eleman yoksa bu `end()`'dir. `erase(it)`'e `end()` vermek
tanımsız davranıştır:

```cpp
if (auto it = m.find(7); it != m.end())
    m.erase(it);  // yalnızca bir 7 silinir; m.erase(7) üçünü de siler
```

İteratör ve referansların geçersiz kılınması `std::map`'teki gibidir (Kısım 23.6).

**C++17'den beri bir eleman kaptan yok edilmeden çıkarılabilir.** `extract(k)` `k`'ye
eşdeğer ilk elemanı, `extract(it)` `it`'in gösterdiği elemanı kaptan çıkarır ve onu
sahiplenen bir **düğüm tutamacı** *(node handle)* döndürür (türü kabın `node_type` üye
türüdür); `extract(k)`'de eşdeğer eleman yoksa tutamaç boştur (`empty()`). `extract(it)`'e
`end()` vermek, `erase(it)`'te olduğu gibi, tanımsız davranıştır. Tutamacın `value()` üye
fonksiyonu elemana değiştirilebilir bir referans verir. Tutamaç boşken `value()` çağırmak
tanımsız davranıştır; anahtarın kapta olduğu bilinmiyorsa önce `empty()` denetlenir.
Tutamaç `insert(std::move(t))` ile aynı kaba ya da uyumlu başka bir kaba (örneğin bir
`std::set<std::string>`'ten bir `std::multiset<std::string>`'e) eklenir; tutamaç
*move-only*'dir, yani kopyalanamaz ama taşınabilir (Kısım 13.7); eleman bu sırada
kopyalanmaz ve taşınmaz. `std::set`'te bu `insert`'ün dönüş değeri `std::pair` değildir:
`position` veri elemanı eklenen ya da eklemeyi engelleyen eşdeğer elemanı (tutamaç boşsa
`end()`'i) gösterir, `inserted` veri elemanı eklemenin yapılıp yapılmadığını bildirir;
eşdeğer bir eleman varsa ekleme yapılmaz ve eleman `node` veri elemanındaki tutamaçta
kalır. `std::multiset`'te ise eklenen elemanı gösteren iteratörü (tutamaç boşsa `end()`'i)
döndürür. `x.merge(y)` de `y`'nin elemanlarını kopyalamadan ve taşımadan `x`'e aktarır;
`std::set`'te `x`'te eşdeğeri bulunan elemanlar `y`'de kalır:

```cpp
std::set<std::string> sehir{"ankara", "bursa", "izmir"};

auto t = sehir.extract("izmir");      // sehir: ankara bursa
t.value() = "adana";
sehir.insert(std::move(t));           // sehir: adana ankara bursa

std::set<int> x{1, 3, 5};
std::set<int> y{2, 3, 4};
x.merge(y);                           // x: 1 2 3 4 5, y: 3
```

`key_comp()` kabın kullandığı ölçüt nesnesini döndürür: `b.key_comp()(5, 3)`, ilk
örnekteki `b` için `true`'dur.
