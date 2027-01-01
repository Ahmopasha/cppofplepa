---
cilt: "II — İleri"
kisim: "1 — Değer Kategorileri ve Referans Semantiği"
baslik: "1.2.2 Referans çökmesi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

### 1.2.2 Referans çökmesi

Kendi elinizle referansa referans yazamazsınız; `int& &` sentaks hatasıdır. Ama tür
çıkarımı, `typedef` ve `decltype` yoluyla dolaylı olarak ortaya çıkabilir. Bu durumda dil
**referans çökmesi** *(reference collapsing)* kuralını uygular:

| Ortaya çıkan | Çöker |
|---|---|
| `T&  &` | `T&` |
| `T&  &&` | `T&` |
| `T&& &` | `T&` |
| `T&& &&` | `T&&` |

Tek cümlelik kuralı şudur: **ikisinden biri L-Value referanssa sonuç L-Value
referanstır.** Yalnızca ikisi de R-Value referanssa sonuç R-Value referans olur.

*Forwarding reference* iki kuralın birleşimidir: argüman L-Value ise `T` bir L-Value
referans türüne çıkarılır (Kısım 1.2.1), parametrenin türünü de referans çökmesi belirler.
