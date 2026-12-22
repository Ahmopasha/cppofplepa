---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.21 Sıralı aralık algoritmaları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.21 Sıralı aralık algoritmaları

**Sıralı aralık algoritmaları, üzerinde çalıştıkları aralığın bir ölçüte göre sıralı
olduğunu varsayar; aralık algoritmanın istediği sırada değilse davranış tanımsızdır.**
Ölçüt verilmezse aralığın `<` ile, yani küçükten büyüğe sıralı olması gerekir. Aralık
başka bir ölçütle sıralandıysa (Kısım 23.20) aynı ölçüt algoritmaya da son argüman olarak
verilir. Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır.

**`std::binary_search`, aralıkta aranan değere eşdeğer bir eleman olup olmadığını
döndürür.** Arama `==` ile değil, ölçütle yapılır: ölçüte göre ne değerden önce ne de
değerden sonra gelen bir eleman aranan elemandır (eşdeğerlik: Kısım 23.13). Bu alt
bölümdeki arama algoritmaları **ikili arama** *(binary search)* türleridir: aralığın
sırasından yararlanır; karşılaştırma sayısı aralığın uzunluğunun logaritmasıyla artar.
Standardın asıl istediği, aralığın aranan değere göre bölümlenmiş olmasıdır (Kısım 23.20):
`std::lower_bound` için değerden önce gelen elemanlar başta, `std::upper_bound` için
değerden sonra gelenler sonda olmalıdır; `std::binary_search` ve `std::equal_range`
ikisini birden ister; bu iki algoritma için ayrıca ölçüt bir elemanı hem değerden önce hem
değerden sonra saymamalıdır. Katı zayıf sıralama koşulunu sağlayan bir ölçütle (Kısım
23.13) sıralı bir aralık bu koşulları her değer için sağlar:

```cpp
std::vector<int> v{1, 3, 5, 7, 9};
bool var  = std::binary_search(v.begin(), v.end(), 5);    // true
bool yok  = std::binary_search(v.begin(), v.end(), 6);    // false

auto kisa_once = [](const std::string& a, const std::string& b) {
    return a.size() < b.size() || (a.size() == b.size() && a < b);
};
std::vector<std::string> sehir{"van", "bolu", "sivas", "ordu", "rize"};
std::sort(sehir.begin(), sehir.end(), kisa_once);   // sehir: van bolu ordu rize sivas
bool bulundu = std::binary_search(sehir.begin(), sehir.end(),
                                  std::string{"rize"}, kisa_once);   // true
```

**`std::lower_bound`, `std::upper_bound` ve `std::equal_range`, `std::set`'in aynı adlı
üye fonksiyonları gibi çalışır (Kısım 23.13), ama ileri iteratör sunan her sıralı aralıkta
kullanılabilir.** `std::lower_bound` ölçüte göre değerden önce gelmeyen ilk elemanı,
`std::upper_bound` değerden sonra gelen ilk elemanı gösteren iteratörü döndürür; böyle bir
eleman yoksa aralığın sonunu döndürür. `std::equal_range` bu iki iteratörü bir `std::pair`
olarak döndürür; aradaki elemanlar değere eşdeğer olanlardır, eşdeğer eleman yoksa iki
iteratör eşittir. Bu yüzden `std::distance` (Kısım 23.2) ile eşdeğer elemanlar
sayılabilir. `std::lower_bound`'un döndürdüğü konum, değerin sıralamayı bozmadan
eklenebileceği ilk konumdur; vektörün `insert` fonksiyonuyla (Kısım 23.8) birlikte
kullanılınca aralık sıralı kalır; bloğun son satırı, ilk örnekteki sıralı `sehir`'e
`kisa_once` ile ekleme yapar:

```cpp
std::vector<int> s{2, 3, 3, 5, 7, 7, 7, 8};

auto alt = std::lower_bound(s.begin(), s.end(), 7);         // ilk 7'yi gösterir
auto ust = std::upper_bound(s.begin(), s.end(), 7);         // 8'i gösterir
auto n = std::distance(alt, ust);                           // 3
auto [ilk, son] = std::equal_range(s.begin(), s.end(), 4);  // ilk == son, 5'i gösterir
auto [ilk3, son3] = std::equal_range(s.begin(), s.end(), 3);  // iki 3'ü kapsar

s.insert(std::lower_bound(s.begin(), s.end(), 6), 6);       // s: 2 3 3 5 6 7 7 7 8
sehir.insert(std::lower_bound(sehir.begin(), sehir.end(), std::string{"mus"}, kisa_once),
             "mus");   // sehir: mus van bolu ordu rize sivas
```

Dört arama algoritması da en az ileri iteratör ister; iteratör rastgele erişimli değilse
iteratörün ilerletildiği adım sayısı aralığın uzunluğuyla orantılı olur. `std::set`,
`std::multiset`, `std::map` ve `std::multimap` için kabın aynı adlı üye fonksiyonlarını,
varlık sorgusu için de üye `contains`'i ya da `find`'ı seçin (Kısım 23.13).

