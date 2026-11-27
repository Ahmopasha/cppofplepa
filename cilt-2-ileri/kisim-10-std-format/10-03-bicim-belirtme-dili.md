---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.3 Biçim belirtme dili"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 10.3 Biçim belirtme dili

Yer tutucunun içine iki nokta üst üsteden sonra biçim belirtilir. Genel yapısı şudur:

```
{:[[dolgu]hizalama][işaret][#][0][genişlik][.duyarlık][L][tür]}
```

| Alan | Değerler | Anlamı |
|---|---|---|
| Dolgu ve hizalama | `<` `>` `^` | Sola, sağa, ortaya; dolgu karakteri isteğe bağlıdır ve yalnızca hizalamadan önce, onunla birlikte yazılabilir |
| İşaret | `+` `-` (boşluk) | `+`: negatif olmayan sayılarda da işaret; `-`: yalnızca negatifte (varsayılan); boşluk: negatif olmayan sayıların önüne boşluk |
| `#` | — | Alternatif biçim (ör. `0x`, `0b` ön ekleri) |
| `0` | — | Sıfırla doldur |
| Genişlik | sayı | En az kaç karakter |
| Duyarlık | `.sayı` | Kayan noktada: `f` ve `e`'de ondalık basamak, `g`'de ve tür verilmediğinde anlamlı basamak sayısı; yazıda en çok kaç karakter alınacağı |
| `L` | — | **Yerel ayara özgü biçim** *(locale-specific form)*; yerel ayar *(locale)*, sayı yazımı gibi bölgesel kurallardır (ör. basamak ayırıcıları) |
| Tür | `d` `x` `b` `o` `f` `e` `g` `s` | Gösterim biçimi |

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

Akımlardaki manipülatörlerden farkı, **her yer tutucunun kendi biçimini taşımasıdır.**
Kalıcı durum yoktur; bir yerde yaptığınız ayar başka bir çağrıyı etkilemez.
