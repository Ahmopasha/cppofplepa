---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.26 `std::tuple`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.26 `std::tuple`

**`std::tuple`, türleri farklı olabilecek istenen sayıda değeri tek bir nesnede tutan
sınıf şablonudur.** `<tuple>` başlık dosyasındadır. Bu türden nesnelere **demet**
*(tuple)*, demetin tuttuğu değerlere de demetin öğeleri denir. `std::tuple`'ın şablon
parametresi bir parametre paketidir (Kısım 22.3): `std::tuple<int, double, std::string>`
üç öğeli bir demet türüdür. İki öğeli bir demet `std::pair`'e (Kısım 23.25) benzer, ama
`std::tuple`'ın `first` ve `second` gibi adı olan veri elemanları yoktur; öğelere
`std::get` ile erişilir.

**Varsayılan kurucu işlev her öğeyi value-initialization ile (Kısım 3.3) oluşturur; öğe
sayısı kadar değer alan kurucu işlev her öğeyi karşılık gelen değerle kurar.** Şablon
argümanları yazılmazsa CTAD (Kısım 22.4) öğe türlerini argümanların türlerinden çıkarır;
`"ali"` yazı sabitinden, Kısım 23.25'teki gibi, `const char*` elde edilir:

```cpp
std::tuple<int, double, std::string> t1;              // 0, 0.0, ""
std::tuple<int, double, std::string> t2{7, 2.5, "ali"};
std::tuple t3{7, 2.5, "ali"};    // std::tuple<int, double, const char*>
```

**`std::get<N>(t)`, `t`'nin `N` numaralı öğesine bir referanstır; öğeler 0'dan başlayarak
numaralanır.** Referans döndüğü için demet de öğenin türü de `const` değilse öğeye bu
yolla değer de atanabilir. `N` derleme zamanında bilinen ve öğe sayısından küçük bir değer
olmalıdır, aksi hâlde sentaks hatasıdır; bu yüzden öğeler bir döngü değişkeniyle tek tek
dolaşılamaz (öğeler üzerinde dolaşmanın bir yolu: Cilt II Kısım 4.13). Öğe türü yazılarak
da erişilebilir (`std::get<double>(t)` gibi); yazılan tür demetin öğe türlerinden biriyle
(`const` ve `&` dahil) aynı olmalı ve demette yalnızca bir kez geçmelidir, aksi hâlde
sentaks hatasıdır. Tür eş ismi yeni bir tür oluşturmaz (Kısım 16.1): `using Yas = int;`
bildirildiyse `std::get<Yas>(t)` aslında `std::get<int>(t)`'dir; aynı türü gösteren iki eş
isim demetin iki öğesinin türü olarak yazılırsa (`using Ucret = int;` ile
`std::tuple<Yas, Ucret>` gibi) o tür demette iki kez geçer ve o türle erişim sentaks
hatasıdır:

```cpp
std::tuple<int, double, std::string> t{7, 2.5, "ali"};
std::get<0>(t) = 8;                    // ilk öğe: 8
std::get<std::string>(t) += "can";     // üçüncü öğe: "alican"
std::cout << std::get<1>(t);           // 2.5
using Yas = int;
std::cout << std::get<Yas>(t);         // std::get<int>(t) ile aynı: 8
int i = 0;
std::get<i>(t);                        // sentaks hatası: i derleme zamanında bilinmiyor
```

**`std::make_tuple`, öğe türlerini argümanların türlerinden çıkararak bir demet
oluşturur.** Öğe türleri `std::make_pair`'de olduğu gibi belirlenir (Kısım 23.25). Öğeler
argümanlardan kurulan ayrı nesnelerdir; bu yüzden demetin bir öğesini değiştirmek, argüman
olarak verilen değişkeni değiştirmez. Argüman `std::ref` ile verilirse (`<functional>`,
Kısım 32.1) öğe o değişkene bir referans olur:

```cpp
int yas = 31;
std::string ad = "ali";
auto k1 = std::make_tuple(yas, ad);              // std::tuple<int, std::string>
std::get<0>(k1) *= 2;                            // yas değişmez: 31
auto k2 = std::make_tuple(std::ref(yas), ad);    // std::tuple<int&, std::string>
std::get<0>(k2) *= 2;                            // yas: 62
```

**Bir fonksiyondan birden çok değer döndürmek için demet döndürülebilir.** Dönen demet bir
değişkende saklanıp öğeleri `std::get` ile tek tek okunabilir ya da öğeleri yapısal
bağlamayla (Kısım 4.7) ayrı adlara bağlanabilir. Değişkenler önceden tanımlanmışsa
`std::tie` kullanılır: `std::tie(a, b, c)`, argümanı olan değişkenlere referanslardan
oluşan bir demettir; bu demete bir demet atandığında her öğe karşılık gelen değişkene
atanır. Her öğenin karşılık gelen değişkene atanması için `std::tie`'nin argüman sayısı
atanan demetin öğe sayısıyla aynı olmalıdır; bu yüzden gerekmeyen bir öğenin yerine
`std::tie` içinde `std::ignore` yazılır; demetin o öğesine yapılan atamanın etkisi
yoktur:

```cpp
std::tuple<std::string, int, double> kayit()
{
    return {"ali", 31, 700.5};
}

void f()
{
    auto [ad, yas, ucret] = kayit();               // ad: "ali", yas: 31, ucret: 700.5
    std::string ad2;
    int yas2 = 0;
    std::tie(ad2, yas2, std::ignore) = kayit();    // ad2: "ali", yas2: 31
}
```

**Öğe sayıları aynı olan iki demet, karşılıklı öğeleri `==` ile karşılaştırılabiliyorsa
`==` ve `!=` ile, her iki yönde `<` ile karşılaştırılabiliyorsa sıralama operatörleriyle
karşılaştırılabilir; aksi hâlde sentaks hatasıdır.** Öğe türlerinin aynı olması gerekmez:
`std::tuple<int, long>` ile `std::tuple<long, int>` karşılaştırılabilir. Karşılaştırma
`std::pair`'deki gibidir (Kısım 23.25): karşılıklı öğeleri `==` ile eşit olan iki demet
eşittir; sıralama sözlük sırasıyladır, karşılıklı öğeler eşdeğer olduğu sürece bir sonraki
öğeye geçilir. Bu yüzden `std::tie`, bir sınıfın `<` operatörünü seçilen veri elemanlarını
sözlük sırasıyla karşılaştırarak yazmanın kısa bir yoludur:

```cpp
struct Calisan {
    std::string ad;
    int yas;
    double ucret;
};

bool operator<(const Calisan& a, const Calisan& b)
{
    return std::tie(a.yas, a.ad) < std::tie(b.yas, b.ad);    // önce yaş, sonra ad
}
```

`static` olmayan bütün veri elemanlarının bildirim sırasıyla karşılaştırılması
C++20'den itibaren derleyiciye de yazdırılabilir (Cilt II Kısım 16.4).

**Demetler bir kapta da tutulabilir.** `emplace_back` demeti öğelerinin değerlerinden
kabın içinde kurar (Kısım 23.5); aralık tabanlı `for` döngüsünde (Kısım 23.3) her demetin
öğeleri yapısal bağlamayla adlandırılabilir:

```cpp
std::vector<std::tuple<std::string, int, double>> v;
v.emplace_back("ali", 31, 700.5);
v.emplace_back("veli", 27, 650.0);
for (const auto& [ad, yas, ucret] : v)
    std::cout << ad << ' ' << yas << ' ' << ucret << '\n';
```