**`std::set_union`, `std::set_intersection`, `std::set_difference` ve
`std::set_symmetric_difference`, sıralı iki aralığın birleşimini, kesişimini, farkını ve
simetrik farkını bir hedefe yazar.** İki aralık da aynı ölçüte göre sıralı olmalıdır;
hedefe yazılan elemanlar da sıralıdır. Hedef, Kısım 23.19'daki gibi yalnızca başlangıcıyla
verilir ve hedefte yazılacak elemanlara yer olması çağıranın sorumluluğudur; algoritma
yazdığı son elemandan sonraki konumu döndürür. Hedefe yazılan aralık iki kaynak aralıkla
da çakışmamalıdır; çakışırsa davranış tanımsızdır. Fark birinci aralıkta olup ikincide
olmayan elemanlardır; simetrik fark iki aralıktan yalnızca birinde olan elemanlardır. Bir
aralıkta birbirine eşdeğer birden çok eleman bulunabilir; o zaman bu tanımlar eleman
sayısıyla uygulanır: eşdeğer elemanlar birinci aralıkta `m`, ikincide `n` tane ise sonuçta
birleşimde `m` ile `n`'nin büyüğü kadar, kesişimde küçüğü kadar, farkta `m - n` kadar
(negatifse hiç), simetrik farkta `|m - n|` kadar bulunur:

```cpp
std::vector<int> a{1, 2, 2, 3, 5};
std::vector<int> b{2, 3, 4};
std::vector<int> bir, kes, fark, sim;

/*
 * bir: 1 2 2 3 4 5, kes: 2 3, fark: 1 2 5, sim: 1 2 4 5
 */
std::set_union(a.begin(), a.end(), b.begin(), b.end(), std::back_inserter(bir));
std::set_intersection(a.begin(), a.end(), b.begin(), b.end(), std::back_inserter(kes));
std::set_difference(a.begin(), a.end(), b.begin(), b.end(), std::back_inserter(fark));
std::set_symmetric_difference(a.begin(), a.end(), b.begin(), b.end(),
                              std::back_inserter(sim));
```

`std::set`'in elemanları ölçüte göre sıralı olduğu için aynı ölçütle sıralı iki
`std::set`'in iteratörleri de bu algoritmalara kaynak aralık olarak verilebilir. Sıralı
iki listenin bütün elemanlarını, eşdeğer olanları atmadan tek sıralı listede toplamak için
listenin `merge` fonksiyonu Kısım 23.11'de anlatıldı.

**`std::next_permutation` aralığın elemanlarını bir sonraki permütasyona (sıralanışa)
dizer.** Permütasyonlar sözlük sırasına göre sıralanmış kabul edilir (Kısım 23.18). Bir
sonraki permütasyon varsa algoritma `true` döndürür. Aralık son permütasyondaysa, yani
ölçüte göre tersten sıralıysa, onu ilk permütasyona, yani ölçüte göre sıralı hâle getirir
ve `false` döndürür. Ölçüt verilmezse bu, `<` ile küçükten büyüğe sıradır. Algoritma
sıralı aralık istemez; ama bütün permütasyonları dolaşmak için aralık önce, algoritmaya
verilecek ölçütle sıralanır. Aralıkta eşdeğer elemanlar varsa yalnızca ölçüte göre
birbirinden farklı permütasyonlar dolaşılır; eşdeğer elemanların yer değiştirmesi ayrı bir
permütasyon sayılmaz. Aşağıdaki `do`-`while` döngüsü (koşul sonda olduğu için
başlangıçtaki permütasyon da işlenir), bir fonksiyonu aynı elemanların bütün
permütasyonlarıyla denemek için de kullanılabilir. `std::next_permutation` çift yönlü
iteratör ister ve bir sıralama ölçütü de alabilir; aşağıdaki ikinci döngü, alt bölümün ilk
kod bloğundaki `kisa_once` ölçütünü kullanır:

```cpp
std::vector<int> d{1, 2, 3};
int sayac = 0;
/*
 * d sırasıyla: 1 2 3, 1 3 2, 2 1 3, 2 3 1, 3 1 2, 3 2 1
 */
do {
    ++sayac;
} while (std::next_permutation(d.begin(), d.end()));  // sayac == 6; d yeniden 1 2 3

std::vector<std::string> u{"ab", "c", "def"};
std::sort(u.begin(), u.end(), kisa_once);                 // u: c ab def
sayac = 0;
do {
    ++sayac;
} while (std::next_permutation(u.begin(), u.end(), kisa_once));   // sayac == 6
```

Son döngüde ölçüt verilmeseydi, `c ab def` `<` sırasına göre ilk permütasyon olmadığı için
yalnızca 4 permütasyon dolaşılırdı.
