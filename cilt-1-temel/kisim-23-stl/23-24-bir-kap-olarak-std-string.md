---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.24 Bir kap olarak `std::string`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2026-12 (C++20)"
---

## 23.24 Bir kap olarak `std::string`

**`std::string`, karakterleri eleman olarak tutan bir kaptır.** Standart onu bir **bitişik
kap** *(contiguous container)* olarak tanımlar: iteratörleri bitişik iteratördür (Kısım
23.2), karakterler bellekte `std::vector`'deki gibi art arda durur. Kısım 23.4'teki sıralı
kaplar arasında sayılmaz, ama Kısım 23.5'teki ortak işlemlerden `emplace` ailesi
dışındakiler onda da vardır. İteratörleri sayesinde Kısım 23.7'deki algoritmalar bir
`std::string`'in iteratörleriyle çağrılabilir. `std::vector`'den bir farkı, karakterlerin
ardında (boş yazıda da) her zaman değeri `'\0'` olan bir boş karakter bulunmasıdır; bu
karakter `size()`'a katılmaz ve `s[s.size()]`'in boş karakteri vermesinin (Kısım 20.2)
nedeni de budur.

**Yazı, kaplar gibi iteratörle ya da aralık tabanlı `for` döngüsüyle dolaşılır (Kısım
23.3).** Kısım 20.2'deki gibi indisle ya da `at` ile de dolaşılabilir; dolaşırken indis
`0`'dan başlar ve `size()`'dan küçük kaldıkça (`i < s.size()`) ilerler. Döngü değişkeni
`char` ise karakterin kopyasını alır, `const char&` ise karakteri yalnızca okur;
karakterler `char&` ile yerinde değiştirilebilir. `front` ve `back` ilk ve son karakterin
referansını (`const` bir yazıda `const` referansını) döndürür; boş bir yazıda çağrılmaları
tanımsız davranıştır:

```cpp
std::string s{"2024"};

for (auto it = s.begin(); it != s.end(); ++it)
    std::cout << *it << ' ';     // 2 0 2 4
++s.front();                     // s: "3024"
s.back() = '5';                  // s: "3025"
for (char& c : s)
    if (c == '0')
        c = '-';                 // s: "3-25"
```

**Kapasite işlevleri `std::vector`'dekilerle aynı adları ve aynı temel anlamı taşır (Kısım
23.8).** `capacity()` yazı için ayrılmış yerin büyüklüğünü (karakter sayısı olarak) verir.
`reserve(n)` kapasite `n`'den küçükse yeniden yer ayırıp kapasiteyi en az `n` yapar,
değilse yeniden yer ayırmaz ve kapasiteyi değiştirmez; yazının uzunluğu önceden
kestirilebiliyorsa yerin bir kerede ayrılması için çağrılır. `std::vector`'de
`reserve`'den sonraki eklemeler kapasite aşılana kadar yeniden yer ayırmaz; standart
`std::string` için böyle bir güvence vermez. `shrink_to_fit()`, kapasitenin `size()`'a
indirilmesi için bağlayıcı olmayan bir istektir. `resize(n)` yazıyı `n` karaktere getirir:
kısaltırken sondaki karakterleri siler, uzatırken sona boş karakter, `resize(n, c)`
biçiminde ise `c` ekler. Standart, kapasitenin `size()`'dan küçük olmamasını şart koşar;
hangi değerleri alacağını ise belirlemez (kısa yazılar için Kısım 20.6):

```cpp
std::string t;
t.reserve(100);         // t.size() == 0, t.capacity() >= 100
t.append(20, 'x');      // t: 20 tane 'x'
t.resize(3);            // t: "xxx"
t.resize(5, '-');       // t: "xxx--"
t.reserve(10);          // C++20: kapasite küçülmez
t.shrink_to_fit();      // kapasiteyi 5'e indirme isteği
```

