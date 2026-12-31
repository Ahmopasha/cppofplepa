---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.19 Değiştiren algoritmalar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.19 Değiştiren algoritmalar

**Değiştiren algoritmalar bir aralıktaki elemanlara yeni değer yazar: aralığın kendisine,
ayrı bir hedef aralığa ya da (`std::swap_ranges` gibi) ikisine birden.** Bu alt bölümdeki
algoritmalar `<algorithm>` başlık dosyasındadır. Kısım 23.7'de dönüştürme grubunda sayılan
`std::copy`, `std::transform` ve `std::replace` de bu gruptadır. Algoritmalar kabın
kendisini görmez, yalnızca iteratörleri görür; bu yüzden kendileri kaba eleman ekleyemez,
kaptan eleman silemez, kabın boyutunu değiştiremez (Kısım 23.7). Aynı nedenle kaynak ve
hedef farklı türden kaplar da olabilir, örneğin bir `std::vector`'den bir `std::list`'e
kopyalanabilir.

**Ayrı bir hedefe yazan algoritmaların çoğunda kaynak aralık önce, hedef aralığın yalnızca
başlangıcı sonra verilir.** Bu algoritmalar hedefe yazdıkları son elemandan sonraki konumu
gösteren iteratörü döndürür; hedef bir kabın iteratörüyse bu iteratör, hedefin
başlangıcıyla birlikte yazılan aralığı belirtir. Hedefte yazılacak bütün elemanlara yer
olması çağıranın sorumluluğudur. Algoritma hedefin sonunu bilmez; yer yetmezse geçersiz
bir aralığa yazılır ve davranış tanımsızdır:

```cpp
std::vector<int> v{1, 2, 3, 4, 5};
std::vector<int> h(5);
auto son = std::copy(v.begin(), v.end(), h.begin());   // h: 1 2 3 4 5; son == h.end()

std::vector<int> bos;
std::copy(v.begin(), v.end(), bos.begin());            // tanımsız davranış
```

Boş bir kapta `begin()` ile `end()` aynı konumu gösterir ve bu konumda eleman yoktur.
Hedef kabın büyümesi isteniyorsa hedef olarak bir **ekleme iteratörü** *(insert iterator)*
verilir: `std::back_inserter(e)` (`<iterator>` başlık dosyası), kendisine yapılan her
yazmayı `e.push_back` çağrısına çevirir (ayrıntısı Cilt II Kısım 4.12):

```cpp
std::vector<int> e;
std::copy(v.begin(), v.end(), std::back_inserter(e));  // e: 1 2 3 4 5
```

`std::copy` gibi algoritmalar kaynaktan yalnızca bir girdi iteratörü, hedeften yalnızca
bir çıktı iteratörü ister (Kısım 23.2); ekleme iteratörünün hedef olarak verilebilmesi
bundandır.

**`std::copy` kaynak aralığı hedefe kopyalar; `std::copy_if` yalnızca yüklemi (Kısım
23.18) sağlayan elemanları kopyalar.** `std::copy_if`'in kaç eleman yazacağı önceden
bilinmez; hedef bir kabın iteratörüyse dönen iteratör, yazılan aralığın sonunu gösterir:

```cpp
std::vector<int> t(5);
auto t_son = std::copy_if(v.begin(), v.end(), t.begin(),
                          [](int x) { return x % 2 == 0; });   // t: 2 4 0 0 0

for (auto it = t.begin(); it != t_son; ++it)
    std::cout << *it << ' ';                                   // 2 4
```

**`std::transform` her elemana bir çağrılabiliri uygular ve sonucunu hedefe yazar.**
Birinci biçim tek aralık ve tek parametreli bir çağrılabilir alır. İkinci biçim iki
aralığın karşılıklı elemanlarını iki parametreli bir çağrılabilire verir; ikinci aralığın
yalnızca başlangıcı verilir ve en az birinci aralık kadar eleman içermesi gerekir. Hedef,
kaynak aralıklardan birinin başlangıcı olabilir; o zaman sonuçlar kaynağın üzerine
yazılır:

