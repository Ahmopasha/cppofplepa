---
cilt: "II — İleri"
kisim: "7 — Concepts"
baslik: "7.8 SFINAE'nin yerini alması"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 7.8 SFINAE'nin yerini alması

Kavramlar, Kısım 4.8'deki `std::enable_if` kullanımlarının neredeyse tamamını gereksiz
kılar.

| İhtiyaç | C++20 öncesi | C++20 |
|---|---|---|
| Türü kısıtlamak | `std::enable_if_t` ile ek parametre | `requires` cümlesi |
| *Overload* seçmek | *Tag dispatching* | Kısıt sıralaması |
| Derleme zamanı dallanma | `std::enable_if` ile ikiz fonksiyon (C++17 öncesi) | `if constexpr` (C++17'den beri; Kısım 5.4) |
| Kısıt ihlalini bildirmek | `static_assert` | Kavramın kendisi |

SFINAE hâlâ dilde vardır ve mevcut kodda karşınıza çıkacaktır; ama yeni kod yazarken
kavram kullanmak için bir sebep aramaya gerek yoktur.

> **Standart Notu — C++20**
> **C++20 öncesi:** Şablon kısıtları, SFINAE'nin yan etkisiyle dolaylı yoldan kurulurdu.
> Kısıt bir dil öğesi değildi.
> **C++20 ile:** Kısıtlar dilin birinci sınıf öğesi oldu: isimlendirilebilir,
> birleştirilebilir ve kısıt sıralamasıyla karşılaştırılabilir.
