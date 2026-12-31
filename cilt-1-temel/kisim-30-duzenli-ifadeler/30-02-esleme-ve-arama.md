---
cilt: "I — Temel"
kisim: "30 — Düzenli İfadeler"
baslik: "30.2 Eşleme ve Arama"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 30.2 Eşleme ve Arama

**`std::regex` kalıbı kurulurken denetler; geçersiz bir kalıp kurulumda hata gönderir.**
`std::regex`, `std::basic_regex<char>` sınıfının tür eş ismidir. Kurucu işlev kalıbı ve
isteğe bağlı olarak bayrakları (Kısım 30.1) alır; dilbilgisi bayrağı verilmezse ECMAScript
dilbilgisi kullanılır. Kalıp geçerli değilse kurucu işlev `std::regex_error` türünden bir
hata gönderir. `std::regex_error`, `std::runtime_error`'dan türemiştir (Kısım 18.4);
`code` üye fonksiyonu hatanın türünü `std::regex_constants` isim alanındaki bir sabitle
bildirir:

```cpp
try {
    std::regex bozuk{"k[aei"};                     // köşeli parantez kapanmamış
}
catch (const std::regex_error& e) {
    bool parantez = e.code() == std::regex_constants::error_brack;  // true
    std::cout << e.what() << '\n';                 // ileti gerçeklemeye bağlı
}
```

`mark_count` üye fonksiyonu kalıptaki alt ifadelerin sayısını verir; `(?:...)` sayılmaz.
Kurulumda verilen bayraklar kalıbın nasıl yorumlanacağını değiştirir: `std::regex::icase`
büyük ve küçük harf ayrımı yapılmadan eşleme yapılmasını sağlar; `std::regex::nosubs` ile
kalıptaki parantezler alt ifade sayılmaz, `(?:...)` gibi yalnızca gruplar. Bu yüzden
`mark_count` 0 döner ve başarılı bir eşlemede yalnızca kalıbın tamamının eşleştiği parça
saklanır:

```cpp
std::regex tarih{R"((\d{4})-(\d{2})(?:-\d{2}))"};
auto n1 = tarih.mark_count();                      // 2
std::regex sade{R"((\d{4})-(\d{2})(?:-\d{2}))", std::regex::nosubs};
auto n2 = sade.mark_count();                       // 0

std::regex harf{"k[aei]r", std::regex::icase};
bool h = std::regex_match("Ker", harf);            // true
```

Bu bayraklar `std::regex_constants` isim alanında tanımlıdır; `std::regex::icase` ile
`std::regex_constants::icase` aynı sabittir.

**`std::regex_match` yazının bütününü, `std::regex_search` bir parçasını kalıpla eşler.**
İki fonksiyon da bir yazı (C yazısı, Kısım 20.2, ya da `std::string`) ve bir `std::regex`
alır, eşleşme varsa `true` döndürür. `std::regex_match` yalnızca yazının tamamını kapsayan
eşleşmeleri kabul eder; `std::regex_search` yazının içinde soldan başlayarak kalıba uyan
ilk parçayı arar. Bir kelime listesini kalıba göre süzmek için `std::regex_match`
kullanılır:

```cpp
std::vector<std::string> kelimeler{"present", "apple", "statement", "measure"};
std::regex desen{".{2}[aeio][tmps].{3,5}"};
for (const auto& k : kelimeler)
    if (std::regex_match(k, desen))
        std::cout << k << '\n';                    // present, statement, measure
```