```cpp
std::vector<int> a{1, 2, 3};
std::vector<int> b{10, 20, 30};
std::vector<int> c(3);

std::transform(a.begin(), a.end(), c.begin(), [](int x) { return x * x; });  // c: 1 4 9
std::transform(a.begin(), a.end(), b.begin(), c.begin(),
               [](int x, int y) { return x + y; });                // c: 11 22 33
std::transform(a.begin(), a.end(), a.begin(), [](int x) { return -x; });  // a: -1 -2 -3
```

**`std::replace`, aralıkta belirli bir değere eşit elemanların yerine yeni bir değer
yazar.** Bir şey döndürmez.

```cpp
std::vector<int> r{1, 0, 2, 0, 3};
std::replace(r.begin(), r.end(), 0, 9);                // r: 1 9 2 9 3
```

**`std::remove_if`, yüklemi sağlayan elemanları `std::remove` gibi mantıksal olarak siler;
`std::unique`, ardışık eşit elemanlardan yalnızca ilkini bırakır.** İkisi de kalan
elemanları aralığın başına toplar ve yeni mantıksal sonu döndürür; kabın boyutu değişmez.
İkisinde de mantıksal sondan itibaren elemanların değerine güvenilmez (Kısım 23.7);
`std::unique`'in tekrarları oraya topladığı varsayılamaz. `std::remove_if` kalan
elemanların sırasını korur. Gerçek silme Kısım 23.7'deki *remove-erase* deyimiyle yapılır.
`std::unique` elemanları `==` ile karşılaştırır; son argüman olarak `==`'nin yerini tutan
iki parametreli bir yüklem de alabilir; bu, Kısım 23.18'deki yüklemin iki elemanı birlikte
alan biçimidir. Karşılaştırma (`==` ya da verilen yüklem) eşitlik gibi davranmalıdır;
örneğin `<` ile karşılaştıran bir yüklem verilirse kod derlenir ama davranış tanımsızdır.
Yalnızca yan yana duran eşit elemanları teke indirdiği için aralıkta başka yerde aynı
değer kalabilir:

```cpp
std::vector<int> d{1, 2, 3, 4, 5, 6};
d.erase(std::remove_if(d.begin(), d.end(), [](int x) { return x % 2 == 0; }),
        d.end());                                      // d: 1 3 5

std::vector<int> u{1, 1, 2, 2, 2, 1, 3, 3};
u.erase(std::unique(u.begin(), u.end()), u.end());     // u: 1 2 1 3
```

**Yerinde çalışan bazı algoritmaların, kaynağı değiştirmeden sonucu hedefe yazan bir
sürümü de vardır; bu sürümün adı `_copy` ile biter.** `std::remove_copy` belirli bir
değere eşit olmayan elemanları kopyalar; `std::replace_copy` bütün elemanları kopyalar,
eski değere eşit olanların yerine yeni değeri yazar. Değer yerine tek parametreli bir
yüklem alan biçimlerde `_if` son eki `_copy`'nin arkasına gelir: `std::remove_copy_if`
yüklemi sağlamayan elemanları kopyalar.

```cpp
std::vector<int> k{1, 0, 2, 0, 3};
std::vector<int> k2;
std::vector<int> k3(5);
std::vector<int> k4;

std::remove_copy(k.begin(), k.end(), std::back_inserter(k2), 0);   // k2: 1 2 3
std::replace_copy(k.begin(), k.end(), k3.begin(), 0, 9);           // k3: 1 9 2 9 3
std::remove_copy_if(k.begin(), k.end(), std::back_inserter(k4),
                    [](int x) { return x > 1; });                  // k4: 1 0 0
```

**`std::swap_ranges`, iki aralığın karşılıklı elemanlarını takas eder.** İkinci aralığın
yalnızca başlangıcı verilir; takas edilen eleman sayısını birinci aralık belirler; ikinci
aralıkta en az bu kadar eleman olmalıdır. İkinci aralıkta takas edilen son elemandan
sonraki konumu döndürür. Elemanları tek tek takas eder; aynı türden iki vektörün bütün
içeriği ise `swap` üye fonksiyonuyla elemanlara dokunmadan sabit zamanda değiştirilir
(Kısım 23.8).

