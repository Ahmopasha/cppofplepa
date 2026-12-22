---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.20 Konumlandıran ve sıralama algoritmaları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.20 Konumlandıran ve sıralama algoritmaları

**Konumlandıran algoritmalar elemanlara yeni değer katmaz, onları aralığın içinde yeniden
dizer: tersine çevirir, sıralar ya da bir koşula göre iki gruba ayırır.** Elemanlar takas
edilerek ya da taşınarak yer değiştirir; aralıkta aynı elemanlar kalır, yalnızca sıraları
değişir. Adı `_copy` ile biten sürümler kaynağı değiştirmez, sonucu bir hedefe yazar
(Kısım 23.19). Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır.

Algoritmaların istediği iteratör kategorisi farklıdır (Kısım 23.2): `std::reverse` ve
`std::stable_partition` çift yönlü; `std::sort`, `std::stable_sort`, `std::partial_sort`
ve `std::nth_element` rastgele erişimli iteratör ister; `std::partition` ileri iteratörle
yetinir; `std::reverse_copy` kaynakta çift yönlü, hedefte çıktı; `std::partial_sort_copy`
kaynakta girdi, hedefte rastgele erişimli iteratör ister; `std::is_sorted` ve
`std::is_sorted_until` ileri, `std::is_partitioned` girdi iteratörüyle yetinir. Bu yüzden
`std::reverse` `std::list` ile kullanılabilir, `std::sort` kullanılamaz; liste kendi
`sort` üye fonksiyonunu sunar (Kısım 23.11).

**`std::reverse` aralığın elemanlarını ters sıraya dizer ve bir şey döndürmez;
`std::reverse_copy` kaynağı değiştirmeden elemanları ters sırayla hedefe yazar ve hedefe
yazdığı son elemandan sonraki konumu döndürür.** Kaynak aralık ile hedefte yazılacak
aralık çakışmamalıdır; çakışırsa davranış tanımsızdır. Bir `std::string`'in elemanları da
`begin()` ve `end()` ile bir aralık olarak verilebilir:

```cpp
std::vector<int> v{1, 2, 3, 4, 5};
std::reverse(v.begin(), v.end());                      // v: 5 4 3 2 1

std::vector<std::string> ad{"ali", "veli"};
std::reverse(ad.begin(), ad.end());                    // ad: veli ali
for (auto& s : ad)
    std::reverse(s.begin(), s.end());                  // ad: ilev ila

std::vector<int> t;
std::reverse_copy(v.begin(), v.end(), std::back_inserter(t));  // t: 1 2 3 4 5
```

**`std::sort` aralığı sıralar; ölçüt verilmezse elemanlar `<` ile karşılaştırılır ve
küçükten büyüğe dizilir.** Bu biçimde sınıf türünden elemanları sıralamak için elemanlar
`<` ile karşılaştırılabilmelidir. Sıralama ölçütü son argüman olarak bir çağrılabilir
olarak da verilebilir: bu çağrılabilir iki eleman alır ve birincisi ikincisinden önce
gelmeliyse `true` döndürür. Büyükten küçüğe sıralamak için eleman türüne uyan
`std::greater` (buradaki `int` elemanlar için `std::greater<int>{}`, Kısım 23.13) verilir
ya da aralık ters iteratörlerle (`s.rbegin()`, `s.rend()`) belirtilir (Kısım 23.2). Ölçüt
kendi kuralımızı da anlatabilir; örnekteki lambda ifadesi sözcükleri önce `size()`
değerine, bu eşitse `std::string`'in `<` operatörüne göre karşılaştırır:

```cpp
std::vector<int> s{5, 1, 4, 2, 3};
std::sort(s.begin(), s.end());                         // s: 1 2 3 4 5
std::sort(s.begin(), s.end(), std::greater<int>{});    // s: 5 4 3 2 1

std::vector<std::string> sz{"elma", "ay", "kiraz", "at"};
std::sort(sz.begin(), sz.end(), [](const std::string& a, const std::string& b) {
    return a.size() < b.size() || (a.size() == b.size() && a < b);
});                                                    // sz: at ay elma kiraz
```

Ölçüt, `std::set`'in ölçütü gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13); bu,
bu alt bölümde sıralama ölçütü alan bütün algoritmalar için geçerlidir. Ölçüt
verilmediğinde kullanılan `<` de bu koşulu sağlamalıdır. Ölçüt bu koşulu sağlamazsa
davranış tanımsızdır. Ölçüte göre hiçbiri ötekinden önce gelmeyen iki eleman eşdeğerdir
(Kısım 23.13).

**`std::stable_sort` da sıralar, ama eşdeğer elemanların kendi aralarındaki sırasını
korur.** Böyle bir sıralamaya **kararlı** *(stable)* sıralama denir. `std::sort` bu sırayı
korumayı garanti etmez. Önce ikincil anahtara (ad) göre sıralayıp sonra birincil anahtara
(yaş) göre kararlı sıralamak, aynı yaştakileri ad sırasında bırakır. Aşağıda yaşı aynı
olan kişiler, `std::stable_sort` çağrısından önceki, yani ad sırasındaki yerleriyle kalır:

