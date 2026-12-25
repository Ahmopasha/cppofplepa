---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.18 Salt okuyan algoritmalar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.18 Salt okuyan algoritmalar

**Salt okuyan algoritmalar bir aralıktaki elemanları arar, sayar, sınar ya da
karşılaştırır; aralığa kendileri değer yazmaz.** Bu alt bölümdeki algoritmalar
`<algorithm>` başlık dosyasındadır. Aralık, Kısım 23.7'deki gibi bir iteratör çiftiyle
verilir. Bu alt bölümdeki aralık alan algoritmalar, iteratör veren her kapla ve diziyle
(`std::begin(a)`, `std::end(a)`) çalışır; başka algoritmalar daha güçlü bir iteratör
kategorisi isteyebilir (Kısım 23.2).

İsmi `_if` ile biten algoritmalar bir **yüklem** *(predicate)* alır: bir eleman
verildiğinde sonucu `bool`'a dönüşen bir çağrılabilir. `std::find_if` ve `std::count_if`,
`std::find` ile `std::count`'un aradığı değer yerine bir yüklem alır. Yüklem bir fonksiyon
ya da bir lambda ifadesi (Kısım 24) olabilir. Yüklem elemanı değiştirmemeli ve aldığı
eleman üzerinden `const` olmayan bir fonksiyon çağırmamalıdır.

**`std::find` aranan değere eşit ilk elemanı, `std::find_if` yüklemi sağlayan ilk elemanı
gösteren iteratörü döndürür; böyle bir eleman yoksa aralığın sonunu (`last`) döndürür.**
`std::count` aranan değere eşit, `std::count_if` yüklemi sağlayan elemanların sayısını
döndürür; sayının türü iteratörün `difference_type`'ıdır (Kısım 23.17).

```cpp
std::vector<int> v{3, 8, 5, 8, 2};
auto tek = [](int x) { return x % 2 != 0; };

auto it = std::find(v.begin(), v.end(), 8);        // v[1]'i gösterir
auto yok = std::find(v.begin(), v.end(), 7);       // v.end()
auto ilk = std::find_if(v.begin(), v.end(), tek);  // v[0]'ı gösterir
auto n = std::count(v.begin(), v.end(), 8);        // 2
auto m = std::count_if(v.begin(), v.end(), tek);   // 2
```

`std::find` elemanları baştan başlayarak tek tek aranan değerle `==` ile karşılaştırır.
Aranan değere eşit son eleman, ters iteratörlerle bulunabilir (Kısım 23.2). Birleşik
kaplarda kabın `find` üye fonksiyonu ölçüte göre arar ve elemanları tek tek dolaşmaz
(Kısım 23.13).

**`std::all_of` bütün elemanlar yüklemi sağlıyorsa, `std::any_of` en az bir eleman
sağlıyorsa, `std::none_of` hiçbir eleman sağlamıyorsa `true` döndürür.** Boş aralıkta
`std::all_of` ve `std::none_of` `true`, `std::any_of` `false` döndürür: sağlamayan eleman
da sağlayan eleman da yoktur.

```cpp
int a[]{2, 4, 7};
std::vector<int> bos;
auto cift = [](int x) { return x % 2 == 0; };

bool b1 = std::all_of(std::begin(a), std::end(a), cift);   // false
bool b2 = std::any_of(std::begin(a), std::end(a), cift);   // true
bool b3 = std::none_of(std::begin(a), std::end(a), cift);  // false
bool b4 = std::all_of(bos.begin(), bos.end(), cift);       // true
bool b5 = std::any_of(bos.begin(), bos.end(), cift);       // false
bool b6 = std::none_of(bos.begin(), bos.end(), cift);      // true
```

**`std::for_each`, aldığı çağrılabiliri aralıktaki her elemana baştan sona sırayla uygular
ve çağrılabiliri döndürür.** Çağrılabilirin geri dönüş değeri kullanılmaz. Standart,
`std::for_each`'i değiştirmeyen işlemler *(non-modifying sequence operations)* arasında
sayar; ama iteratör elemanı değiştirmeye izin veriyorsa, çağrılabilir elemanı
referansla alıp değiştirebilir:

```cpp
std::vector<int> w{1, 2, 3};
std::for_each(w.begin(), w.end(), [](int& x) { x *= 10; });   // w: 10 20 30
```

**`std::lexicographical_compare`, birinci aralık sözlük sırasına göre ikinciden küçükse
`true` döndürür.** Eleman sayıları aynı ve karşılıklı elemanlar eşdeğerse iki aralık da
ötekinden küçük değildir. Biri ötekinin baş kısmıysa kısa olan küçüktür; öyle değilse
sonucu, eşdeğer olmayan ilk karşılıklı eleman çifti belirler. Boş aralık, boş olmayan her
aralıktan küçüktür. `std::lexicographical_compare` da son argüman olarak bir ölçüt
alabilir. Kısım 23.8'deki vektör karşılaştırması da sözlük sırasıyla yapılır; ama
vektörlerin karşılaştırma operatörleri aynı türden iki vektör ister, algoritma ise
farklı kapların aralıklarını karşılaştırabilir:

