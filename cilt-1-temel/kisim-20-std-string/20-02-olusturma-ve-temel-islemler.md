---
cilt: "I — Temel"
kisim: "20 — `std::string`"
baslik: "20.2 Oluşturma ve temel işlemler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 20.2 Oluşturma ve temel işlemler

```cpp
#include <string>

std::string s1;                       // boş
std::string s2{"merhaba"};
std::string s3(5, 'x');               // "xxxxx"
std::string s4{s2};                   // kopya
std::string s5{s2, 2, 3};             // s2'nin 2. indisinden 3 karakter

s2.size();        // uzunluk — length() ile aynı
s2.empty();       // boş mu
s2.clear();       // boşalt
```

**Uzunluk, indis ve adet `std::string::size_type` türündendir.** `size()` bu türden bir
değer döndürür; fonksiyonların indis ya da karakter sayısı bildiren parametreleri de bu
türdendir (`s3`'teki `5`, `s5`'teki `2` ve `3`). `size_type`, `std::string` içinde
bildirilmiş bir tür eş ismidir. `std::string` bir sınıf şablonundan elde edildiği için
(Kısım 22), aynı şablondan elde edilen başka türlerde bu eş isim başka bir türe karşılık
gelebilir. `std::string` için bu tür `std::size_t`'dir, yani işaretsiz bir tamsayı
türüdür; `npos` da bu türdendir (Kısım 20.3):

```cpp
std::string::size_type n = s2.size();

for (std::string::size_type i = 0; i < s2.size(); ++i) {
    // s2[i] ...
}
```

Eleman erişiminin iki yolu vardır ve aradaki fark önemlidir:

```cpp
s2[0];        // denetim yok — geçersiz indis tanımsız davranış
s2.at(0);     // denetimli — geçersiz indis std::out_of_range gönderir
```

`[]` için geçerli indisler `0`'dan `size()`'a kadardır; `s2[s2.size()]` boş karakteri
verir; bu konuma başka bir değer yazmak tanımsız davranıştır. `at` ise `size()` ve ötesi
için `std::out_of_range` gönderir. Birleştirme `+` ve `+=` ile yapılır.

**Bir `std::string`, başka bir `std::string` ile ya da sonunda boş karakter bulunan bir
karakter dizisiyle karşılaştırılabilir.** Böyle bir diziye **C yazısı**
*(null-terminated string)* denir (Kısım 20.1). Karşılaştırma karakter karakter,
karakterlerin `unsigned char` olarak sayısal değerleriyle yapılır; biri ötekinin baş
kısmıysa kısa olan küçüktür.
Bu, bir dilin alfabe sırası değildir: örneğin ASCII kodlamasında bütün büyük harfler küçük
harflerden önce gelir. Standart bu karşılaştırmalar için global `operator==` ve
`operator<=>` fonksiyonları bildirir; `!=` ve dört sıralama operatörü (`<`, `<=`, `>`,
`>=`) ve C yazısının sol operand olduğu karşılaştırmalar C++20'den itibaren bunlar
kullanılarak yeniden yazılır; C yazısı soldaysa operandların yeri de değiştirilir
(Kısım 14.3 ve 14.5; Cilt II, Kısım 16.4). `operator==` ve `operator<=>`'nin ikişer
*overload*'u vardır: biri iki `std::string`, öteki solda `std::string`, sağda C yazısı
alır. `==`, `!=`, `<`, `<=`, `>`, `>=` ifadelerinin sonucu `bool`'dur. Bir karakterle
karşılaştırma için fonksiyon yoktur:

```cpp
std::string s{"merhaba"};

s == "merhaba";               // true
"mer" < s;                    // true: "mer", s'nin baş kısmı ve daha kısa
s != std::string{"Merhaba"};  // true: büyük ve küçük harf ayrı karakterlerdir
s == 'm';                     // sentaks hatası: karakterle karşılaştırma fonksiyonu yok
```

**`compare` üye fonksiyonu `int` döndürür:** `*this` küçükse negatif, eşitse sıfır,
büyükse pozitif bir değer. Yazının bir bölümünü karşılaştıran *overload*'ları da vardır,
bunlarda sonucu seçilen bölüm belirler; verilen bir konum, ait olduğu yazının uzunluğundan
büyükse `std::out_of_range` gönderilir:

```cpp
s.compare("merhaba");       // 0
s.compare("mer");           // pozitif: "mer" s'nin baş kısmı, s daha uzun
std::string{"mer"}.compare(s);  // negatif: "mer" s'nin baş kısmı ve daha kısa
s.compare(0, 3, "mer");     // 0: s'nin 0. indisinden başlayan 3 karakter "mer" ile aynı
```
