---
cilt: "I — Temel"
kisim: "30 — Düzenli İfadeler"
baslik: "30.3 Eşleşmeleri Gezme ve Değiştirme"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 30.3 Eşleşmeleri Gezme ve Değiştirme

**`std::sregex_iterator` bir yazıdaki bütün eşleşmeleri sırayla gezer.**
`std::regex_search` yalnızca ilk eşleşmeyi bulur (Kısım 30.2). Bütün eşleşmeler için
`std::regex_iterator` sınıf şablonu kullanılır; `std::sregex_iterator`,
`std::regex_iterator<std::string::const_iterator>`, `std::cregex_iterator` ise
`std::regex_iterator<const char*>` türünün tür eş ismidir. İteratör aranacak aralığın
başını ve sonunu, bir de `std::regex` alır; kurulurken ilk eşleşmeyi arar, her `++`
işleminde bir önceki eşleşmenin bittiği yerden aramayı sürdürür. Varsayılan kurucu işlevle
kurulan iteratör sonu gösterir; eşleşme kalmayınca iteratör ona eşit olur. İteratörün
gösterdiği öğe bir `std::match_results` nesnesidir (`std::smatch` ya da `std::cmatch`);
`str`, `position` ve `[]` Kısım 30.2'deki gibi kullanılır. `position`, konumu aramanın
sürdüğü yerden değil, iteratöre verilen aralığın (aranan yazının) başından sayar:

```cpp
std::string liste{"10:15, 11:40 ve 13:05"};
std::regex saat{R"((\d{2}):(\d{2}))"};
for (std::sregex_iterator it{liste.cbegin(), liste.cend(), saat}, son; it != son; ++it)
    std::cout << it->str(1) << '@' << it->position() << ' ';  // 10@0 11@7 13@16
```

İteratör olduğu için iteratör alan standart kütüphane fonksiyonlarına da verilebilir;
örneğin `std::distance` (Kısım 23.2) eşleşmelerin sayısını verir:

```cpp
auto adet = std::distance(std::sregex_iterator{liste.cbegin(), liste.cend(), saat},
                          std::sregex_iterator{});              // 3
```

İteratör aranan yazının içini gösterir ve `std::regex` nesnesinin adresini saklar. Bu
yüzden ikisi de iteratör kullanıldığı sürece yaşamalıdır. Geçici bir `std::regex` alan
kurucu işlev C++14'ten itibaren silinmiştir:

```cpp
std::string yazi{"a1b2"};
std::sregex_iterator g{yazi.cbegin(), yazi.cend(), std::regex{"1"}};  // sentaks hatası
```

Aranan yazı için böyle bir denetim yoktur; yok olmuş bir yazıyı gösteren iteratörü
kullanmak tanımsız davranıştır.

**`std::sregex_token_iterator` her eşleşmeden seçilen alt eşleşmeleri ya da eşleşmelerin
arasında kalan parçaları gezer.** `std::sregex_token_iterator`,
`std::regex_token_iterator<std::string::const_iterator>`, `std::cregex_token_iterator` ise
`std::regex_token_iterator<const char*>` türünün tür eş ismidir. Kurucu işlevin dördüncü
argümanı hangi parçaların gezileceğini seçer: `0` (varsayılan) eşleşmenin tamamını, `n`
`n`. alt ifadenin alt eşleşmesini, `{1, 2}` gibi bir `std::initializer_list<int>` (Kısım
23.27) her eşleşmeden sırasıyla birden çok alt eşleşmeyi, `-1` ise eşleşmelerin arasında
kalan parçaları verir. İteratörün gösterdiği öğe bir alt eşleşmedir. Geçici `std::regex`
alan kurucu işlevler burada da silinmiştir:

```cpp
std::string cumle{"bu projede profesyonel programcılar var"};
std::regex pro{R"(\b(pro)([^ ]*))"};
std::sregex_token_iterator bitis;
for (std::sregex_token_iterator t{cumle.cbegin(), cumle.cend(), pro, 2}; t != bitis; ++t)
    std::cout << *t << '|';                         // jede|fesyonel|gramcılar|
```

Aynı yazı ve kalıp için dördüncü argümanın değerine göre gezilen parçalar:

| Dördüncü argüman | Gezilen parçalar |
|---|---|
| `0` | `"projede"`, `"profesyonel"`, `"programcılar"` |
| `1` | `"pro"`, `"pro"`, `"pro"` |
| `2` | `"jede"`, `"fesyonel"`, `"gramcılar"` |
| `{1, 2}` | `"pro"`, `"jede"`, `"pro"`, `"fesyonel"`, `"pro"`, `"gramcılar"` |
| `-1` | `"bu "`, `" "`, `" "`, `" var"` |

`-1` ile yazı, kalıbın ayıraç olarak tanımladığı yerlerden parçalara ayrılır. Her
eşleşmeden önceki parça verilir; yazı bir ayıraçla başlıyorsa ilk parça boştur. Son
eşleşmeden sonra kalan parça ise yalnızca boş değilse verilir. Düzenli ifade hiç
eşleşmezse yazının tamamı tek parça olarak verilir:

```cpp
std::string satir{"kalem, silgi ve defter alındı..."};
std::regex ayirac{R"([\s,.]+)"};
std::sregex_token_iterator p{satir.cbegin(), satir.cend(), ayirac, -1}, q;
for (; p != q; ++p)
    std::cout << *p << '|';                         // kalem|silgi|ve|defter|alındı|
```

**`std::regex_replace` eşleşmeleri değiştirilmiş yeni bir yazı döndürür; aranan yazı
değişmez.** Fonksiyon aranan yazıyı, kalıbı ve her eşleşmenin yerine konacak yazıyı alır.
Eşleşmeyen parçalar olduğu gibi kopyalanır. Yerine konacak yazıdaki `$` işaretleri
varsayılan olarak ECMAScript'in kurallarıyla yorumlanır: `$&` yerine eşleşmenin tamamı,
`$n` (`$1`, `$2` …) yerine `n`. alt ifadenin eşleştiği parça gelir; `$$` tek bir `$`
yazar. `std::regex_constants::format_first_only` bayrağı verilirse yalnızca ilk eşleşme
değiştirilir:

```cpp
std::string kisa{"proje ve program"};
std::regex on_ek{R"(\b(pro)([^ ]*))"};
auto r1 = std::regex_replace(kisa, on_ek, "$1-$2");    // "pro-je ve pro-gram"
auto r2 = std::regex_replace(kisa, on_ek, "[$&]");     // "[proje] ve [program]"
auto r3 = std::regex_replace(kisa, on_ek, "$$$1");     // "$pro ve $pro"
auto ilk = std::regex_constants::format_first_only;
auto r4 = std::regex_replace(kisa, on_ek, "$1-$2", ilk);  // "pro-je ve program"
```

Yazının satır sonlarını boşluğa çevirmek ya da art arda iki kez yazılmış bir kelimeyi
tekine indirmek gibi işler tek çağrıyla yapılır. İkinci örnekteki `\1` bir geri başvurudur
(Kısım 30.1); sondaki `\b` olmasaydı `"ve vergi"` de yinelenen bir kelime sayılır,
`"vergi"`'ye dönerdi:

```cpp
std::string satirlar{"bir\r\niki\nüç"};
std::regex satir_sonu{R"(\r?\n)"};
auto tek = std::regex_replace(satirlar, satir_sonu, " ");  // "bir iki üç"

std::string yanlis{"bu bu kitap kitap ve vergi"};
std::regex tekrar{R"(\b(\w+)\s+\1\b)"};
auto duz = std::regex_replace(yanlis, tekrar, "$1");   // "bu kitap ve vergi"
```
