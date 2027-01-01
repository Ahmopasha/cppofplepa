---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.2 Temel kullanım"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 10.2 Temel kullanım

`std::format`, bir yazı döndürür; yazdırmaz.

```cpp
std::string s = std::format("{} yaşında {}", 30, "Ahmet");
```

**Format specifier**'lar `{}` ile yazılır (standarttaki adı *replacement field*) ve
sırayla argümanlara karşılık gelir. Sırayı değiştirmek için indis verilir:

```cpp
std::format("{1} {0}", "dünya", "merhaba");      // "merhaba dünya"
```

Süslü parantezin kendisini yazdırmak için ikilenir:

```cpp
std::format("{{}}");      // "{}"
```

**Biçim dizgisi derleme zamanında denetlenir.** Biçim dizgisi geçersizse (ör. otomatik ve
elle indisleme karıştırılmışsa), bir *format specifier*'ın karşılığı olan argüman yoksa ya
da içinde belirtilen biçim argümanın türüne uymuyorsa sentaks hatası alırsınız; bu,
`std::printf`'e göre en belirgin kazançtır. Fazla argüman ise sentaks hatası değildir; kod
geçerlidir ve kullanılmayan argüman biçimlendirilmez. Ama kullanılmayan argümanın türü de
biçimlendirilebilir bir tür olmalıdır.

```cpp
std::format("{} {}", 1);          // sentaks hatası — argüman eksik
std::format("{:d}", "yazi");      // sentaks hatası — tür uyumsuz
std::format("{}", 1, 2);          // geçerli — "1"
```

Denetim, biçim dizgisinin, kurucusu `consteval` olan `std::format_string` türüne
dönüştürülmesiyle yapılır (bkz. Kısım 18.3); bu yüzden bu dönüşüme verilen dizgi bir sabit
ifade olmalıdır. Çalışma zamanında belirlenen bir biçim dizgisi kullanmanız gerekiyorsa
`std::vformat` çağrılır; orada denetim çalışma zamanında yapılır ve dizgi geçersizse ya da
argümanlara uymuyorsa `std::format_error` gönderilir.