```cpp
std::vector<int> x{1, 2, 3, 4};
std::vector<int> y{1, 2, 5};
std::list<int> z{1, 2, 3};

bool k1 = std::lexicographical_compare(x.begin(), x.end(), y.begin(), y.end());  // true
bool k2 = std::lexicographical_compare(z.begin(), z.end(), x.begin(), x.end());  // true
```

**`std::min_element` en küçük, `std::max_element` en büyük elemanı gösteren iteratörü
döndürür; `std::minmax_element` ikisini bir `std::pair` içinde döndürür.** Aralık boşsa
`std::min_element` ve `std::max_element` `last`'i döndürür. `std::minmax_element` ise
ikisi de `last` olan bir çift döndürür. En küçük ya da en büyük değere eşdeğer birden çok
eleman varsa `std::min_element` ve `std::max_element` bunların ilkini gösterir;
`std::minmax_element` ise en küçüklerin ilkini, en büyüklerin sonuncusunu gösterir.
Karşılaştırma varsayılan olarak `<` ile yapılır; son argüman olarak bir ölçüt verilebilir.
Bu alt bölümde ölçüt alan her fonksiyonda ölçüt, `std::set`'teki gibi bir katı zayıf
sıralama oluşturmalıdır (Kısım 23.13). Ölçüt algoritmaya bir nesne olarak geçilir; örneğin
`std::greater<int>{}` ile `std::max_element` en küçük elemanı gösterir.

```cpp
std::vector<int> s{4, 9, 1, 9, 1};

auto en_kucuk = std::min_element(s.begin(), s.end());   // s[2]'yi gösterir
auto en_buyuk = std::max_element(s.begin(), s.end());   // s[1]'i gösterir
auto [k, b] = std::minmax_element(s.begin(), s.end());  // k: s[2], b: s[3]
auto ters = std::max_element(s.begin(), s.end(), std::greater<int>{}); // s[2]'yi gösterir
```

`std::minmax_element`'in sonucu burada yapısal bağlamayla (Kısım 4.7) iki iteratöre
ayrılıyor: çiftin `first` üyesi en küçük, `second` üyesi en büyük elemanı gösterir; `k`
ve `b` bu sırayla bağlanır.

**`std::min` ve `std::max` iki değerden küçüğüne ve büyüğüne `const` referans döndürür;
değerler eşdeğerse birinci argümanı döndürür.**

```cpp
int i = 10, j = 10;
const int& r = std::max(i, j);   // r, i'ye bağlanır
i = 11;                          // r: 11
```

Değerler bir ilk değer listesiyle verilirse en küçük ya da en büyük değerin bir kopyası
döndürülür: `std::min({3, 7, 5})` 3, `std::max({3, 7, 5})` 7. En küçük ya da en büyük
değere eşdeğer birden çok değer varsa en soldakinin kopyası döndürülür. Liste boş
olmamalıdır; boşsa davranış tanımsızdır. İki biçimde de son argüman olarak bir ölçüt
verilebilir.

**`std::clamp(v, lo, hi)`, `v` `lo`'dan küçükse `lo`'yu, `hi` `v`'den küçükse `hi`'yi,
öyle değilse `v`'yi döndürür (C++17).** `hi`'nin `lo`'dan küçük olmaması gerekir; bu koşul
sağlanmazsa davranış tanımsızdır. `std::clamp(0, 5, 45)` 5, `std::clamp(31, 5, 45)` 31,
`std::clamp(100, 5, 45)` 45 döndürür. İki değer alan `std::min` ve `std::max` gibi
`std::clamp` da `const` referans döndürür ve bir ölçüt alabilir; ölçüt verilirse
karşılaştırmalar da bu koşul da (`hi`'nin `lo`'dan küçük olmaması) o ölçüte göre
anlaşılır.

> Argümanlardan biri geçici bir nesneyse (`std::max(i, 20)`, `std::clamp(0, 5, 45)`)
> sonucu referansa bağlamayın: geçici nesne tam ifadenin sonunda yok olur; referans
> döndüren bir çağrı aracılığıyla yapılan bağlanma ömrü uzatmaz (Kısım 8.3). Ona bağlanan
> referans *dangling reference* olur ve kullanımı tanımsız davranıştır. Sonucu bir
> değişkene kopyalayın: `int c = std::clamp(0, 5, 45);`
