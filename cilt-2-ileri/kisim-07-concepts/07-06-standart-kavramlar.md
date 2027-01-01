---
cilt: "II — İleri"
kisim: "7 — Concepts"
baslik: "7.6 Standart kavramlar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 7.6 Standart kavramlar

`<concepts>` başlığı, sık ihtiyaç duyulan kısıtları hazır sunar.

| Grup | Örnekler |
|----------------------|-----------------------------------------------------------------|
| Tür ilişkileri | `std::same_as`, `std::derived_from`, `std::convertible_to`, `std::common_with` |
| Aritmetik | `std::integral`, `std::signed_integral`, `std::floating_point` |
| Karşılaştırma | `std::equality_comparable`, `std::totally_ordered` |
| Nesne | `std::movable`, `std::copyable`, `std::semiregular`, `std::regular` |
| Çağrılabilir | `std::invocable`, `std::regular_invocable`, `std::predicate` |

`<iterator>` başlığı iteratör kavramlarını sunar: `std::input_iterator`,
`std::output_iterator` (yazılacak değerin türünü de argüman olarak alır),
`std::forward_iterator`, `std::bidirectional_iterator`, `std::random_access_iterator`,
`std::contiguous_iterator`. Bunlar Cilt I Kısım 23.2'deki iteratör kategorilerine karşılık
gelir ama onlarla birebir aynı değildir: örneğin `std::input_iterator` eşitlik
karşılaştırması istemez. Etiket türüne göre *overload* seçmek (Kısım 5.2) yerine doğrudan
kısıt olarak kullanılırlar; `std::output_iterator` dışındakiler etiketi de denetler
(örneğin `std::input_iterator`, bildirilen etiketin en az `std::input_iterator_tag`
olmasını ister; etiket önce `iterator_concept`, o yoksa `iterator_category` üyesinden
alınır (`std::iterator_traits` özelleştirilmişse onunkinden, değilse iteratörünkinden);
etiket bildirilmemişse ve `std::iterator_traits` (Kısım 4.11) özelleştirilmemişse
`std::random_access_iterator_tag` varsayılır).

`std::regular`, bir türün "sıradan bir değer gibi" davrandığını söyler: varsayılan
kurucu işlevi, kopyalaması ve `==` operatörü vardır. Kendi türlerinizi tasarlarken
hedeflenecek sözleşme çoğu zaman budur.