**Eşleşmenin ayrıntıları bir `std::smatch` ya da `std::cmatch` nesnesine yazılır.** İki
fonksiyonun, ikinci argüman olarak bir `std::match_results` nesnesi alan biçimleri de
vardır. `std::smatch`, `std::match_results<std::string::const_iterator>`; `std::cmatch`
ise `std::match_results<const char*>` türünün tür eş ismidir; `std::string` için
`std::smatch`, C yazısı için `std::cmatch` kullanılır. Eşleşme bulunursa nesnenin 0
indisli öğesi kalıbın tamamının eşleştiği parçayı, `n` indisli öğesi `n`. alt ifadenin
eşleştiği parçayı tutar; `size` alt ifade sayısının bir fazlasını verir. Her öğe bir **alt
eşleşme** *(sub-match)* nesnesidir (`std::ssub_match` ya da `std::csub_match`): `str`
eşleşen parçayı bir `std::string` olarak, `length` uzunluğunu verir; nesne `std::string`'e
dönüşür ve `<<` ile yazdırılabilir. `std::smatch` ve `std::cmatch` nesnelerinin `str(n)`,
`length(n)` ve `position(n)` üye fonksiyonları `n` indisli öğenin parçasını, uzunluğunu ve
aranan yazının başından konumunu verir; `n` verilmezse 0 alınır, yani eşleşmenin tamamı.
`prefix` eşleşmeden önceki, `suffix` sonraki parçayı birer alt eşleşme olarak verir:

```cpp
std::string metin{"alican7642.fdce.9245enes"};
std::regex kod{R"((\d{4})\.([a-f]{4})\.(\d{4}))"};
std::smatch m;

if (std::regex_search(metin, m, kod)) {
    auto adet = m.size();                          // 4: tamamı ve üç alt ifade
    std::string tamami = m.str(0);                 // "7642.fdce.9245"
    std::string orta = m[2];                       // "fdce"
    auto konum = m.position(2);                    // 11
    auto uzunluk = m.length(0);                    // 14
    std::cout << m.prefix() << '|' << m.suffix();  // alican|enes
}
```

İki fonksiyonun farkı aynı kalıpta görülür. `Get|GetValue` kalıbı `"GetValue"` yazısıyla
eşlenirken varsayılan ECMAScript dilbilgisinde `|` seçenekleri soldan sağa denenir:
`std::regex_search` ilk seçenekle eşleşen `Get` parçasını bulur; `std::regex_match` ise
yazının tamamını kapsayan eşleşmeyi arar ve `GetValue`'yu bulur. Eşleşme bulunamazsa
`std::match_results` nesnesi boştur, `size` 0 verir:

```cpp
std::regex secim{"Get|GetValue"};
std::cmatch c;
std::regex_search("GetValue", c, secim);           // true; c.str() == "Get"
std::regex_match("GetValue", c, secim);            // true; c.str() == "GetValue"
bool var = std::regex_match("GetValues", c, secim);  // false; c.size() == 0
```

`std::regex_search` yalnızca ilk eşleşmeyi bulur; bir metindeki bütün eşleşmeleri gezmek
için iteratörler kullanılır (bölümün devamında). Eşleşmeye katılmamış bir alt ifadenin
öğesinde `matched` üyesi `false`, `str` boş yazı, `length` 0'dır; örneğin `(a)?b` kalıbı
`"b"` yazısıyla eşlendiğinde 1 indisli öğe böyledir.

**`std::smatch` aranan yazının içini gösterir; bu yüzden geçici bir `std::string` ile
kullanılamaz.** `std::smatch`'in öğeleri, aranan `std::string`'in karakterlerini gösteren
iteratör çiftleridir; parçaları kopyalamaz. Yazı yok olursa öğeler geçersiz yerleri
gösterir. Bu yüzden geçici bir `std::string` ile `std::match_results` alan biçimler
C++14'ten itibaren silinmiştir (`= delete`); aranan yazı, `std::smatch` kullanıldığı
sürece yaşayan bir nesne olmalıdır ve iteratörlerini geçersizleştirecek biçimde
değiştirilmemelidir (Kısım 23.6):

```cpp
std::smatch m2;
std::regex harf_a{"a"};
bool b = std::regex_search(std::string{"abc"}, m2, harf_a);  // sentaks hatası
```

Aynı durum `std::cmatch` için de geçerlidir: öğeleri aranan C yazısının karakterlerini
gösterir, ancak C yazısı alan biçimler silinmemiştir; dizinin `std::cmatch` kullanıldığı
sürece yaşamasını programcı sağlamalıdır.
