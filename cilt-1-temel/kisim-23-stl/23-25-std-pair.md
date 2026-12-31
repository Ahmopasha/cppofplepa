---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.25 `std::pair`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.25 `std::pair`

**`std::pair`, türleri farklı olabilecek iki değeri tek bir nesnede tutan sınıf
şablonudur.** `<utility>` başlık dosyasındadır. `std::pair<T1, T2>`'nin `T1` türünden
`first` ve `T2` türünden `second` adlı iki `public` veri elemanı vardır; bu iki tür
`first_type` ve `second_type` tür eş isimleriyle de kullanılabilir (örneğin
`std::pair<int, double>::first_type`, `int`'tir). Kısım 23.13'te `insert`'ün dönüş değeri,
Kısım 23.14'te `std::map`'in elemanları olarak geçti.

**Varsayılan kurucu işlev iki elemanı da value-initialization ile (Kısım 3.3) oluşturur;
iki değer alan kurucu işlev elemanları sırayla bu değerlerle kurar:**

```cpp
std::pair<int, double> p1;                   // p1.first: 0, p1.second: 0.0
std::pair<int, std::string> p2{7, "yedi"};
p2.second += "ler";
std::cout << p2.first << ' ' << p2.second;   // 7 yediler
```

**Şablon argümanları yazılmadan da çift oluşturulabilir.** C++17'den itibaren CTAD
(Kısım 22.4) türleri kurucu işlevin argümanlarından çıkarır; C++17 öncesinde türleri
yazmadan çift oluşturmanın yolu `std::make_pair`'di. `std::make_pair` (Kısım 23.14) de
türleri argümanların türlerinden çıkaran bir fonksiyon şablonudur. Aşağıdaki örneklerde
ikisi aynı çift türünü verir: ikisi de çiftin eleman türlerini belirlerken dizi türünü
gösterici türüne çevirir (Kısım 4.3), bu yüzden `"bir"` yazı sabitinden `const char*` elde
edilir:

```cpp
std::pair p3{12, 5.6};                 // std::pair<int, double>
std::pair p4{1, "bir"};                // std::pair<int, const char*>
auto p5 = std::make_pair(1, "bir");    // std::pair<int, const char*>
/*
 * Çiftin elemanı da bir çift olabilir.
 * p6: std::pair<std::pair<char, int>, double>
 */
auto p6 = std::make_pair(std::make_pair('A', 12), 4.5);
```

**Elemanları karşılaştırılabildiği sürece aynı türden iki çift `==`, `!=` ve sıralama
operatörleriyle karşılaştırılabilir.** Karşılıklı elemanları `==` ile eşit olan iki çift
eşittir. Sıralama sözlük sırasıyladır (Kısım 23.18): `first`'ü küçük olan çift küçüktür;
`first`'ler eşdeğerse, yani hiçbiri ötekinden küçük değilse, `second`'lar karşılaştırılır.
(Karşılaştırma iki `first`'ü birbirine göre sıralanamaz buluyorsa, örneğin gerçek
sayılardan biri NaN ise, C++20'den itibaren `second`'lara bakılmaz, çiftler de birbirine
göre sıralanamaz; Cilt II, Kısım 16.4.) Sıralama operatörlerinin kullanılabilmesi için
elemanların `<` ile karşılaştırılabilmesi yeterlidir. Bu yüzden aşağıdaki `v` gibi,
birbirine göre sıralanamayan çiftler içermeyen bir aralık ölçüt verilmeden `std::sort` ile
sıralanabilir (Kısım 23.20):

```cpp
std::vector<std::pair<std::string, int>> v{{"alican", 1}, {"ali", 3}, {"ali", 1}};
std::sort(v.begin(), v.end());    // {"ali", 1}, {"ali", 3}, {"alican", 1}
```

**Elemanları takas edilebildiği sürece aynı türden iki çiftin elemanları `p.swap(q)` ya
da `std::swap(p, q)` ile karşılıklı takas edilir.** `first`'ü `const int` olan bir
çift, örneğin `std::map<int, std::string>`'in bir elemanı, bu yüzden takas edilemez.

**Elemanları karşılık gelen elemanların `const` hâllerinden kurulabildiği sürece bir çift,
başka türlerden bir çiftten kurulabilir; karşılık gelen elemanların `const` hâlleri kendi
elemanlarına atanabildiği sürece ona başka türlerden bir çift atanabilir.** Elemanın türü
bir referanssa kurma için bu yetmez; o referansın, eleman dönüştürülürken oluşan geçici
bir nesneye bağlanması gerekiyorsa sentaks hatası olur. Kaynak çiftin kendisi geçiciyse
referans onun elemanına bağlanabilir; bu derlenir, ama kaynak çift yok olunca referans
geçersiz kalır. Başka türlerden bir çiftle kurmayı ve atamayı sağlayan kurucu işlev ve
atama fonksiyonu üye şablonlardır (Kısım 22.4). `const` olmayan kaynak çift geçici bir
nesneyse (Kısım 12.17) ya da `std::move` ile verilmişse (Kısım 2.4.7) elemanları mümkünse
taşınarak (Kısım 13.7), değilse kopyalanarak kullanılır; bu yüzden bu durumda *move-only*
türden (Kısım 23.13) elemanlar da kullanılabilir. `std::pair<long, std::string>` nesnesine
`std::pair<int, const char*>` nesnesi atanabilir, çünkü `long`'a `int`, `std::string`'e
`const char*` atanabilir. Aşağıdaki son atama ise sentaks hatasıdır:

```cpp
class Veri { };

std::pair<int, const char*> pk{5, "bes"};
std::pair<long, std::string> pu{pk};   // geçerli
pu = pk;                               // geçerli
std::pair<int, Veri> pv;
pu = pv;                               // sentaks hatası: std::string'e Veri atanamaz
```

**Bir fonksiyondan iki değer döndürmek için çift döndürülebilir.** Dönen çiftin elemanları
yapısal bağlamayla (Kısım 4.7) iki ayrı ada bağlanabilir:

```cpp
std::pair<int, int> bol(int a, int b)
{
    return {a / b, a % b};
}

void f()
{
    auto [bolum, kalan] = bol(17, 5);  // bolum: 3, kalan: 2
}
```

**`std::get` ile elemanlara sıra numarasıyla ya da türüyle de erişilebilir.**
`std::get<0>(p)` `first`'e, `std::get<1>(p)` `second`'a bir referanstır. Elemanlardan
birinin türü yazılarak da erişilebilir (`std::get<int>(p)` gibi); yazılan tür çiftin
eleman türlerinden biriyle (`const` dahil) aynı olmalı ve çiftte yalnızca bir kez
geçmelidir, aksi hâlde sentaks hatasıdır. Sıra numarası derleme zamanında bilinen 0 ya
da 1 olmalıdır, aksi hâlde sentaks hatasıdır. Sıra numarasıyla
kullanılan `std::get`, yapısal bağlamanın `std::pair` için kullandığı arayüzün
(Kısım 4.7) bir parçasıdır:

```cpp
std::pair<int, std::string> p{3, "uc"};
std::get<0>(p) = 4;                    // p.first: 4
std::cout << std::get<std::string>(p); // uc
std::pair<int, int> q{1, 2};
std::get<int>(q);                      // sentaks hatası: iki eleman da int
```
