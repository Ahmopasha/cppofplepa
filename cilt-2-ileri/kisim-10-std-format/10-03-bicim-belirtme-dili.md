---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.3 Biçim belirtme dili"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 10.3 Biçim belirtme dili

*Format specifier*'ın içinde, iki nokta üst üsteden sonra biçim belirtilir. Sayılar,
yazılar, karakterler, `bool` ve `void*` göstericileri için yapısı şudur (zaman türlerinin
ve C++23'te aralıklarla demetlerin kendi yapıları vardır):

```
{:[[dolgu]hizalama][işaret][#][0][genişlik][.duyarlık][L][tür]}
```

| Alan | Değerler | Anlamı |
|------------------|----------------------|----------------------------------------------|
| Dolgu ve hizalama | `<` `>` `^` | Sola, sağa, ortaya; dolgu karakteri isteğe bağlıdır ve yalnızca hizalamadan önce, onunla birlikte yazılabilir |
| İşaret | `+` `-` (boşluk) | `+`: negatif olmayan sayılarda da işaret; `-`: yalnızca negatifte (varsayılan); boşluk: negatif olmayan sayıların önüne boşluk |
| `#` | — | Alternatif biçim (ör. `0x`, `0b` ön ekleri) |
| `0` | — | Sıfırla doldur; hizalama da yazılmışsa etkisi yoktur (`{:<08}` sıfır koymaz) |
| Genişlik | sayı | En az kaç karakter |
| Duyarlık | `.sayı` | Gerçek sayıda: `f` ve `e`'de ondalık basamak, `g`'de ve tür verilmediğinde anlamlı basamak sayısı; yazıda en çok kaç karakter alınacağı |
| `L` | — | **Yerel ayara özgü biçim** *(locale-specific form)*; yerel ayar *(locale)*, sayı yazımı gibi bölgesel kurallardır (ör. basamak ayırıcıları) |
| Tür | örneğin `d` `x` `b` `o` `f` `e` `g` `s` | Gösterim biçimi |

İşaret, `#`, `0` ve `L` yazılarda ve göstericilerde kullanılamaz; işaret, `#` ve `0`,
`bool` ve karakterlerde ancak `d` ya da `x` gibi bir tamsayı gösterim türüyle
kullanılabilir.

```cpp
std::format("{:>10}", "sag");         // "       sag"
std::format("{:*^11}", "orta");       // "***orta****"
std::format("{:08.3f}", 3.14159);     // "0003.142"
std::format("{:#x}", 255);            // "0xff"
std::format("{:#b}", 5);              // "0b101"
std::format("{:+d}", 42);             // "+42"
```

Genişlik ve duyarlık, argümandan da alınabilir:

```cpp
std::format("{:{}.{}f}", 3.14159, 10, 2);      // genişlik 10, duyarlık 2
```

Bu iki argüman standart işaretli ya da işaretsiz bir tamsayı türünden olmalı ve negatif
olmamalıdır (`bool`, `char` ve `wchar_t` kabul edilmez). Tür uygun değilse ya da değer
negatifse `std::format`, `std::format_error` gönderir; Kısım 10.2'deki derleme zamanı
denetiminin bunu yakalayacağına güvenmeyin.

Akımlardaki manipülatörlerden farkı, **her *format specifier*'ın kendi biçimini
taşımasıdır.** Bir çağrıda belirttiğiniz biçim başka bir çağrıyı etkilemez; ama `L`
seçeneği, `std::format`'a yerel ayar verilmemişse `std::locale::global` ile kurulan yerel
ayarı kullanır.