> **Standart Notu — C++20**
> **C++20 öncesi:** `reserve` kapasiteyi küçültmeyi de isteyebilirdi: argüman kapasiteden
> küçükse çağrı bağlayıcı olmayan bir küçültme isteğiydi; argümanın varsayılan değeri `0`
> idi.
> **C++20 ile:** `reserve(n)` kapasiteyi küçültmez. Argümansız `reserve()` artık
> önerilmiyor; kapasitenin `size()`'a indirilmesi için hâlâ bağlayıcı olmayan bir
> istektir. Küçültmek için `shrink_to_fit` kullanılır.
> **Neden değişti:** İsteğe bağlı küçültme beklenmedik yeniden yer ayırmalara yol açıyor,
> gerçeklemeden gerçeklemeye farklı davranıyor ve `std::vector`'in `reserve`'iyle
> tutarsızdı (P0966R1).

**İteratör geçersizleşmesi kuralları `std::string`'de `std::vector`'dekinden (Kısım 23.6)
daha geniştir.** Bir yazının karakterlerini gösteren iteratörler, göstericiler ve
referanslar, yazı `const` olmayan bir yazıya referans alan bir standart kütüphane işlevine
(ör. `std::getline`) verildiğinde ya da yazının `const` olmayan bir üye işlevi
çağrıldığında geçersizleşebilir. İstisna olan üye işlevler, kendileri yazıyı değiştirmeyen
erişim işlevleridir: `[]`, `at`, `data`, `front`, `back`, `begin`, `end`, `rbegin` ve
`rend`. Örneğin `shrink_to_fit` yeniden yer ayırırsa bütün iteratörler, göstericiler ve
referanslar, `end()` iteratörü de dahil, geçersizleşir. Yani `push_back`, `+=`, `insert`
gibi bir çağrıdan sonra elinizdeki iteratörlere güvenmeyin; Kısım 20.5'teki `c_str()`
göstericisi için de kural budur.

**`insert` ve `erase`'in iteratör alan biçimleri de vardır.** Kısım 20.4'teki indis alan
biçimler `*this`'i döndürür; iteratör alan biçimler ise kaplardaki gibi (Kısım 23.8)
iteratör döndürür. `insert(konum, c)`, `insert(konum, n, c)` ve `insert(konum, {...})`
karakterleri verilen konumun önüne ekler ve eklenen ilk karakteri (hiç karakter eklenmezse
`konum`'u) gösteren iteratörü döndürür. `erase(konum)` ve `erase(ilk, son)` karakterleri
siler ve silinenlerden sonra gelen karakteri (`ilk == son` ise `son`'un gösterdiği
karakteri) gösteren iteratörü, böyle bir karakter yoksa `end()`'i döndürür;
`erase(konum)`'daki `konum` bir karakteri göstermelidir; `erase(end())` tanımsız
davranıştır:

```cpp
std::string a{"berker"};

auto it = a.insert(a.begin() + 3, '!');     // a: "ber!ker", *it == '!'
a.insert(a.begin(), 2, '*');                // a: "**ber!ker"
a.insert(a.end(), {'.', '.'});              // a: "**ber!ker.."
it = a.erase(a.begin() + 5);                // a: "**berker..", *it == 'k'
a.erase(a.begin(), a.begin() + 2);          // a: "berker.."
```

**Algoritmalar `std::string`'e de uygulanır (Kısım 23.19–23.20).** `std::reverse`
karakterlerin sırasını tersine çevirir. `std::sort` karakterleri `char` değerlerine göre
sıralar; standart yalnızca rakamların değerlerinin `'0'`'dan `'9'`'a birer artarak
sıralandığını güvence altına alır, harflerin değerleri karakter kodlamasına bağlıdır.
Belirli bir değere eşit bütün karakterleri silmek için Kısım 23.7'deki *remove-erase*
deyimi ya da C++20'de gelen ve silinen karakter sayısını döndüren `std::erase` kullanılır;
`std::erase`'in `std::string` için olan biçimi `<string>` başlık dosyasında bildirilir:

```cpp
std::string b{"30521"};

std::reverse(b.begin(), b.end());                // b: "12503"
std::sort(b.begin(), b.end());                   // b: "01235"
b.erase(std::remove(b.begin(), b.end(), '0'),
        b.end());                                // b: "1235"
auto n = std::erase(b, '2');                     // b: "135", n == 1
```
