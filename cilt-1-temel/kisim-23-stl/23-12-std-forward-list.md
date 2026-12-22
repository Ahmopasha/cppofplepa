---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.12 `std::forward_list`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.12 `std::forward_list`

**`std::forward_list` tek yönlü bir bağlı listedir: bilinen bir konumdan sonraya sabit
zamanda eleman eklenebilir ve o konumdan sonraki eleman sabit zamanda silinebilir, ama
liste yalnızca baştan sona doğru dolaşılabilir.** `<forward_list>` başlık dosyasında
bildirilir ve C++11'de eklenmiştir; şablon parametreleri `std::vector`'ünkilerle aynıdır
(Kısım 23.8). İteratörleri ileri iteratördür (Kısım 23.2); bu yüzden ters iteratörü
yoktur. Standart, `std::forward_list`'in elle yazılmış tek yönlü bir C bağlı listesine
göre bellekte ve zamanda ek yük getirmemesini amaçlar; bu amaçla çatışan özellikler kaba
konmamıştır. `size` üye fonksiyonu yoktur; standart kaplar arasında `size` üye fonksiyonu
olmayan tek kap budur. Eleman sayısı gerekiyorsa `std::distance(fl.begin(), fl.end())` ile
bulunur. `back`, `push_back`, `emplace_back` ve `pop_back` de yoktur.

Kurucu işlevler, `=` ve `assign`, `front`, `empty`, `clear`, `resize`, `swap` ve
karşılaştırma `std::vector`'deki gibi; `push_front`, `emplace_front` ve `pop_front` ise
`std::deque`'teki gibi kullanılır (Kısım 23.5, 23.8, 23.9).

**Tek yönlü bir listede bir konuma eleman eklemek ya da oradaki elemanı silmek için o
konumdan önceki elemana ulaşmak gerekir; önceki elemana ise sabit zamanda ulaşılamaz.** Bu
yüzden konum alarak ekleme ve silme yapan üye fonksiyonlar, işlem yapılacak yerden bir
önceki konumu alır ve adları `_after` ile biter. `insert_after(konum, x)` `x`'i
`konum`'dan sonraya ekler ve eklenen elemanı gösteren iteratörü döndürür;
`emplace_after(konum, ...)` elemanı `konum`'dan sonra doğrudan oluşturur ve onu gösteren
iteratörü döndürür. `insert_after`'ın birden çok eleman ekleyen biçimleri eklenen son
elemanı gösteren iteratörü, hiç eleman eklenmezse `konum`'u döndürür. `erase_after(konum)`
`konum`'dan sonraki elemanı siler ve silinenden sonraki elemanı gösteren iteratörü, böyle
bir eleman yoksa `end()`'i döndürür. `insert`, `emplace` ve `erase` üye fonksiyonları
yoktur.

`_after` fonksiyonlarıyla listenin başına eklemek ya da baştaki elemanı silmek için
**`before_begin()`** kullanılır: ilk elemandan önceki konumu temsil eden, artırıldığında
`begin()`'e eşit olan bir iteratör döndürür. Bu iteratöre `*` uygulamak tanımsız
davranıştır; elemana erişmek için değil, konum olarak kullanılır. Liste boşken de
`before_begin()` `end()`'e eşit değildir. `insert_after` ve `emplace_after`'a verilen
konum `before_begin()` ya da listenin bir elemanını gösteren bir iteratör olmalıdır;
`end()` verilemez. `erase_after(konum)` için `konum`'dan sonra bir eleman bulunmalıdır. Bu
koşullardan biri sağlanmazsa davranış tanımsızdır.

**Ekleme hiçbir iteratörü ve referansı geçersiz kılmaz; silme yalnızca silinen
elemanlarınkileri geçersiz kılar** (Kısım 23.6):

```cpp
std::forward_list<int> fl{1, 2, 3};
auto it = fl.begin();                    // 1 değerindeki elemanı gösterir

fl.insert_after(it, 9);                  // fl: 1 9 2 3
fl.insert_after(fl.before_begin(), 0);   // fl: 0 1 9 2 3
fl.erase_after(it);                      // fl: 0 1 2 3
fl.erase_after(fl.before_begin());       // fl: 1 2 3
*it = 5;                                 // it hâlâ geçerli; fl: 5 2 3
```

**`erase_after` ve `splice_after`'ın aralık alan biçimlerinde aralık iki uçtan da
açıktır.** `erase_after(konum, son)` `konum` ile `son` arasındaki elemanları siler;
`konum` ve `son` aralığa dahil değildir. Fonksiyon `son`'u döndürür. `konum` ile `son`
arası bu listede geçerli bir aralık olmalı (`son`, `konum`'dan sonra gelir) ve aradaki her
konumda bir eleman bulunmalıdır (`son` `end()` olabilir); değilse davranış tanımsızdır.
Örneğin `bulunan` `std::find`'ın döndürdüğü iteratörse ondan önceki bütün elemanlar
`fl.erase_after(fl.before_begin(), bulunan)` ile silinir.

Değeri bilinen bir elemanı silmek için o elemandan önceki konumu veren iteratör (ilk
eleman için `before_begin()`) gerekir. `std::find` bunu vermediği için liste iki
iteratörle dolaşılır; biri ötekinin bir adım gerisinden gelir. Değere eşit bütün
elemanları silmek için `remove` üye fonksiyonu (aşağıda) yeter; aşağıdaki örnek yalnızca
ilk eşleşeni siler:

```cpp
std::forward_list<int> fl{3, 1, 4, 1, 5};

auto onceki = fl.before_begin();
for (auto it = fl.begin(); it != fl.end(); ++onceki, ++it) {
    if (*it == 1) {
        fl.erase_after(onceki);          // fl: 3 4 1 5
        break;                           // it artık geçersiz; döngüden çıkılmalı
    }
}
```

`std::list`'in `sort`, `reverse`, `remove`, `remove_if`, `unique` ve `merge` üye
fonksiyonları `std::forward_list`'te de vardır ve aynı biçimde çalışır (Kısım 23.11);
`std::erase` ve `std::erase_if` de kullanılabilir. `splice`'ın karşılığı
`splice_after`'dır: `a.splice_after(konum, b)` `b`'nin bütün elemanlarını,
`a.splice_after(konum, b, i)` `i`'den sonraki elemanı,
`a.splice_after(konum, b, ilk, son)` `ilk` ile `son` arasındaki elemanları `a`'da
`konum`'dan sonraya aktarır ve `b`'den çıkarır. Elemanlar kopyalanmaz ve taşınmaz;
aktarılan elemanları gösteren iteratörler, referanslar ve göstericiler geçerli kalır, ama
artık `a`'nın elemanlarını gösterir. `konum` için `insert_after`'daki koşul geçerlidir.
`i`'den sonra `b`'de bir eleman bulunmalı, `ilk` ile `son` arası `b` içinde geçerli bir
aralık olmalıdır. Bütün elemanları aktaran biçimde `b`, `a`'nın kendisi olamaz; aralık
biçiminde `konum` aktarılan elemanlardan birini gösteremez. Bu koşullardan biri
sağlanmazsa davranış tanımsızdır.

```cpp
std::forward_list<int> x{1, 2, 3};
std::forward_list<int> y{10, 20};
auto it = x.begin();                     // 1 değerindeki elemanı gösterir

y.splice_after(y.before_begin(), x, x.before_begin());   // x: 2 3, y: 1 10 20
*it = 7;                                                 // it hâlâ geçerli; y: 7 10 20
y.splice_after(y.begin(), x);                            // x boş, y: 7 2 3 10 20
```