```cpp
std::vector<int> s1{1, 2, 3};
std::list<int> s2{7, 8, 9, 10};
/*
 * s1: 7 8 9, s2: 1 2 3 10
 * it, 10'u gösterir
 */
auto it = std::swap_ranges(s1.begin(), s1.end(), s2.begin());
```

**`std::generate`, parametresiz bir çağrılabiliri art arda çağırır ve sonuçları aralığın
elemanlarına yazar; `std::generate_n` aynı işi bir başlangıçtan itibaren verilen sayıda
eleman için yapar.** `std::generate` bir şey döndürmez; `std::generate_n` yazılan son
elemandan sonraki konumu döndürür. Aşağıdaki lambda ifadesi dışarıdaki `n`'yi referansla
yakalıyor (Kısım 24.3), bu yüzden her çağrı bir sonraki değeri üretir:

```cpp
int n = 0;
std::vector<int> g(5);
std::generate(g.begin(), g.end(), [&n] { return n += 10; });  // g: 10 20 30 40 50

std::vector<int> g2;
std::generate_n(std::back_inserter(g2), 3, [&n] { return n += 10; });  // g2: 60 70 80
```

**Üç iteratör alan `std::move` algoritması, kaynak elemanları hedefe kopyalamak yerine
taşır (Kısım 13.7).** Tek argüman alan `std::move` ile aynı adı taşır ama ayrı bir
fonksiyondur; argüman sayısından ayırt edilir. Taşımadan sonra kaynak aralıktaki elemanlar
kaynağı devralınmış durumdadır: standart kütüphane türleri için bu, aksi belirtilmedikçe,
geçerli ama belirtilmemiş bir durumdur. Böyle bir elemana yeni değer atanabilir, ama
değerine güvenilmez (ayrıntısı Cilt II Kısım 2.5).

```cpp
std::vector<std::string> ks{"ali", "veli", "ayse"};
std::vector<std::string> hs(3);
std::move(ks.begin(), ks.end(), hs.begin());           // hs: ali veli ayse
ks[0] = "yeni";                                        // geçerli
```

**`std::copy`, `std::move` ve bunların sondan başa yazan biçimlerinde kaynak ve hedef aynı
kapta çakışabilir; o zaman yazma yönü önemlidir.** `std::copy` ve `std::move` baştan sona
yazar: hedefin başlangıcı kaynak aralığın içinde olmamalıdır. Elemanları sola, yani
kaynağın başından önceye kaydırmak bu yüzden güvenlidir. Kaynakla çakışacak biçimde sağa
kaydırmak bu koşulu bozar: baştan yazma henüz okunmamış kaynak elemanlarını ezebilir.
`std::copy_backward` ve `std::move_backward` sondan başa yazar (bu iki algoritma çift
yönlü iteratör ister) ve hedefin başlangıcı yerine sonunu alır: hedefin sonu, kaynağın
başlangıcından sonra ve kaynağın sonu dahil, ona kadarki bir konumda olmamalıdır. Kaynakla
çakışan sağa kaydırma bu yüzden bu iki algoritmayla yapılır. Bu iki algoritma hedefe
yazılan aralığın başlangıcını döndürür. Bu alt bölümdeki `_copy` ve `_copy_if`
algoritmalarında (`std::remove_copy`, `std::replace_copy`, `std::remove_copy_if`) ve
`std::copy_if`'te hedefin başlangıcından itibaren kaynak kadar uzun bölüm kaynakla
çakışmamalıdır; `std::swap_ranges`'te takas edilen iki aralık birbiriyle çakışmamalıdır.
Bu koşullardan biri bozulursa davranış tanımsızdır.

```cpp
std::vector<int> w{0, 1, 2, 3, 4, 5, 6, 7, 8, 9};
std::copy_backward(w.begin(), w.begin() + 5, w.begin() + 7);  // w: 0 1 0 1 2 3 4 7 8 9

std::vector<int> x{0, 1, 2, 3, 4, 5, 6, 7, 8, 9};
std::copy(x.begin() + 3, x.end(), x.begin());                 // x: 3 4 5 6 7 8 9 7 8 9
```