```cpp
struct Kisi { std::string ad; int yas; };
std::vector<Kisi> k{{"naz", 25}, {"can", 30}, {"ece", 25}, {"ali", 30}};
/*
 * std::sort sonrası k: ali 30, can 30, ece 25, naz 25
 */
std::sort(k.begin(), k.end(),
          [](const Kisi& a, const Kisi& b) { return a.ad < b.ad; });
/*
 * std::stable_sort sonrası k: ece 25, naz 25, ali 30, can 30
 */
std::stable_sort(k.begin(), k.end(),
                 [](const Kisi& a, const Kisi& b) { return a.yas < b.yas; });
```

**Bütün aralığın sıralanması gerekmiyorsa `std::partial_sort`, onun hedefe yazan sürümü
`std::partial_sort_copy` ve `std::nth_element` kullanılabilir.** `std::partial_sort` üç
iteratör alır: `first`, `middle`, `last`. Aralık sıralansaydı başta olacak `middle -
first` elemanı sıralı olarak `[first, middle)` aralığına (`middle` dahil değil)
yerleştirir; geri kalan elemanlar belirtilmemiş bir sırada kalır. Örneğin binlerce
öğrenciden en iyi onunu bulmak için hepsini sıralamak gerekmez. Bu üç algoritma da
`std::sort` gibi son argüman olarak bir sıralama ölçütü alabilir; en iyi onu bulmak için
ölçüt, notu yüksek olanı önce getirmelidir. `std::partial_sort_copy` kaynağı değiştirmez:
kaynak sıralansaydı başta olacak elemanlardan hedefe sığacak kadarını sıralı olarak yazar
ve yazılan son elemandan sonraki konumu döndürür. Hedef aralık burada iki iteratörle
verilir. `std::nth_element` de üç iteratör alır: `first`, `nth`, `last`. Çağrıdan sonra,
`nth` aralığın sonu değilse, gösterdiği konumda, aralık sıralansaydı orada olacak eleman
bulunur; o konumun önündeki elemanların hiçbiri, o konumdaki ve arkasındaki elemanlardan
sonra gelmez; iki tarafın kendi içinde sıralı olması ise garanti edilmez. `nth` aralığın
ortasını gösterdiğinde bu, tek sayıda elemanı olan bir aralığın ortancasını (medyanını)
bulmanın kısa yoludur:

```cpp
std::vector<int> p{7, 2, 9, 4, 1, 8, 3};
std::partial_sort(p.begin(), p.begin() + 3, p.end());  // p'nin ilk üç elemanı: 1 2 3

std::vector<int> q{7, 2, 9, 4, 1, 8, 3};
std::vector<int> en_kucuk(3);
std::partial_sort_copy(q.begin(), q.end(),
                       en_kucuk.begin(), en_kucuk.end());  // en_kucuk: 1 2 3

std::nth_element(q.begin(), q.begin() + 3, q.end());   // q[3] == 4, ortanca
```

**`std::partition` aralığı yükleme göre bölümler: yüklemi sağlayan elemanlar öne,
sağlamayanlar arkaya geçer.** Böyle iki gruba ayırmaya **bölümleme** *(partitioning)*
denir. Algoritma ikinci grubun ilk elemanını gösteren iteratörü döndürür; buna **bölme
noktası** *(partition point)* denir. Dönen iteratör birinci grubun sonu ve ikinci grubun
başıdır. Yüklemi sağlayan eleman yoksa bölme noktası aralığın başı, hepsi sağlıyorsa
aralığın sonudur. `std::partition` grupların içindeki sırayı korumayı garanti etmez;
`std::stable_partition` iki grupta da elemanların kendi aralarındaki sırasını korur:

```cpp
std::vector<int> b{1, 2, 3, 4, 5, 6, 7, 8};
auto cift = [](int x) { return x % 2 == 0; };

auto nokta = std::stable_partition(b.begin(), b.end(), cift);  // b: 2 4 6 8 1 3 5 7
for (auto it = b.begin(); it != nokta; ++it)
    std::cout << *it << ' ';                                   // 2 4 6 8
for (auto it = nokta; it != b.end(); ++it)
    std::cout << *it << ' ';                                   // 1 3 5 7

std::vector<int> c{1, 2, 3, 4, 5, 6, 7, 8};
auto n2 = std::partition(c.begin(), c.end(), cift);  // n2 - c.begin() == 4
```

**Üç algoritma aralığı değiştirmez, yalnızca sınar.** `std::is_sorted` aralık sıralıysa
`true` döndürür. `std::is_sorted_until` aralığın baştan itibaren sıralı olan en uzun alt
aralığının sonunu, yani sırayı bozan ilk elemanı gösteren iteratörü döndürür; aralığın
tamamı sıralıysa aralığın sonunu döndürür. İkisi de bir sıralama ölçütü alabilir.
`std::is_partitioned` aralık verilen yükleme göre bölümlenmişse `true` döndürür:

```cpp
std::vector<int> w{1, 3, 5, 4, 6};
bool sirali  = std::is_sorted(w.begin(), w.end());              // false
auto bozan   = std::is_sorted_until(w.begin(), w.end());        // 4'ü gösterir
bool bolunmus = std::is_partitioned(b.begin(), b.end(), cift);  // true
```
