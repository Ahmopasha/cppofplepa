---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.5 Kullanıcı tanımlı literal operatörleri"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 16.5 Kullanıcı tanımlı literal operatörleri

Sayı, karakter ve yazı sabitlerine kendi son eklerinizi tanımlayabilirsiniz. Böyle bir son
ekle yazılan sabite **kullanıcı tanımlı literal** *(user-defined literal)*, son eki
tanımlayan fonksiyona **literal operatörü** *(literal operator)* denir.

```cpp
constexpr long double operator""_km(long double d) { return d * 1000.0; }

auto mesafe = 2.5_km;      // 2500.0
```

**Son ek alt çizgiyle başlamalıdır.** Alt çizgiyle başlamayan son ekler gelecekteki
standartlaştırmaya ayrılmıştır; böyle bir son ek bildirmek derleyicinin bildirmek zorunda
olmadığı hatadır. Standart kütüphanenin `1s`, `2h`, `"abc"s` gibi literallerdeki `s` ve
`h` son ekleri bu ayrılmış alandan gelir.

Şablon olmayan bir literal operatöründe parametre listesi yalnızca aşağıdaki biçimlerden
biri olabilir; başkası sentaks hatasıdır ve parametreye varsayılan argüman verilemez. Geri
dönüş türü serbesttir; aşağıda `R` ile gösterildi:

<!-- kod-baglam
using R = int;
-->
```cpp
R operator""_x(unsigned long long);        // tamsayı sabitleri
R operator""_x(long double);               // gerçek sayı sabitleri
R operator""_x(const char*);               // ham biçim: tamsayı ve gerçek sayı sabitleri
R operator""_x(char);                      // karakter sabitleri
R operator""_x(const char*, std::size_t);  // yazı sabitleri
```

Karakter ve yazı sabitlerinde `char` yerine `wchar_t`, `char8_t` (C++20'den itibaren),
`char16_t` ve `char32_t` de kullanılabilir. **Ham biçim** *(raw literal operator)* sabiti
işlenmemiş metin olarak alır; sayı tabanı dönüşümünü kendiniz yapmak istediğinizde
kullanılır.

Standart kütüphanede örneğin `std::chrono` süreleri, `std::string` ve `std::complex` için
tanımlanmış son ekler vardır. Kendi kodunuzda birim taşıyan değerler için yararlıdır.
Yukarıdaki `_km` yine sıradan bir `long double` döndürür, birim türde kalmaz; operatör
birime özgü bir tür döndürürse ölçü birimi tür sistemine de taşınmış olur (Kısım 14.10).
